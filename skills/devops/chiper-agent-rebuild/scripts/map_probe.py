#!/usr/bin/env python3
"""
map_probe.py — pemindai repo Chiper Agent untuk skill chiper-agent-rebuild.

Tujuan: menghasilkan peta yang SELALU sesuai kode saat ini, bukan ingatan
manusia. Setiap file dan folder masuk peta. Tidak ada sampling.

Output:
  references/CURRENT-MAP.md    peta terbaca (setiap folder + setiap file inti)
  references/FULL-INDEX.txt    SETIAP path di repo (1 baris per file)
  references/SCRIPTS.json      metadata lengkap semua script (untuk selfupdate)

Pakai:
  python3 map_probe.py --root /home/agentuser/chiper --out <skill_dir>/references
  python3 map_probe.py --check          # hanya bandingkan HEAD vs log terakhir
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

# ----------------------------------------------------------------------------
# Konfigurasi
# ----------------------------------------------------------------------------

EXCLUDE_DIRS = {
    ".git", "node_modules", "__pycache__", ".venv", "venv", ".pytest_cache",
    ".mypy_cache", ".ruff_cache", ".next", ".turbo", ".cache", ".idea",
    ".tox", ".eggs", "dist-info", "site-packages",
    # artefak build/cache — bukan bagian peta kode
    ".pytest-cache", "index-cache",
    # build/ = salinan hasil `python -m build` dari modul yang sama.
    # Kalau ikut dipindai, setiap file muncul dua kali di peta dan
    # hitungan LOC jadi dobel. Sumbernya ada di root/agent/tools/ dst.
    "build",
}


def excluded_dir(name: str) -> bool:
    return name in EXCLUDE_DIRS or name.endswith(".egg-info") or name.endswith(".dist-info")

# Wilayah yang filenya didaftar satu-satu di CURRENT-MAP.md.
# Di luar ini (mis. korpus data skills/) tetap masuk FULL-INDEX + dihitung
# per folder, tapi tidak dienumerasi baris-per-baris supaya peta tetap terbaca.
DETAIL_PREFIXES = (
    "", "agent", "tools", "gateway", "chiper_cli", "cron", "acp_adapter",
    "tui_gateway", "providers", "scripts", "docker", "nix", "locales",
    "packaging", "plugins", "optional-mcps", "datagen-config-examples",
    ".github", "docs", "web", "ui-tui", "apps", "packages", "tests",
    "optional-skills",
)

SCRIPT_EXT = {".sh", ".bash", ".zsh", ".ps1", ".py", ".mjs", ".cjs", ".js", ".ts", ".tsx"}
TEXT_EXT = SCRIPT_EXT | {
    ".md", ".txt", ".yaml", ".yml", ".toml", ".json", ".cfg", ".ini", ".conf",
    ".example", ".nix", ".sql", ".html", ".css", ".go", ".rs", ".php", ".xml",
    ".q", ".ql", ".mdx", ".lock", ".env", ".sample",
}

SKILL_DIR_NAME = "chiper-agent-rebuild"

MAX_PARSE_BYTES = 400_000     # file lebih besar: hanya stat, tidak diparse
MAX_HEADER_LINES = 40


# ----------------------------------------------------------------------------
# Helper
# ----------------------------------------------------------------------------

def sh(cmd: str, cwd: Path) -> str:
    try:
        return subprocess.run(
            cmd, cwd=str(cwd), shell=True, capture_output=True, text=True, timeout=60
        ).stdout.strip()
    except Exception:
        return ""


def is_binary(path: Path) -> bool:
    try:
        with open(path, "rb") as fh:
            chunk = fh.read(4096)
    except OSError:
        return True
    if b"\x00" in chunk:
        return True
    return False


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def first_comment_block(text: str, limit: int = MAX_HEADER_LINES) -> str:
    """Ambil blok komentar pembuka (# atau //) setelah shebang."""
    lines = text.splitlines()[:limit]
    out: list[str] = []
    started = False
    for raw in lines:
        s = raw.strip()
        if s.startswith("#!") and not started:
            continue
        if s.startswith("#") or s.startswith("//"):
            started = True
            stripped = s.lstrip("#/").strip()
            if stripped.startswith("-=") or stripped.startswith("==="):
                continue
            if stripped:
                out.append(stripped)
            if len(out) >= 6:
                break
        elif started:
            break
        elif s and not s.startswith(("'", '"')):
            break
    return " ".join(out)[:300]


def py_summary(text: str) -> dict:
    info = {"doc": "", "symbols": [], "classes": 0, "functions": 0}
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return info
    doc = ast.get_docstring(tree) or ""
    info["doc"] = " ".join(doc.split())[:300]
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            info["functions"] += 1
            info["symbols"].append(("async def " if isinstance(node, ast.AsyncFunctionDef) else "def ") + node.name)
        elif isinstance(node, ast.ClassDef):
            info["classes"] += 1
            info["symbols"].append("class " + node.name)
    return info


def js_summary(text: str) -> dict:
    info = {"doc": "", "symbols": []}
    info["doc"] = first_comment_block(text, 12)
    for m in re.finditer(r"^\s*export\s+(?:default\s+)?(?:async\s+)?(?:function|class|const|let)\s+([A-Za-z0-9_$]+)", text, re.M):
        info["symbols"].append("export " + m.group(1))
    return info


def sh_functions(text: str) -> list[str]:
    return re.findall(r"^([A-Za-z_][A-Za-z0-9_]*)\s*\(\)\s*\{", text, re.M)


def md_summary(text: str) -> dict:
    lines = text.splitlines()
    title = ""
    for ln in lines[:20]:
        if ln.startswith("#"):
            title = ln.lstrip("#").strip()
            break
    return {"doc": title[:200], "symbols": []}


def classify(rel: str, path: Path) -> str:
    ext = path.suffix.lower()
    name = path.name
    parts = rel.split(os.sep)
    if name == "SKILL.md":
        return "skill-def"
    if ext == ".py":
        if parts[0] == "tests":
            return "test"
        if "test_" in name or name.endswith("_test.py"):
            return "test"
        return "python"
    if ext in {".sh", ".bash"}:
        return "shell"
    if ext == ".ps1":
        return "powershell"
    if ext in {".mjs", ".cjs", ".js"}:
        return "js"
    if ext in {".ts", ".tsx"}:
        return "ts"
    if ext in {".yaml", ".yml"}:
        return "yaml"
    if ext == ".toml":
        return "toml"
    if ext == ".json":
        return "json"
    if ext == ".md":
        return "docs"
    if ext == ".nix":
        return "nix"
    if ext in {".go", ".rs", ".php", ".sql", ".q", ".ql"}:
        return "other-lang"
    if ext in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".ico", ".svg", ".woff2", ".ttf", ".wav", ".mp3", ".pdf", ".zip", ".gz"}:
        return "asset"
    return "other"


