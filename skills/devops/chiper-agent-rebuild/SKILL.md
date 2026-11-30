---
name: chiper-agent-rebuild
description: "Peta penuh repo Chiper Agent (setiap file & folder, fungsi nyata tiap script) + prosedur rebuild/resync yang wajib mencatat flow ke skill ini. Load saat user menyebut rebuild/rebuild chiper agent/resync kode/update peta/audit struktur repo, atau saat perlu tahu di mana sesuatu hidup di codebase Chiper."
version: 1.0.0
author: Chiper
license: MIT
platforms: [linux, macos, windows]
metadata:
  chiper:
    tags: [chiper, rebuild, map, architecture, devops, self-updating]
    homepage: https://github.com/iamtubasya/chiper-agent
---

# Chiper Agent Rebuild

Skill ini punya dua pekerjaan yang saling mengunci:

1. **PETA** — daftar lengkap setiap file dan folder di repo Chiper Agent, plus fungsi
   nyata tiap script. Bukan ringkasan dari ingatan: di-generate langsung dari kode.
2. **FLOW REBUILD** — prosedur yang harus diikuti setiap kali membangun ulang,
   dan penutupnya **selalu** memperbarui skill ini.

Setiap kali user bilang "rebuild chiper agent", "resync kode", "update peta",
atau menanyakan struktur repo, langkah pertama adalah **cek drift**, bukan menjawab
dari ingatan.

---

## 0. Aturan yang tidak bisa dinegosiasi

| Aturan | Konsekuensi kalau dilanggar |
|---|---|
| **Rebuild TIDAK menaikkan `version:`** | Versi jadi tidak bermakna. Hanya `--bump --version X.Y.Z` yang boleh, dan hanya kalau user minta. |
| **Setiap rebuild WAJIB meng-update skill ini** | Peta jadi bohong. Sesi berikutnya kerja dari kode yang sudah tidak ada. |
| **Peta di-generate, bukan ditulis tangan** | Edit manual hilang saat probe berikutnya, dan tidak bisa dipercaya. |
| **Tidak ada file/folder yang di-skip** | `FULL-INDEX.txt` memuat setiap path. Kalau tidak ada di sana, itu bug probe. |
| **Baca file penuh, bukan sampel** | Kesimpulan dari separuh file = kesimpulan salah. `read_file` dengan offset/limit sampai habis. |

---

## 1. Cek drift dulu (selalu)

```bash
python3 ~/.chiper/skills/devops/chiper-agent-rebuild/scripts/map_probe.py --check
```

| Output | Artinya | Tindakan |
|---|---|---|
| `"status": "FRESH"` | Tidak ada perubahan kode di luar skill ini | Peta masih sah, lanjut |
| `"status": "STALE"` | Ada file kode berubah sejak rebuild terakhir (`code_changed_since_last_rebuild`) | **Wajib probe ulang dulu**, baru kerja |
| exit code `1` | Stale | sama seperti di atas |

Deteksi drift membandingkan **isi kode**, bukan hash commit: `git diff --name-only
<head-di-log> HEAD` dengan `:(exclude)skills/devops/chiper-agent-rebuild`, ditambah
`git status --porcelain`. Artinya commit yang hanya menulis log/peta (seperti commit
penutup rebuild) **tidak** memicu STALE palsu — kalau memakai hash commit, setiap
rebuild langsung diikuti alarm basi dan alarm itu jadi noise yang diabaikan.

Kalau STALE, jangan lanjut ke langkah lain dengan peta lama. Jalankan probe dulu:

```bash
python3 ~/.chiper/skills/devops/chiper-agent-rebuild/scripts/map_probe.py
```

Probe memindai **seluruh** repo: setiap file masuk `FULL-INDEX.txt`, setiap folder
masuk hitungan, dan setiap file di wilayah inti didaftar baris-per-baris di
`CURRENT-MAP.md` beserta peran yang diambil dari docstring/komentar file itu sendiri.

