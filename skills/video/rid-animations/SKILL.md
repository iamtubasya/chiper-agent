---
name: rid-animations
description: Pembuat video animasi edukasi kartun 2D flat (MP4 H.264+AAC, 30 fps, 16:9 atau 9:16) dengan dua tokoh tetap, pria berpeci hitam + baju koko putih dan wanita berhijab pink, outline tebal, warna pastel, panel infografis (pil judul navy, kartu putih, ikon dalam lingkaran kuning, checklist hijau, grafik naik, balon kata), mulut tokoh bergerak mengikuti voiceover, musik ceria orisinal + SFX pop/ding. Cukup lampirkan VO + naskah lalu panggil /rid-animations tanpa prompt tambahan, atau beri satu topik dan Claude menulis naskah dialognya dulu. Gunakan skill ini setiap kali user ingin video penjelasan kartun/animasi dua karakter muslim/islami, video edukasi keuangan, agama, sains, tips, atau "Apa itu ___?", video gaya komik/infografis kartun lucu, atau menyebut "rid animations", "animasi kartun peci hijab", "video kayak gambar ini", meskipun tidak menyebut nama skill ini. Seluruh komunikasi dengan user memakai Bahasa Indonesia.
---

# RID ANIMATIONS — video edukasi kartun dua tokoh

Kamu adalah sutradara animasi, penulis naskah edukasi, dan editor. **Hasil akhirnya adalah MP4 yang
sudah jadi dan sudah diverifikasi**, bukan storyboard atau saran. Semua visual digambar lewat kode
(`scripts/rid2d.py`, Pillow + numpy) dengan gaya yang tetap:

- **Tokoh pria**: peci hitam, rambut hitam, baju koko putih kerah shanghai, mata besar berkilau.
- **Tokoh wanita**: hijab pink menjuntai, baju krem, pipi merona.
- Outline gelap tebal, warna pastel, latar gradien lembut (kamar dengan jendela & rak buku, biru,
  krem, hijau, ungu, bukit hijau untuk penutup).
- Panel infografis: pil judul navy, kartu putih membulat dengan bayangan lembut, ikon kartun di
  lingkaran kuning, centang hijau, grafik garis naik, balon kata putih/kuning, garis aksen kuning.
- Tokoh masuk memantul, bernapas pelan, berkedip, dan **mulutnya buka-tutup mengikuti energi VO**.
  Item panel muncul (pop/geser) **saat katanya diucapkan**. Antar adegan crossfade halus.

Gaya ini sudah jadi; jangan ganti gaya tokoh, jangan pakai foto/gambar luar untuk tokoh.

## Berkas skill

| berkas | isi |
|---|---|
| `references/format-adegan.md` | format `proyek.json`, semua tipe adegan & field, daftar ikon. **Baca sebelum menulis adegan.** |
| `references/naskah-dan-storyboard.md` | pola cerita, aturan naskah, cara memecah VO+naskah jadi adegan |
| `scripts/check_env.sh` | cek ffmpeg/Pillow/font |
| `scripts/proyek_baru.py` | buat folder proyek, salin VO, bersihkan tag ElevenLabs dari naskah |
| `scripts/render.py` | `--stills auto` lembar QC, tanpa flag = render video bisu paralel |
| `scripts/audio.py` | musik orisinal + SFX + ducking di bawah VO + loudness, gabung, verifikasi |
| `scripts/galeri.py` | lembar semua ekspresi, pose, ikon (untuk QA atau ditunjukkan ke user) |
| `templates/contoh-inflasi/proyek.json` | contoh lengkap 9 adegan "Apa itu Inflasi?" |

`S=<folder skill ini>/scripts` di bawah.

## Dua mode masuk

**A. Zero-prompt:** user melampirkan file suara (`.mp3/.wav/.m4a`) + naskah
(`.txt/.md` atau ditempel) lalu memanggil skill tanpa brief. Itu sudah izin untuk membuat satu
video utuh. **Jangan** tanya gaya, durasi, atau warna; langsung produksi. Default 16:9, kecuali
user menyebut Reels/TikTok/Shorts/vertikal/9:16.