def walk(root: Path):
    files: list[str] = []
    dirs: list[str] = []
    for cur, dnames, fnames in os.walk(root):
        dnames[:] = sorted(d for d in dnames if not excluded_dir(d))
        rel_dir = os.path.relpath(cur, root)
        if rel_dir != ".":
            dirs.append(rel_dir)
        for f in sorted(fnames):
            rel = os.path.relpath(os.path.join(cur, f), root)
            files.append(rel)
    return files, dirs


# ----------------------------------------------------------------------------
# Pemindaian
# ----------------------------------------------------------------------------

def scan(root: Path) -> dict:
    files, dirs = walk(root)
    records: dict[str, dict] = {}
    kind_count: dict[str, int] = {}
    dir_file_count: dict[str, int] = {}

    for rel in files:
        p = root / rel
        try:
            size = p.stat().st_size
        except OSError:
            continue
        kind = classify(rel, p)
        kind_count[kind] = kind_count.get(kind, 0) + 1
        parent = os.path.dirname(rel) or "."
        dir_file_count[parent] = dir_file_count.get(parent, 0) + 1

        rec = {"path": rel, "size": size, "kind": kind, "loc": 0, "doc": "", "symbols": []}
        if p.is_symlink():
            try:
                rec["link"] = os.readlink(p)
            except OSError:
                rec["link"] = "?"
            rec["kind"] = "symlink"
        ext = p.suffix.lower()
        if size <= MAX_PARSE_BYTES and (ext in TEXT_EXT or not ext) and kind != "asset":
            if not is_binary(p):
                text = read_text(p)
                rec["loc"] = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
                if kind in {"python", "test"}:
                    s = py_summary(text)
                    rec["doc"] = s["doc"]
                    rec["symbols"] = s["symbols"][:40]
                    rec["n_classes"] = s["classes"]
                    rec["n_functions"] = s["functions"]
                elif kind in {"js", "ts"}:
                    s = js_summary(text)
                    rec["doc"] = s["doc"]
                    rec["symbols"] = s["symbols"][:40]
                elif kind in {"shell", "powershell"}:
                    rec["doc"] = first_comment_block(text)
                    rec["symbols"] = ["%s()" % f for f in sh_functions(text)][:40]
                elif kind == "docs":
                    s = md_summary(text)
                    rec["doc"] = s["doc"]
        records[rel] = rec

    # skill struktural
    skills: dict[str, dict] = {}
    for rel, rec in records.items():
        parts = rel.split(os.sep)
        if parts[0] != "skills":
            continue
        if len(parts) < 2:
            continue
        cat = parts[1]
        entry = skills.setdefault(cat, {"files": 0, "skill_md": 0, "skills": set()})
        entry["files"] += 1
        if rec["kind"] == "skill-def":
            entry["skill_md"] += 1
            entry["skills"].add(parts[2] if len(parts) > 3 else parts[-2])

    n_links = sum(1 for r in records.values() if r.get("link"))
    n_regular = len(records) - n_links

    return {
        "root": str(root),
        "code_sha": code_fingerprint(Path(root), files),
        "n_links": n_links,
        "n_regular": n_regular,
        "files": files,
        "dirs": dirs,
        "records": records,
        "kind_count": kind_count,
        "dir_file_count": dir_file_count,
        "skills": {k: {"files": v["files"], "skill_md": v["skill_md"], "skills": sorted(v["skills"])} for k, v in skills.items()},
    }