Durasi wajar: ~60–160 detik untuk ~185 ribu file. Kalau selesai dalam 2 detik,
curiga `--root` salah.

---

## 2. Baca peta sebelum menyentuh kode

Urutan baca yang benar:

| File | Isi | Kapan dipakai |
|---|---|---|
| `references/CURRENT-MAP.md` | Peta per folder + tabel file inti (kind, LOC, peran) + blok runtime | Cari "file ini ngapain", cek port/systemd/bundle |
| `references/SCRIPT-REGISTRY.md` | Setiap script + fungsi yang benar-benar terdefinisi di dalamnya | Cari entrypoint, cari fungsi, sebelum bikin script baru |
| `references/FULL-INDEX.txt` | Setiap path di repo, 1 baris per file (termasuk symlink compat) | Membuktikan ada/tidaknya file. Grep di sini, bukan di kepala |
| `references/SKILLS-INDEX.md` | Semua skill per kategori | Hitung skill, cek duplikat nama |
| `references/map-meta.json` | head, jumlah file (reguler vs symlink), LOC, sha peta | Bandingkan sebelum/sesudah |

Aturan pemakaian: **grep dulu, jangan ingat-ingat.** Contoh:

```bash
grep -c . ~/.chiper/skills/devops/chiper-agent-rebuild/references/FULL-INDEX.txt
grep "gateway/platforms" ~/.chiper/skills/devops/chiper-agent-rebuild/references/FULL-INDEX.txt
grep -n "^| \`tools/" ~/.chiper/skills/devops/chiper-agent-rebuild/references/CURRENT-MAP.md
```

---

## 3. Jalur rebuild

Tentukan dulu jalur mana yang berlaku — ketiganya punya konsekuensi berbeda.

| Jalur | Perintah | Kenapa beda |
|---|---|---|
| **Host / dev** (paling sering) | patch kode → `python3 -m pytest tests/... -o addopts=` → restart unit | Unit `systemctl --user`, `config.yaml` tidak live tanpa restart |
| **Web UI** | patch `web/src/` **dan** `packages/chiper-research-ui/dist/` → build → restart dashboard | Runtime memakai `dist/`, bukan `src/`. Patch satu sisi = inert |
| **Install baru** | `curl -fsSL .../main/install.sh \| bash` | `install.sh` root hanya shim → `scripts/install.sh` → clone → venv → `tools/skills_sync.py` |

Urutan wajib untuk jalur host:

```bash
cd ~/chiper
git rev-parse --short HEAD                 # catat SEBELUM
# ... lakukan perubahan ...
python3 -m pytest tests/ -o addopts= -q    # WAJIB hijau sebelum lanjut
systemctl --user restart chiper-agent      # dari dalam gateway ditolak → systemd-run --user
git rev-parse --short HEAD                 # catat SESUDAH
```

Kalau test merah: **jangan** lanjut ke langkah 4. Perbaiki dulu, atau catat sebagai
kegagalan nyata di log — jangan dilaporkan sebagai sukses.

---

## 4. Tutup dengan selfupdate (WAJIB)

Ini langkah yang membuat "setiap rebuild update flow ke skill" benar-benar terjadi.

```bash
python3 ~/.chiper/skills/devops/chiper-agent-rebuild/scripts/selfupdate.py \
  --note "rebuild: <apa yang berubah>" --sync
```

Yang dilakukan skrip ini:

1. Regenerate peta (`map_probe.py`) — peta tidak mungkin basi setelah langkah ini.
2. Tulis satu entri ke `references/REBUILD-LOG.md` berisi `head=`, jumlah file,
   LOC, sha peta, versi skill, catatan.
3. Bandingkan `SKILL.md` + `scripts/*.py` repo vs live (`~/.chiper/skills/...`)
   lewat md5, salin kalau beda (`--sync`).
4. Exit code: `0` beres, `3` probe gagal, `4` live belum sinkron.

