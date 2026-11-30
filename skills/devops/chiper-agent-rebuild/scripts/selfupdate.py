#!/usr/bin/env python3
"""
selfupdate.py — penutup wajib setiap rebuild Chiper Agent.

Apa yang dilakukan:
  1. Jalankan map_probe.py → peta & index di-regenerate dari kode saat ini.
  2. Tulis satu entri ke references/REBUILD-LOG.md (head, dirty, jumlah file, note).
  3. Bandingkan skill repo vs live (~/.chiper/skills/...) lewat md5.
  4. Laporkan hasil; exit != 0 kalau ada yang belum beres.

ATURAN VERSI (dikunci di kode, bukan sekadar imbauan):
  Rebuild TIDAK PERNAH menaikkan `version:` di frontmatter SKILL.md.
  Hanya flag --bump (dengan --version) yang boleh mengubahnya.
  Tanpa --bump, skrip ini menolak menyentuh baris version.

Pakai:
  python3 selfupdate.py --note "rebuild: patch gateway/run.py"
  python3 selfupdate.py --note "v1.1.0: tambah probe port" --bump --version 1.1.0
  python3 selfupdate.py --check            # hanya cek drift, tidak menulis
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

SKILL_NAME = "chiper-agent-rebuild"
SKILL_REL = Path("skills") / "devops" / SKILL_NAME


def md5(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def read_frontmatter_version(skill_md: Path) -> str:
    text = skill_md.read_text(encoding="utf-8")
    m = re.search(r"^version:\s*(.+)$", text, re.M)
    return m.group(1).strip().strip('"').strip("'") if m else ""


def last_logged_head(log: Path) -> str:
    if not log.exists():
        return ""
    head = ""
    for line in log.read_text(encoding="utf-8").splitlines():
        if line.startswith("head="):
            head = line.split("=", 1)[1].split()[0]
    return head


def git(root: Path, *args: str) -> str:
    try:
        return subprocess.run(
            ["git", *args], cwd=str(root), capture_output=True, text=True, timeout=60
        ).stdout.strip()
    except Exception:
        return ""


def resolve_live_skill() -> Path:
    home = os.environ.get("CHIPER_HOME") or str(Path.home() / ".chiper")
    return Path(home) / "skills" / "devops" / SKILL_NAME


def bump_version(skill_md: Path, new_version: str) -> str:
    """Ganti hanya baris version: di frontmatter. Dipanggil HANYA dari --bump."""
    text = skill_md.read_text(encoding="utf-8")
    old = read_frontmatter_version(skill_md)
    if not re.search(r"^version:.*$", text, re.M):
        raise SystemExit("✗ frontmatter tidak punya baris version: — tolak bump")
    text = re.sub(r"^version:.*$", f"version: {new_version}", text, count=1, flags=re.M)
    skill_md.write_text(text, encoding="utf-8")
    return old


def main() -> int:
    here = Path(__file__).resolve()
    skill_dir = here.parents[1]
    refs = skill_dir / "references"
    skill_md = skill_dir / "SKILL.md"

    ap = argparse.ArgumentParser()
    ap.add_argument("--note", default="", help="catatan rebuild (wajib kecuali --check)")
    ap.add_argument("--root", default=None, help="path repo chiper-agent")
    ap.add_argument("--check", action="store_true", help="hanya cek drift, tidak menulis")
    ap.add_argument("--no-probe", action="store_true", help="jangan regenerate peta")
    ap.add_argument("--bump", action="store_true", help="HANYA kalau user minta naik versi")
    ap.add_argument("--version", default="", help="versi baru, wajib dengan --bump")
    ap.add_argument("--sync", action="store_true", help="salin skill repo -> live kalau beda")
    args = ap.parse_args()

    root = Path(args.root).expanduser().resolve() if args.root else (
        skill_dir.parents[2]
    )
    if not (root / "pyproject.toml").exists():
        print(f"✗ {root} bukan repo chiper-agent", file=sys.stderr)
        return 2

    head = git(root, "rev-parse", "--short", "HEAD")
    dirty = git(root, "status", "--porcelain").count("\n") + (
        1 if git(root, "status", "--porcelain") else 0
    )
    log = refs / "REBUILD-LOG.md"
    last = last_logged_head(log)

    # ---- mode cek -----------------------------------------------------------
    if args.check:
        stale = not (last and head.startswith(last[:7]))
        result = {
            "status": "STALE" if stale else "FRESH",
            "head": head,
            "last_logged": last or None,
            "dirty_files": dirty,
            "skill_version": read_frontmatter_version(skill_md),
        }
        print(json.dumps(result, indent=2))
        return 1 if stale else 0

    if not args.note:
        print("✗ --note wajib (jelaskan apa yang di-rebuild)", file=sys.stderr)
        return 2

    # ---- aturan versi: dikunci ---------------------------------------------
    version_before = read_frontmatter_version(skill_md)
    version_after = version_before
    if args.bump:
        if not args.version:
            print("✗ --bump butuh --version X.Y.Z (tidak ada auto-bump)", file=sys.stderr)
            return 2
        if not re.match(r"^\d+\.\d+\.\d+", args.version):
            print("✗ --version harus semver (contoh 1.1.0)", file=sys.stderr)
            return 2
        version_before = bump_version(skill_md, args.version)
        version_after = args.version
        print(f"↑ versi skill: {version_before} -> {version_after} (diminta user)")
    else:
        print(f"= versi skill tetap: {version_after} (rebuild tidak menaikkan versi)")

    # ---- regenerate peta ----------------------------------------------------
    if not args.no_probe:
        probe = skill_dir / "scripts" / "map_probe.py"
        r = subprocess.run(
            [sys.executable, str(probe), "--root", str(root), "--out", str(refs)],
            capture_output=True, text=True,
        )
        print(r.stdout.strip() or r.stderr.strip())
        if r.returncode != 0:
            print("✗ map_probe gagal — rebuild belum selesai", file=sys.stderr)
            return 3

    meta_path = refs / "map-meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}

    # ---- sinkron repo -> live ----------------------------------------------
    live = resolve_live_skill()
    sync_report = []
    if live.exists() and live.resolve() != skill_dir.resolve():
        for rel in ["SKILL.md", "scripts/map_probe.py", "scripts/selfupdate.py"]:
            src, dst = skill_dir / rel, live / rel
            if not src.exists():
                continue
            if not dst.exists() or md5(src) != md5(dst):
                if args.sync:
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, dst)
                    sync_report.append(f"{rel}: disalin")
                else:
                    sync_report.append(f"{rel}: BEDA (jalankan --sync)")
            else:
                sync_report.append(f"{rel}: sama")
    else:
        sync_report.append("live skill tidak ditemukan / sama path")

    # ---- tulis log ----------------------------------------------------------
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if not log.exists():
        log.write_text(
            "# REBUILD-LOG\n\nAppend-only. Satu entri per rebuild.\n"
            "Baris `head=` dipakai `map_probe.py --check` untuk deteksi drift.\n\n",
            encoding="utf-8",
        )
    entry = [
        f"## {ts} — rebuild",
        f"head={head} dirty={dirty} files={meta.get('files', 0)} "
        f"dirs={meta.get('dirs', 0)} loc={meta.get('loc', 0)}",
        f"map_sha={meta.get('map_sha256', '')}",
        f"skill_version={version_after} ({'bump' if args.bump else 'unchanged'})",
        f"note={args.note}",
        "sync: " + "; ".join(sync_report),
        "",
    ]
    with open(log, "a", encoding="utf-8") as fh:
        fh.write("\n".join(entry) + "\n")
    print(f"✓ log: {log}")

    # ---- verifikasi akhir ---------------------------------------------------
    problems = [s for s in sync_report if "BEDA" in s]
    print("\n=== ringkasan ===")
    print(f"head        : {head} (dirty {dirty})")
    print(f"file/folder : {meta.get('files', 0):,} / {meta.get('dirs', 0):,}")
    print(f"versi skill : {version_after} ({'naik' if args.bump else 'tetap'})")
    for s in sync_report:
        print(f"  - {s}")
    if problems:
        print("\n⚠ skill live belum sinkron — jalankan ulang dengan --sync")
        return 4
    print("\n✓ rebuild tercatat")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