def git_meta(root: Path) -> dict:
    return {
        "head": sh("git rev-parse HEAD", root),
        "short": sh("git rev-parse --short HEAD", root),
        "branch": sh("git rev-parse --abbrev-ref HEAD", root),
        "dirty": sh("git status --porcelain | wc -l", root),
        "commit_date": sh("git log -1 --format=%cI", root),
        "remote": redact_url(sh("git remote get-url origin", root)),
        "ahead_behind": sh("git rev-list --left-right --count origin/HEAD...HEAD 2>/dev/null || echo 'n/a'", root),
    }


def redact_url(url: str) -> str:
    """Hapus kredensial dari URL git remote (https://token@host/... -> https://host/...).

    Peta ini di-commit ke repo publik; token di URL remote akan langsung jadi
    kebocoran kredensial. Kredensial git remote biasanya memang tidak valid
    di host lain, tapi jangan pernah menaruhnya di artefak apa pun.
    """
    if not url:
        return ""
    return re.sub(r"(://)[^@/]+@", r"\1<redacted>@", url)


# ----------------------------------------------------------------------------
# Render
# ----------------------------------------------------------------------------

def code_fingerprint(root: Path, rels) -> str:
    """Sidik jari ISI KODE, bukan commit.

    Commit administratif (menambah log/peta) mengubah HEAD tapi tidak mengubah
    kode. Kalau drift hanya membandingkan hash commit, setiap kali log ditulis
    peta langsung dianggap basi — dan itu membuat alarm drift jadi noise yang
    akhirnya diabaikan. Sidik jari ini hanya menghitung file di luar skill ini.
    """
    h = hashlib.sha256()
    skip = f"skills/devops/{SKILL_DIR_NAME}/"
    for rel in sorted(r for r in rels if not r.startswith(skip)):
        h.update(rel.encode("utf-8", "replace"))
        try:
            st = (root / rel).stat()
            h.update(f"{st.st_size}:{int(st.st_mtime)}\n".encode())
        except OSError:
            h.update(b"?\n")
    return h.hexdigest()


def _skill_version() -> str:
    md = Path(__file__).resolve().parents[1] / "SKILL.md"
    try:
        m = re.search(r"^version:\s*(.+)$", md.read_text(encoding="utf-8"), re.M)
        return m.group(1).strip().strip('"').strip("'") if m else ""
    except OSError:
        return ""