**Naik versi — hanya kalau user minta eksplisit:**

```bash
python3 .../selfupdate.py --note "v1.1.0: tambah probe systemd" --bump --version 1.1.0
```

Tanpa `--bump`, skrip **menolak** menyentuh baris `version:`. Ini dikunci di kode,
bukan di dokumen. Kalau ragu: **jangan bump.**

---

## 5. Verifikasi terukur (bukan klaim)

Sebelum bilang "selesai", kumpulkan angka:

```bash
# 1. drift bersih setelah rebuild
python3 .../map_probe.py --check          # harus FRESH

# 2. jumlah file peta == isi index
grep -c . .../references/FULL-INDEX.txt
jq '.files' .../references/map-meta.json

# 3. md5 skill repo == live
md5sum ~/chiper/skills/devops/chiper-agent-rebuild/SKILL.md \
       ~/.chiper/skills/devops/chiper-agent-rebuild/SKILL.md

# 4. versi tidak berubah tanpa --bump
grep '^version:' .../SKILL.md

# 5. unit yang di-restart benar-benar hidup
systemctl --user is-active chiper-agent chiper-dashboard
```

Kalau 1–5 tidak terbukti, laporan harus bilang gagal di poin mana. Jangan
menyimpulkan sukses dari "kelihatannya jalan".

---

## 6. Jebakan yang sudah memakan korban

| Jebakan | Gejala | Penanganan |
|---|---|---|
| Runtime pakai `dist/` | Patch `src/` tidak berpengaruh apa pun | Patch dua-duanya, atau build ulang |
| `config.yaml` tidak live | Ubah config, perilaku tidak berubah | Restart unit |
| Restart dari dalam gateway ditolak | `systemctl --user restart` gagal | `systemd-run --user --on-active=Ns systemctl --user restart ...` |
| `skills_sync` keyed by `name:` | Dua skill beda folder, `name:` sama → satu dibuang diam-diam | Cek `SKILLS-INDEX.md` untuk nama dobel |
| Symlink kompatibilitas skill | Hitungan skill membengkak | `find -type f` saat menghitung |
| `git remote` membawa token | Kredensial bocor ke peta yang di-commit | Probe sudah meredact URL; jangan dimatikan |
| Probe dijalankan dari `--root` salah | Selesai dalam hitungan detik | Cek jumlah file di output |
| `build/` ikut dipindai | LOC dan file dobel | Sudah dikecualikan; jangan dihapus dari exclusion |
| **Disk penuh saat update** | `npm warn ENOSPC`, lalu tetap `✅ Chiper update finished.` | Kegagalan npm & skills_sync ditelan sebagai non-fatal → exit 0. Cek `df -h "$HOME"` dulu; sync manual setelah ruang lega |
| `/root/...` di log padahal user bukan root | Update jalan sebagai root → `HOME=/root` | Jalankan sebagai pemilik install: `sudo -u <user> -H bash -lc 'chiper update'`. Semua path wajib `$HOME`/`$CHIPER_HOME`, jangan pernah `/root` |
| Update bilang "Already up to date!" | 0 commit → **return tanpa sync skill** (`main.py:9031`) | `chiper-agent-rebuild/scripts/diagnose_update.py` untuk buktikan, lalu sync manual |

---

## 7. Kalau probe sendiri yang rusak

1. Jalankan dengan `--root` eksplisit dan lihat jumlah file di output.
2. Bandingkan `grep -c . FULL-INDEX.txt` dengan `find . -type f | wc -l` (di luar
   exclusion). Beda besar = ada folder yang salah dikecualikan.
3. Perbaiki `scripts/map_probe.py`, jalankan ulang, lalu **patch SKILL.md ini**
   dengan jebakan baru yang ditemukan — skill yang tidak diperbarui jadi beban.
4. Tutup dengan `selfupdate.py --note "fix probe: ..."` seperti biasa (tanpa bump).
