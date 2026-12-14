# -*- coding: utf-8 -*-
"""
tts.py - pembuat voiceover Bahasa Indonesia dari dialog.json (edge-tts, gratis, tanpa API key).

Kenapa ada berkas ini: skill aslinya ditulis untuk Claude Chat yang TIDAK punya mesin suara
("tidak ada mesin TTS di sini, jangan mengarang suara"). Di Chiper ada edge-tts, jadi dialog
bisa langsung jadi suara, bukan cuma draf bisu.

Pakai:
  <py> tts.py dialog.json --out <folder_proyek>            # tulis VO + naskah + dur.json
  <py> tts.py dialog.json --out <folder_proyek> --rasio 9:16 --judul "Judul"
  <py> tts.py --daftar-suara                               # tampilkan suara id-ID yang tersedia

dialog.json (paling sederhana, satu adegan = satu baris):
[
  {"narasi": "Halo teman-teman! Hari ini kita bahas inflasi."},
  {"narasi": "Inflasi adalah kenaikan harga barang secara umum.", "who": "wanita"},
  {"narasi": "Contohnya harga roti naik.", "who": "pria", "rate": "-8%", "pitch": "-2Hz"}
]

Field per baris (semua opsional kecuali narasi):
  narasi  teks yang diucapkan (WAJIB) - boleh ditandai **kata** / \\n, tag akan dibersihkan
  who     "pria" | "wanita" untuk memilih suara (default: bergilir pria, wanita, pria, ...)
  voice   nama suara edge-tts eksplisit, menimpa `who`
  rate    mis. "+8%" / "-10%" (default 0)
  pitch   mis. "+12Hz" / "-3Hz" (default 0)
  gap     jeda dalam detik SETELAH baris ini (default 0.35; baris terakhir 0.55)

Hasil di --out:
  input/vo.mp3         gabungan semua baris, dengan jeda -> dipakai skill sebagai `vo`
  input/naskah.txt     naskah bersih (gabungan semua narasi, urut)
  input/dur.json       durasi tiap baris + batas waktu (untuk QC sinkron)
Cetak akhir: DURASI_VO=<detik> dan peringatan kalau ada baris yang gagal.

Kalau file `--tanda <n>` diberikan, jalankan ulang hanya kalau nilai ini berubah.
"""
import os, sys, json, re, asyncio, argparse, subprocess, shutil, tempfile

# dua suara id-ID neural: pria (Ardi) dan wanita (Gadis). Gratis, tanpa API key.
SUARA = {"pria": "id-ID-ArdiNeural", "wanita": "id-ID-GadisNeural"}
# beberapa varian supaya dua tokoh tidak terdengar identik
VARIAN = {
    "pria":   {"rate": "+0%", "pitch": "-2Hz"},
    "wanita": {"rate": "+2%", "pitch": "+14Hz"},
}


def bersih(t):
    """Buang tag [excited] / penanda **tebal** dan \\n — TTS tidak boleh membacanya."""
    t = re.sub(r"\[[^\]]{1,40}\]", " ", t or "")
    t = t.replace("**", " ").replace("\\n", ", ").replace("\n", " ")
    t = re.sub(r"\s+", " ", t)
    return t.strip()