def fmt_size(n: int) -> str:
    if n < 1024:
        return f"{n}B"
    if n < 1024 * 1024:
        return f"{n/1024:.0f}K"
    return f"{n/1024/1024:.1f}M"


def esc(s: str) -> str:
    return (s or "").replace("|", "/").replace("\n", " ").strip()


def runtime_meta(root: Path) -> dict:
    """Keadaan mesin ini saat probe jalan — dipakai saat rebuild/verifikasi."""
    import glob

    home = os.environ.get("CHIPER_HOME") or str(Path.home() / ".chiper")
    rt: dict = {"chiper_home": home, "ports": [], "units": [], "bundles": [], "skills_live": 0}

    # listening ports yang relevan
    try:
        out = subprocess.run(["ss", "-ltnpH"], capture_output=True, text=True, timeout=15).stdout
    except Exception:
        out = ""
    for line in out.splitlines():
        if not any(k in line for k in ("chiper", "node", "python", "cloudflared")):
            continue
        parts = line.split()
        if len(parts) >= 4:
            local = parts[3]
            port = local.rsplit(":", 1)[-1]
            proc = ""
            if "users:" in line:
                proc = line.split("users:", 1)[1].strip().strip('"')
            rt["ports"].append({"addr": local, "port": port, "proc": proc[:120]})

    # systemd --user units
    try:
        u = subprocess.run(
            ["systemctl", "--user", "list-units", "--no-legend", "--plain", "chiper*", "faceless*"],
            capture_output=True, text=True, timeout=15,
        ).stdout
        u2 = subprocess.run(
            ["systemctl", "--user", "list-units", "--no-legend", "--plain", "faceswap*"],
            capture_output=True, text=True, timeout=15,
        ).stdout
        for line in (u + "\n" + u2).splitlines():
            f = line.split()
            if len(f) >= 4 and f[0].endswith(".service"):
                rt["units"].append({"unit": f[0], "load": f[1], "active": f[2], "sub": f[3]})
    except Exception:
        pass

    # bundle web yang dibangun
    for pat in (
        os.path.join(root, "chiper_cli", "web_dist", "assets", "index-*.js"),
        os.path.join(root, "chiper_cli", "web_dist", "assets", "index-*.css"),
        os.path.join(root, "chiper_cli", "tui_dist", "**", "*.js"),
    ):
        for p in glob.glob(pat, recursive=True):
            rt["bundles"].append({
                "path": os.path.relpath(p, root),
                "size": os.path.getsize(p),
                "mtime": datetime.fromtimestamp(os.path.getmtime(p), timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            })

    # skill live terpasang
    live = Path(home) / "skills"
    if live.exists():
        rt["skills_live"] = sum(1 for _ in live.rglob("SKILL.md"))

    # versi wheel terpasang vs pyproject
    rt["version_pyproject"] = ""
    try:
        for line in (root / "pyproject.toml").read_text(encoding="utf-8").splitlines():
            if line.startswith("version ="):
                rt["version_pyproject"] = line.split("=", 1)[1].strip().strip('"')
                break
    except OSError:
        pass
    rt["version_installed"] = sh(
        f"'{home}/chiper-agent/venv/bin/python' -c 'import importlib.metadata as m; print(m.version(\"chiper-agent\"))' 2>/dev/null", root
    ) or sh("python3 -c 'import importlib.metadata as m; print(m.version(\"chiper-agent\"))' 2>/dev/null", root)
    return rt


def render_runtime(rt: dict) -> str:
    w = [""]
    w.append("## Runtime mesin ini (saat probe jalan)")
    w.append("")
    w.append("| Field | Nilai |")
    w.append("|---|---|")
    w.append(f"| CHIPER_HOME | `{rt['chiper_home']}` |")
    w.append(f"| versi pyproject | `{rt['version_pyproject']}` |")
    w.append(f"| versi terpasang | `{rt['version_installed'] or 'n/a'}` |")
    w.append(f"| skill live | {rt['skills_live']:,} |")
    w.append("")
    w.append("### Port mendengarkan")
    w.append("")
    if rt["ports"]:
        w.append("| port | addr | proses |")
        w.append("|---|---|---|")
        for p in rt["ports"]:
            w.append(f"| {p['port']} | `{p['addr']}` | {esc(p['proc'])[:100]} |")
    else:
        w.append("_tidak ada service chiper mendengarkan_")
    w.append("")
    w.append("### Unit systemd --user")
    w.append("")
    if rt["units"]:
        w.append("| unit | load | active | sub |")
        w.append("|---|---|---|---|")
        for u in rt["units"]:
            w.append(f"| `{u['unit']}` | {u['load']} | {u['active']} | {u['sub']} |")
    else:
        w.append("_tidak ada unit chiper*_")
    w.append("")
    w.append("### Bundle web ter-build")
    w.append("")
    if rt["bundles"]:
        w.append("| file | size | mtime |")
        w.append("|---|---|---|")
        for b in rt["bundles"][:20]:
            w.append(f"| `{b['path']}` | {fmt_size(b['size'])} | {b['mtime']} |")
    else:
        w.append("_belum ada bundle_")
    w.append("")
    return "\n".join(w)


def render_map(scan_res: dict, git: dict, rt: dict) -> str:
    recs = scan_res["records"]
    files = scan_res["files"]
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    total_loc = sum(r["loc"] for r in recs.values())
    total_size = sum(r["size"] for r in recs.values())

    out: list[str] = []
    w = out.append

    w("# CURRENT-MAP — Chiper Agent (generated)")
    w("")
    w("> **FILE INI HASIL GENERATE.** Jangan edit tangan — jalankan")
    w("> `scripts/map_probe.py` ulang. Hasil edit manual akan hilang.")
    w("")
    w("| Field | Nilai |")
    w("|---|---|")
    w(f"| generated_at | `{now}` |")
    w(f"| repo | `{git['remote']}` |")
    w(f"| branch | `{git['branch']}` |")
    w(f"| HEAD | `{git['short']}` ({git['commit_date']}) |")
    w(f"| dirty files | {git['dirty']} |")
    w(f"| ahead/behind | `{git['ahead_behind']}` |")
    w(f"| total files | **{len(files):,}** (reguler {scan_res.get('n_regular',0):,} + symlink {scan_res.get('n_links',0):,}) |")
    w(f"| total dirs | {len(scan_res['dirs']):,} |")
    w(f"| total LOC (terbaca) | {total_loc:,} |")
    w(f"| total size | {total_size/1024/1024:.1f} MB |")
    w(f"| code fingerprint | `{scan_res.get('code_sha','')[:16]}` |")
    w(f"| FULL-INDEX | `references/FULL-INDEX.txt` ({len(files):,} baris) |")
    w("")

    w(render_runtime(rt))

    w("## Komposisi per jenis file")
    w("")
    w("| kind | jumlah |")
    w("|---|---|")
    for k, v in sorted(scan_res["kind_count"].items(), key=lambda x: -x[1]):
        w(f"| {k} | {v:,} |")
    w("")

    w("## Peta folder tingkat atas")
    w("")
    w("| folder | file | langsung | isi |")
    w("|---|---|---|---|")
    top: dict[str, int] = {}
    for rel in files:
        parts = rel.split(os.sep)
        key = parts[0] if len(parts) > 1 else "(root)"
        top[key] = top.get(key, 0) + 1
    direct = scan_res["dir_file_count"]
    topset = {f.split(os.sep)[0] for f in files if os.sep in f}
    for k, v in sorted(top.items(), key=lambda x: -x[1]):
        if k == "(root)":
            sub = direct.get(".", 0)
            children = "/".join(sorted(topset)[:12])
        else:
            sub = direct.get(k, 0)
            kids = sorted({f.split(os.sep)[1] for f in files
                           if os.sep in f and f.split(os.sep)[0] == k and len(f.split(os.sep)) > 2})
            children = "/".join(kids[:12])
        w(f"| `{k}` | {v:,} | {sub:,} | {children} |")
    w("")

    # skills struktural
    w("## Peta skills/ (struktural)")
    w("")
    w("| kategori | SKILL.md | total file |")
    w("|---|---|---|")
    for cat, d in sorted(scan_res["skills"].items(), key=lambda x: -x[1]["files"]):
        w(f"| `skills/{cat}` | {d['skill_md']} | {d['files']:,} |")
    w("")
    w("Daftar nama skill per kategori ada di `references/SKILLS-INDEX.md`.")
    w("")

    # detail per prefix
    w("## Detail file per wilayah")
    w("")
    w("Setiap file di wilayah berikut didaftar satu per satu. Kolom `role`")
    w("diambil dari docstring/komentar pembuka file itu sendiri.")
    w("")

    grouped: dict[str, list[str]] = {}
    for rel in files:
        parts = rel.split(os.sep)
        topdir = parts[0] if len(parts) > 1 else ""
        if topdir in DETAIL_PREFIXES:
            grouped.setdefault(topdir or ".", []).append(rel)

    for topdir in sorted(grouped, key=lambda d: (d != ".", d)):
        rels = sorted(grouped[topdir])
        w(f"### `{topdir}/` — {len(rels):,} file")
        w("")
        w("| file | kind | LOC | size | role |")
        w("|---|---|---|---|---|")
        for rel in rels:
            r = recs.get(rel, {})
            role = esc(r.get("doc") or "")
            if r.get("link"):
                role = f"symlink -> {r['link']}" + (f" | {role}" if role else "")
            if not role and r.get("symbols"):
                role = "symbols: " + ", ".join(r["symbols"][:4])
            w(f"| `{rel}` | {r.get('kind','?')} | {r.get('loc',0)} | {fmt_size(r.get('size',0))} | {role[:150]} |")
        w("")

    # folder di luar detail prefix: hitung saja
    w("## Folder besar (dihitung, tidak dienumerasi baris-per-baris)")
    w("")
    w("Semua path tetap ada di `FULL-INDEX.txt`.")
    w("")
    w("| folder | file |")
    w("|---|---|")
    counted: dict[str, int] = {}
    for rel in files:
        topdir = rel.split(os.sep)[0] if os.sep in rel else ""
        if topdir not in DETAIL_PREFIXES:
            counted[topdir] = counted.get(topdir, 0) + 1
    for k, v in sorted(counted.items(), key=lambda x: -x[1]):
        w(f"| `{k}/` | {v:,} |")
    w("")

    return "\n".join(out)


def render_script_registry(scan_res: dict) -> str:
    recs = scan_res["records"]
    out: list[str] = []
    w = out.append
    w("# SCRIPT-REGISTRY — setiap script & fungsinya")
    w("")
    w("> Generated oleh `scripts/map_probe.py`. Satu baris per script/entrypoint.")
    w("> Fungsi diambil dari komentar pembuka, docstring, dan nama fungsi nyata.")
    w("")
    rows = []
    for rel, r in recs.items():
        if r["kind"] not in {"shell", "powershell", "js", "ts", "python"}:
            continue
        if r["loc"] < 3:
            continue
        rows.append((rel, r))
    rows.sort()

    w(f"Total script/entrypoint: **{len(rows)}**")
    w("")
    cur_top = None
    for rel, r in rows:
        top = rel.split(os.sep)[0] if os.sep in rel else "(root)"
        if top != cur_top:
            w(f"\n## `{top}`\n")
            w("| script | LOC | fungsi (nyata dari kode) | fungsi terdefinisi |")
            w("|---|---|---|---|")
            cur_top = top
        fn = esc(r.get("doc") or "")
        if not fn and r.get("n_functions"):
            fn = f"{r['n_functions']} fungsi, tanpa docstring"
        syms = ", ".join(s for s in r.get("symbols", [])[:8])
        w(f"| `{rel}` | {r['loc']} | {fn[:220]} | {esc(syms)[:180]} |")
    w("")
    return "\n".join(out)


def render_skills_index(scan_res: dict) -> str:
    out: list[str] = []
    w = out.append
    w("# SKILLS-INDEX — setiap skill di repo")
    w("")
    w("> Generated oleh `scripts/map_probe.py`.")
    w("")
    for cat, d in sorted(scan_res["skills"].items()):
        w(f"## `{cat}` — {d['skill_md']} skill, {d['files']:,} file")
        w("")
        for name in d["skills"]:
            w(f"- `{name}`")
        w("")
    return "\n".join(out)


# ----------------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------------

def default_root() -> Path:
    env = os.environ.get("CHIPER_AGENT_REPO")
    if env:
        return Path(env).expanduser().resolve()
    here = Path(__file__).resolve()
    # .../skills/devops/chiper-agent-rebuild/scripts/map_probe.py
    guess = here.parents[4]
    if (guess / "pyproject.toml").exists():
        return guess
    for cand in (Path.home() / "chiper", Path.home() / ".chiper" / "chiper-agent"):
        if (cand / "pyproject.toml").exists():
            return cand
    return Path.cwd()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    ap.add_argument("--out", default=None, help="direktori references/ tujuan")
    ap.add_argument("--check", action="store_true", help="bandingkan HEAD dengan log terakhir")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    root = Path(args.root).expanduser().resolve() if args.root else default_root()
    if not (root / "pyproject.toml").exists():
        print(f"✗ {root} bukan repo Chiper Agent (pyproject.toml tidak ada)", file=sys.stderr)
        return 2

    git = git_meta(root)

    if args.check:
        out_dir = Path(args.out).expanduser().resolve() if args.out else (
            Path(__file__).resolve().parents[1] / "references"
        )
        log = out_dir / "REBUILD-LOG.md"
        last = ""
        if log.exists():
            for line in log.read_text(encoding="utf-8").splitlines():
                if "head=" in line:
                    last = line.split("head=")[1].split()[0].strip("`")

        # Drift = ada perubahan DI LUAR skill ini sejak rebuild terakhir.
        # Commit yang cuma menyentuh skill ini (menulis log/peta) bukan drift.
        excl = "':(exclude)skills/devops/" + SKILL_DIR_NAME + "'"
        if last and re.fullmatch(r"[0-9a-f]{7,40}", last):
            committed = sh(
                f"git diff --name-only {last} HEAD -- . {excl}", root
            )
            dirty_now = sh(
                f"git status --porcelain -- . {excl}", root
            )
            changed = sorted({l.strip() for l in (committed + "\n" + dirty_now).splitlines() if l.strip()})
        else:
            changed = ["? (tidak ada entri log / head tidak valid)"]
        status = "FRESH" if not changed else "STALE"
        result = {
            "status": status,
            "head": git["short"],
            "last_logged": last or None,
            "code_changed_since_last_rebuild": changed[:25],
            "n_code_changed": len(changed),
            "skill_version": _skill_version(),
        }
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if status == "FRESH" else 1

    out_dir = Path(args.out).expanduser().resolve() if args.out else (
        Path(__file__).resolve().parents[1] / "references"
    )
    out_dir.mkdir(parents=True, exist_ok=True)

    if not args.quiet:
        print(f"→ scanning {root} ...", file=sys.stderr)
    res = scan(root)
    rt = runtime_meta(root)

    (out_dir / "FULL-INDEX.txt").write_text("\n".join(res["files"]) + "\n", encoding="utf-8")
    (out_dir / "CURRENT-MAP.md").write_text(render_map(res, git, rt), encoding="utf-8")
    (out_dir / "SCRIPT-REGISTRY.md").write_text(render_script_registry(res), encoding="utf-8")
    (out_dir / "SKILLS-INDEX.md").write_text(render_skills_index(res), encoding="utf-8")

    meta = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "root": str(root),
        "git": git,
        "files": len(res["files"]),
        "n_regular": res.get("n_regular", 0),
        "n_links": res.get("n_links", 0),
        "dirs": len(res["dirs"]),
        "loc": sum(r["loc"] for r in res["records"].values()),
        "kind_count": res["kind_count"],
        "runtime": {k: rt[k] for k in ("chiper_home", "skills_live", "version_pyproject", "version_installed")},
        "code_sha": res.get("code_sha", ""),
        "map_sha256": hashlib.sha256(
            (out_dir / "CURRENT-MAP.md").read_bytes()
        ).hexdigest()[:16],
    }
    (out_dir / "map-meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

    if not args.quiet:
        print(f"✓ {meta['files']:,} file, {meta['dirs']:,} folder, {meta['loc']:,} LOC")
        print(f"✓ tulisan: {out_dir}/CURRENT-MAP.md")
        print(f"✓ tulisan: {out_dir}/FULL-INDEX.txt")
        print(f"✓ tulisan: {out_dir}/SCRIPT-REGISTRY.md")
        print(f"✓ tulisan: {out_dir}/SKILLS-INDEX.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
