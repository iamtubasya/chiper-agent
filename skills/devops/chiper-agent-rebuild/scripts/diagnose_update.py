#!/usr/bin/env python3
"""
diagnose_update.py — "kenapa skill hasil push belum sampai ke server ini?"

Jalankan DI SERVER YANG BERMASALAH:

    python3 diagnose_update.py
    python3 diagnose_update.py --expect chiper-agent-rebuild,chiper-web-ui-rebuild

Yang diperiksa:
  1. `chiper` mana yang ada di PATH, dan checkout mana yang dipakai update
  2. origin + branch + HEAD checkout itu
  3. berapa commit baru di origin/<branch> (fetch sungguhan, bukan asumsi)
  4. skill ada di checkout? ada di $CHIPER_HOME/skills?
  5. skill mana yang ADA di checkout tapi HILANG di home (penyebab paling sering)
  6. apakah soul aktif mengizinkan kategori skill itu

Exit code: 0 sehat, 1 ada temuan, 2 tidak bisa diagnosa.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

OK = "✓"
BAD = "✗"
WARN = "⚠"


def run(cmd, cwd=None, timeout=60):
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout or "").strip(), (p.stderr or "").strip()
    except Exception as e:
        return 1, "", str(e)


def chiper_home() -> Path:
    """$CHIPER_HOME > $HOME/.chiper. Tidak pernah berasumsi /root.

    Banyak server menjalankan gateway sebagai root padahal install milik
    user biasa — kalau home di-hardcode ke /root, update menulis node_modules
    ke /root dan menghabiskan disk yang bukan miliknya.
    """
    if v := os.environ.get("CHIPER_HOME"):
        return Path(v).expanduser()
    home = os.environ.get("HOME") or str(Path.home())
    return Path(home).expanduser() / ".chiper"


def resolve_chiper_bin():
    """Kembalikan (path_di_PATH, target_sebenarnya).

    Dua bentuk shim yang beredar:
      - entry point pip:  #!/path/.venv/bin/python  + `from chiper_cli.main import main`
      - shim bash:        #!/usr/bin/env bash + `exec "<venv>/bin/chiper" "$@"`
    """
    found = shutil.which("chiper")
    if not found:
        return None, None
    target = found
    try:
        text = Path(found).read_text(encoding="utf-8", errors="replace")
        m = re.search(r'^#!\s*(\S+)', text, re.M)
        if m and "python" in m.group(1):
            return found, m.group(1)          # interpreter venv
        m = re.search(r'exec\s+"?([^"\s]+)"?', text)
        if m:
            target = m.group(1)
    except OSError:
        pass
    return found, target


def detect_soul(project_root: Path, home: Path) -> str:
    """Baca soul aktif: config lalu fallback ke file yang paling baru."""
    try:
        cfg = (home / "config.yaml").read_text(encoding="utf-8", errors="replace")
        m = re.search(r"^\s*(?:soul|active_soul|current_soul):\s*([^#\n]+)", cfg, re.M)
        if m:
            return m.group(1).strip().strip("'\"")
    except OSError:
        pass
    souls_dir = home / "souls"
    if souls_dir.exists():
        files = sorted(souls_dir.glob("*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
        if files:
            return files[0].stem
    return ""


def detect_project_root(python_bin: str | None):
    """Cari checkout yang benar-benar dipakai, bukan menebak."""
    cands = []
    if python_bin and Path(python_bin).exists():
        rc, out, _ = run(
            [python_bin, "-c",
             "import chiper_cli,os;print(os.path.dirname(os.path.dirname(chiper_cli.__file__)))"],
            timeout=60,
        )
        if rc == 0 and out:
            cands.append(Path(out.strip()))
    for p in (
        chiper_home() / "chiper-agent",
        Path.home() / "chiper",
        Path.cwd(),
    ):
        if (p / "pyproject.toml").exists() or (p / "chiper_cli").exists():
            cands.append(p)
    for c in cands:
        if (c / "chiper_cli").exists():
            return c.resolve()
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--expect", default="", help="skill yang harus ada, dipisah koma")
    args = ap.parse_args()

    home = chiper_home()
    expect = [s.strip() for s in args.expect.split(",") if s.strip()]

    print(f"$HOME        = {os.environ.get('HOME')}")
    print(f"CHIPER_HOME  = {home}")
    if os.geteuid() == 0:
        owner = None
        try:
            import pwd

            owner = pwd.getpwuid(Path.home().stat().st_uid).pw_name
        except Exception:
            pass
        if owner and owner != "root":
            print(f"{WARN} dijalankan sebagai root padahal install milik '{owner}'")
            print(f"     -> jalankan dengan: sudo -u {owner} -E bash -c '...'")
            findings_note = f"root mengakses install milik {owner}"
        else:
            findings_note = None
    else:
        findings_note = None
    findings: list[str] = []
    fixes: list[str] = []

    print("=" * 68)
    print("DIAGNOSA UPDATE — kenapa skill belum sampai")
    print("=" * 68)

    # 1. binary + checkout -----------------------------------------------
    found, target = resolve_chiper_bin()
    print(f"\n[1] binary")
    if found:
        print(f"  {OK} chiper di PATH: {found}")
        print(f"      -> exec: {target}")
    else:
        print(f"  {BAD} `chiper` tidak ada di PATH")
        findings.append("chiper tidak ada di PATH")

    project_root = detect_project_root(target if target and "python" in (target or "") else None)
    if project_root:
        print(f"  {OK} checkout aktif: {project_root}")
        print(f"      interpreter   : {target}")
    else:
        print(f"  {BAD} tidak menemukan checkout chiper_cli")
        print("      coba: python3 diagnose_update.py dari dalam folder install")
        return 2

    # 2. git ---------------------------------------------------------------
    print(f"\n[2] checkout & remote")
    rc, origin, _ = run(["git", "remote", "get-url", "origin"], cwd=project_root)
    rc2, branch, _ = run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=project_root)
    rc3, head, _ = run(["git", "rev-parse", "--short", "HEAD"], cwd=project_root)
    rc4, dirty, _ = run(["git", "status", "--porcelain"], cwd=project_root)
    is_git = rc == 0 and rc2 == 0

    if not is_git:
        print(f"  {BAD} bukan git checkout — `chiper update` tidak akan menarik apa pun")
        findings.append("install bukan git checkout (kemungkinan pip/uv-tool)")
        fixes.append("install ulang via: curl -fsSL https://raw.githubusercontent.com/iamtubasya/chiper-agent/main/install.sh | bash")
    else:
        safe_origin = re.sub(r"(://)[^@/]+@", r"\1<redacted>@", origin)
        print(f"  {OK} origin : {safe_origin}")
        print(f"  {OK} branch : {branch}")
        print(f"  {OK} HEAD   : {head}")
        print(f"      dirty  : {len(dirty.splitlines())} file")
        if "iamtubasya/chiper-agent" not in origin:
            print(f"  {BAD} origin BUKAN repo yang di-push — update akan 'up to date' selamanya")
            findings.append(f"origin salah: {safe_origin}")
            fixes.append("git remote set-url origin https://github.com/iamtubasya/chiper-agent.git")

    # 3. commit baru -------------------------------------------------------
    print(f"\n[3] commit baru di remote")
    if is_git:
        br = branch if branch and branch != "HEAD" else "main"
        rcf, _, errf = run(["git", "fetch", "origin", br], cwd=project_root, timeout=120)
        if rcf != 0:
            print(f"  {BAD} fetch gagal: {errf.splitlines()[0] if errf else '?'}")
            findings.append("git fetch gagal (network/auth)")
            fixes.append(f"cd {project_root} && git fetch origin {br}")
        else:
            rcc, cnt, _ = run(["git", "rev-list", f"HEAD..origin/{br}", "--count"], cwd=project_root)
            n = int(cnt) if rcc == 0 and cnt.isdigit() else -1
            print(f"  {OK} fetch ok, {n} commit di belakang origin/{br}")
            if n == 0:
                print(f"  {WARN} 0 commit -> `chiper update` cetak 'Already up to date!'")
                print(f"        lalu EXIT 0 TANPA sync skill (lihat main.py:9031)")
                findings.append("HEAD sudah == origin, update tidak akan sync skill")
            else:
                rc5, log, _ = run(["git", "log", "--oneline", f"HEAD..origin/{br}"], cwd=project_root)
                for line in log.splitlines()[:8]:
                    print(f"        {line}")

    # 4. skill di checkout vs home ----------------------------------------
    print(f"\n[4] skill: checkout vs CHIPER_HOME")
    co_skills = sorted(project_root.glob("skills/**/SKILL.md")) if project_root.exists() else []
    live_skills = sorted((home / "skills").glob("**/SKILL.md")) if (home / "skills").exists() else []
    print(f"  checkout : {len(co_skills):,} SKILL.md")
    print(f"  home     : {len(live_skills):,} SKILL.md  ({home / 'skills'})")

    def names(paths, root):
        out = {}
        for p in paths:
            rel = p.parent.relative_to(root)
            out[p.parent.name] = str(rel)
        return out

    def category_of(rel: str) -> str:
        """'skills/devops/x' -> 'devops'; 'devops/x' -> 'devops'."""
        parts = rel.split(os.sep)
        return parts[1] if parts[0] == "skills" and len(parts) > 1 else parts[0]

    co = names(co_skills, project_root)
    lv = names(live_skills, home / "skills")
    missing = sorted(set(co) - set(lv))
    print(f"  {OK if not missing else BAD} ada di checkout tapi HILANG di home: {len(missing)}")
    for n in missing[:15]:
        print(f"        - {n}  ({co[n]})")
    if len(missing) > 15:
        print(f"        ... +{len(missing)-15} lagi")
    if missing:
        findings.append(f"{len(missing)} skill belum ter-sync ke home")
        fixes.append(f"{project_root}/venv/bin/python {project_root}/tools/skills_sync.py")

    # 5. skill yang diharapkan --------------------------------------------
    if expect:
        print(f"\n[5] skill yang diharapkan")
        for name in expect:
            in_co = name in co
            in_lv = name in lv
            mark = OK if (in_co and in_lv) else (WARN if in_co else BAD)
            print(f"  {mark} {name}: checkout={in_co} home={in_lv}")
            if not in_co:
                findings.append(f"{name} tidak ada di checkout -> kode belum ter-update")

    # 6. soul scope --------------------------------------------------------
    print(f"\n[6] soul aktif & izin kategori")
    soul = detect_soul(project_root, home)
    print(f"  soul aktif: {soul or '(tidak terdeteksi)'}")
    if expect:
        try:
            sys.path.insert(0, str(project_root))
            from agent.soul_manager import is_skill_allowed_for_soul  # type: ignore

            for name in expect:
                cat = category_of(co.get(name, "")) if name in co else ""
                vis = True
                if soul:
                    vis = is_skill_allowed_for_soul(soul, cat, name)
                print(f"  {OK if vis else BAD} {name} (kategori {cat}) visible={vis}")
                if vis is False:
                    findings.append(f"{name} disembunyikan soul {soul} — kategori {cat} tidak diizinkan")
        except Exception as e:
            print(f"  {WARN} cek soul scope tidak tersedia: {e}")

    # verdict --------------------------------------------------------------
    print("\n" + "=" * 68)
    if not findings:
        print(f"{OK} Tidak ada temuan struktural.")
        print("  Kalau skill tetap tidak terlihat: index per-sesi masih cache ->")
        print("  kirim /reload-skills di chat, atau mulai sesi baru (/new).")
    else:
        print(f"{BAD} {len(findings)} temuan:")
        for f in findings:
            print(f"   - {f}")
        print("\nPerbaikan (jalankan berurutan):")
        for f in dict.fromkeys(fixes):
            print(f"   $ {f}")
        print(f"   $ # lalu di chat: /reload-skills   (atau /new)")
    print("=" * 68)
    return 0 if not findings else 1


if __name__ == "__main__":
    raise SystemExit(main())