def durasi(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except Exception:
        return 0.0


async def _satu(teks, voice, rate, pitch, out, cuba=3):
    import edge_tts
    for i in range(cuba):
        try:
            c = edge_tts.Communicate(teks, voice, rate=rate, pitch=pitch)
            await c.save(out)
            if os.path.exists(out) and os.path.getsize(out) > 512:
                return True
            raise RuntimeError("file kosong")
        except Exception as e:                     # jaringan putus / rate limit
            if i == cuba - 1:
                print(f"[GAGAL] {voice}: {e}", file=sys.stderr)
                return False
            await asyncio.sleep(1.5 * (i + 1))
    return False


async def bangun(baris, tmp):
    hasil = []
    for i, b in enumerate(baris):
        who = b.get("who") or ("pria" if i % 2 == 0 else "wanita")
        v = b.get("voice") or SUARA.get(who, SUARA["pria"])
        var = VARIAN.get(who, VARIAN["pria"])
        rate = b.get("rate") or var["rate"]
        pitch = b.get("pitch") or var["pitch"]
        p = os.path.join(tmp, f"{i:03d}.mp3")
        ok = await _satu(bersih(b["narasi"]), v, rate, pitch, p)
        hasil.append((i, p if ok else None, v, bool(ok)))
    return hasil


def gabung(hasil, baris, out_mp3, tmp):
    """Gabung potongan dengan jeda, lewat ffmpeg concat filter (sample rate disamakan)."""
    daftar, t, dur = [], 0.0, []
    for i, p, v, ok in hasil:
        if not ok:
            dur.append({"i": i, "mulai": t, "selesai": t, "dur": 0.0, "gagal": True})
            continue
        d = durasi(p)
        daftar.append(p)
        dur.append({"i": i, "mulai": round(t, 3), "selesai": round(t + d, 3), "dur": round(d, 3), "voice": v})
        gap = baris[i].get("gap")
        gap = 0.55 if (gap is None and i == len(baris) - 1) else (0.35 if gap is None else float(gap))
        if gap > 0:
            sil = os.path.join(tmp, f"gap{i:03d}.mp3")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                            f"anullsrc=r=24000:cl=mono", "-t", str(gap), "-c:a", "libmp3lame", "-q:a", "9", sil],
                           check=True)
            daftar.append(sil)
        t += d + gap
    if not daftar:
        sys.exit("[GAGAL] tidak ada baris yang berhasil dibuat")
    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w") as f:
        for p in daftar:
            f.write("file '%s'\n" % p.replace("'", "'\\''"))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-ar", "24000", "-ac", "1", "-c:a", "libmp3lame", "-q:a", "4", out_mp3], check=True)
    return dur, t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dialog", nargs="?", help="dialog.json (list baris bernarasi)")
    ap.add_argument("--out", help="folder proyek tujuan")
    ap.add_argument("--rasio", default="16:9", choices=["16:9", "9:16"])
    ap.add_argument("--judul", default=None)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--daftar-suara", action="store_true")
    a = ap.parse_args()

    if a.daftar_suara:
        subprocess.run([sys.executable, "-m", "edge_tts", "--list-voices"])
        return
    if not a.dialog or not a.out:
        sys.exit("[GAGAL] butuh: tts.py dialog.json --out <folder_proyek>")

    baris = json.load(open(a.dialog, encoding="utf-8"))
    if not isinstance(baris, list) or not baris:
        sys.exit("[GAGAL] dialog.json harus list tidak kosong")
    for i, b in enumerate(baris):
        if not isinstance(b, dict) or not bersih(b.get("narasi")):
            sys.exit(f"[GAGAL] baris {i} tidak punya 'narasi' yang bisa diucapkan")

    os.makedirs(os.path.join(a.out, "input"), exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="tts-")
    try:
        hasil = asyncio.run(bangun(baris, tmp))
        gagal = [i for i, p, v, ok in hasil if not ok]
        if gagal:
            print(f"[PERIKSA] baris gagal dibuat: {gagal} (ulangi perintah yang sama, jaringan sering pulih)")
        vo = os.path.join(a.out, "input", "vo.mp3")
        dur, total = gabung(hasil, baris, vo, tmp)
        naskah = os.path.join(a.out, "input", "naskah.txt")
        with open(naskah, "w", encoding="utf-8") as f:
            f.write("\n".join(bersih(b["narasi"]) for b in baris) + "\n")
        json.dump({"total": round(total, 3), "baris": dur}, open(os.path.join(a.out, "input", "dur.json"), "w"),
                  indent=1, ensure_ascii=False)
        print("VO", vo)
        print("NASKAH", naskah)
        print("DURASI_VO", round(durasi(vo), 3))
        print("BARIS", len(baris), "gagal", len(gagal))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