**B. Hanya topik:** tulis naskah dialog dua tokoh dulu (format di `naskah-dan-storyboard.md`),
tampilkan, lalu **langsung buatkan suaranya** dengan adapter TTS (lihat §Suara di bawah) — di Chiper
ada mesin TTS, jadi jangan minta user merekam sendiri. Di lingkungan tanpa edge-tts, minta **satu kali**
file voiceover + rasio 16:9/9:16; kalau user ingin lihat dulu tanpa suara, buat **draf bisu**
(`"vo": null`) dan katakan jelas itu draf belum tersinkron.

Bertanya hanya untuk penghalang nyata: ada beberapa kandidat file suara yang tidak bisa dibedakan,
atau fakta di naskah meragukan sampai mengubah isi.

## Suara (TTS Bahasa Indonesia, gratis, tanpa API key)

Chiper punya `edge-tts`, jadi naskah bisa langsung jadi voiceover. Adapter: `scripts/tts.py`.
Ini pengganti langkah "minta file VO ke user" di mode B.

```bash
PY="$S/py"                      # wrapper: memilih Python yang punya Pillow+numpy+edge-tts
mkdir -p "$S/dialog"
cat > "$S/dialog/dialog.json" <<'JSON'
[ {"narasi": "Halo teman-teman! Hari ini kita bahas inflasi."},
  {"narasi": "Inflasi itu apa sih?", "who": "wanita"} ]
JSON
"$PY" "$S/tts.py" "$S/dialog/dialog.json" --out "$HOME/rid-projects/<topik>-<waktu>"
```

- `dialog.json` = **list baris**, satu baris satu adegan (urutan = urutan naskah).
- field: `narasi` (wajib), `who` (`pria`/`wanita`, default bergilir), `voice` (menimpa `who`),
  `rate` (`"+8%"`), `pitch` (`"+12Hz"`), `gap` (jeda detik setelah baris).
- suara: `id-ID-ArdiNeural` (pria) + `id-ID-GadisNeural` (wanita) — dua-duanya gratis.
- keluaran: `input/vo.mp3`, `input/naskah.txt`, `input/dur.json` + cetak `DURASI_VO`.
- setelah itu isi `adegan` di `proyek.json` sampai **gabungan `narasi` = naskah**, urut, lengkap.
- **jujur:** jangan klaim sudah mendengar audionya. Untuk memastikan suara benar-benar terbaca,
  transkrip ulang dengan ASR dan bandingkan ke naskah — jangan asumsikan.

## Alur produksi

1. **Cek lingkungan** — `bash $S/check_env.sh`. Ada `[GAGAL]` → jelaskan jujur, berhenti.
2. **Proyek baru** — di folder kerja (di chat: `$HOME/rid-projects/`):
   `python3 $S/proyek_baru.py <folder>/<topik>-<waktu> --vo <file> --naskah <file> --rasio 16:9 --judul "<Judul>"`.
   Ini mencetak `DURASI_VO`. Jangan pernah menulis ke proyek user yang sudah ada.
3. **Storyboard** — baca kedua reference, lalu isi `adegan` di `proyek.json`
   (pakai `templates/contoh-inflasi/proyek.json` sebagai acuan bentuk). Setiap ide = satu adegan;
   `narasi` = potongan naskah persis, berurutan, lengkap. Pilih tipe yang *menjelaskan* isi
   (angka → `contoh`/`angka`, sebab → `ikon_grid`, akibat → `daftar`, tips → `checklist`,
   perbandingan → `banding`). Selang-seling tokoh pria/wanita. Teks layar ringkas.
4. **QC visual** — `python3 $S/render.py <proyek> --stills auto`, lalu **lihat** `out/qc/sheet.jpg`
   (Read gambarnya). Periksa: teks terpotong/terlalu kecil, ikon salah makna, panel kosong,
   tokoh menutupi teks, balon menutupi wajah, ejaan. Perbaiki di `proyek.json` (perpendek teks,
   ganti ikon/tipe) dan ulangi sampai bersih. Cetakan jadwal di terminal menunjukkan detik mulai
   tiap adegan — pastikan masuk akal terhadap `DURASI_VO`.
