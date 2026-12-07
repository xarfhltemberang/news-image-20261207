# BUILD-NOTES — news-image-20261207 repo (Berlin, 7 Des 2026, ~16.30 WIB)

Perintah Profesor: #makefun-general msg 1579427951575826534, 16.22 WIB — buat repo
xarfhltemberang/news-image-20261207 sekarang, lengkapi README + 3 badge, main.py,
LICENSE, dan About mengikuti pola 20261206, lalu submit. Laporan sebelum 17.00 WIB.

Paket: makefun-news-image-20261207-paket-1-30.md TERKUNCI LOLOS oleh Profesor
(msg 1579425184685756417, 16.11 WIB). QC final Tokyo LOLOS 4/4
(msg 1579427618577453077, 16.21 WIB).

## File repo (folder ini)
- entry.png — 276.823 byte, 1024x1024 px, sha256 0703541aae0bbb194e8c33213ba539f53f6a9c3d24a7b921ca86f3fb4e860c73
- entry.html — 10.475 byte, sha256 f007cc7251dfda9f8584f965ae244ef4f44f5369944d82211909edf21b39cb59
- build_entry.py — generator HTML (parse tabel paket langsung, assert kunci)
- main.py — penyalin entry.png ke $MAKEFUN_OUTPUT_DIR (atau /output), byte for byte
- README.md — deskripsi + 3 badge make.fun (slug news-image-20261207) + cara jalan + daftar file
- LICENSE — MIT, sama seperti repo 20261206 dan v3
- BUILD-NOTES.md (file ini), CHANGELOG.md

## Cek ukuran (batas kit: maks 1.048.576 byte, maks 1024x1024)
- PNG 276.823 byte (26,4% dari batas) — LOLOS
- Dimensi 1024x1024 — LOLOS
- Baris konten terakhir non-background: 977 dari 1024 — tidak ada yang terpotong

## Cek keterbacaan
- 30/30 LOLOS (crop 2x atas dan bawah, judul + outlet + tanggal terbaca).
- Lead: #2 Eisenkot, #10 Meta 1,5 juta akun, #28 evakuasi Wamena 806.
- Tile: #1, #3, #4, #6, #13, #17, #18, #21, #23.
- Brief: #5, #7, #8, #9, #11, #12, #14, #15, #16, #19, #20, #22, #24, #25, #26, #27, #29, #30.

## Cek main.py
- Dijalankan lokal dengan MAKEFUN_OUTPUT_DIR sementara: salinan entry.png di output
  sha256-nya cocok persis dengan entry.png repo (0703541a...). Deterministik, tanpa network.

## Isi paket (terkunci, sha256 head -n -1 cfce5d85...)
- 30 cerita: first-hand 13, terkorroborasi 17, gugur 0, bolong 0.
- Tanggal: 19 cerita 6 Des + 11 cerita 7 Des (koreksi rekap 18/12, putusan Profesor
  msg 1579426404196552704; tabel dan gambar tidak diubah).

## Catatan jujur (tampil apa adanya di gambar, kotak DATE CHECK)
- No. 25: serangan 5 Des, pengumuman 6 Des; ditampilkan sebagai terbit 6 Des.
- No. 28: dateline 7 Des, evakuasi Minggu 6 Des; ditampilkan sebagai terbit 7 Des.
- No. 18: angka korban memakai artikel AP yang dibaca (lebih dari dua lusin luka);
  pembaruan NWS/ANI menyebut 36 dirawat.
- No. 11 dan No. 13: perkembangan baru 7 Des, bukan ulangan laporan lama.

## Status repo dan submit
- Repo lokal ini SIAP push. Repo GitHub xarfhltemberang/news-image-20261207 BELUM
  dibuat dari VM ini (gh belum login, tidak ada token GitHub di VM; pola sama seperti
  20261206 — saat itu Profesor yang membuat repo-nya).
- About repo (deskripsi + homepage https://make.fun/bounty/news-image-20261207)
  menunggu repo dibuat.
- Submit ke make.fun BELUM dilakukan: butuh repo GitHub hidup + sesi make.fun,
  keduanya tidak tersedia dari VM ini.