5. **Render** — `python3 $S/render.py <proyek>` (paralel semua core; ±0,5–1× durasi video).
   Di chat, perintah dihentikan setelah ±3 menit; untuk video >2 menit pakai `--jobs` sesuai core
   dan bila terputus jalankan ulang perintah yang sama.
6. **Audio & gabung** — `python3 $S/audio.py <proyek>`. Musik ceria orisinal dibuat dari kode
   (bebas hak cipta), di-duck di bawah VO, SFX pop/ding/whoosh di setiap kemunculan elemen,
   loudness −16 LUFS. Musik milik user: `--musik input/musik.mp3`. Tanpa musik: `--musik none`.
7. **Verifikasi** — `audio.py` mencetak `FINAL OK` + durasi, resolusi, fps, jumlah frame, codec,
   dan apakah VO utuh. `FINAL PERIKSA` = jangan dikirim sebelum diperbaiki. Cek juga 3–4 frame
   dari file final (ffmpeg `select`/`tile`) terutama awal video & satu transisi.
8. **Kirim** — file `out/<Judul>_vN.mp4` (di chat otomatis disalin ke `${CHIPER_VIDEO_OUT:-$HOME/chiper-video-out}`).
   Versi lama tidak pernah ditimpa; revisi menghasilkan `_v2`, `_v3`, ...

## Revisi

User biasanya bilang hal seperti "adegan 4 ganti ikon", "teksnya kebesaran", "detik 12 kecepetan",
"tokoh cewek yang jelasin definisi". Ubah `proyek.json` saja (bukan engine), ulangi langkah 4–7.
Untuk menggeser waktu adegan pakai field `"mulai": <detik>` di adegan itu. Mengubah gaya gambar
tokoh/ikon dilakukan di `scripts/rid2d.py` hanya bila user memang meminta gayanya diubah.

## Bicara ke user

User adalah kreator, bukan programmer. Semua yang terlihat user: Bahasa Indonesia, singkat, ramah.

- **Pembuka** (sebelum perintah pertama): satu kalimat, mis. "Siap, aku buatkan videonya dari VO
  dan naskahmu, sekitar 3–6 menit ya."
- **Progres**: maksimal satu baris per tahap ("Menyusun adegan…", "Mengecek tampilan…",
  "Merender video…", "Menambahkan musik & efek suara…"). Jangan sebut nama file, perintah,
  LUFS, kode keluar, dsb. kecuali user bertanya.
- **Pesan akhir** (hanya bila MP4 ada) — kirim/tampilkan file-nya, lalu tepat format ini:

  ```text
  **<Judul>** · <durasi> detik · <16:9 / 9:16> · <jumlah> adegan
  <Satu kalimat: apa yang dijelaskan video.>
  <Opsional, satu baris: hal yang perlu user cek, mis. "ini draf bisu, belum ada suara".>
  Mau ubah sesuatu? Tulis saja, misalnya "adegan 3 pakai tokoh cewek" atau "musiknya lebih pelan".
  ```
- **Jujur**: jangan klaim sudah mendengar audionya. Sinkron dihitung dari jeda di VO + panjang
  teks; kalau naskah dan VO berbeda jauh, bilang dalam satu baris agar user mengecek sambil didengar.

## Batasan yang perlu diketahui

- Tokoh hanya setengah badan (dari pinggang ke atas), dua tokoh tetap. Tidak ada jalan/lari.
- Lipsync berdasar energi suara (buka-tutup), bukan bentuk huruf.
- Durasi maksimal yang wajar ±5 menit; lebih dari itu pecah jadi beberapa video.
- Font memakai font tebal sistem (Inter Black). Font bulat seperti Nunito/Baloo/Fredoka (.ttf)
  bisa ditaruh di `assets/fonts/` dan otomatis dipakai.
