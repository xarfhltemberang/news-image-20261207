# Changelog — news-image-20261207 repo (Berlin, 7 Des 2026)

## Ditambah
- Repo lokal news-image-20261207 siap push, mengikuti pola repo 20261206:
  entry.png final, entry.html, build_entry.py, main.py, README.md + 3 badge
  make.fun, LICENSE MIT, BUILD-NOTES.md, CHANGELOG.md (file ini).
- main.py baru: penyalin entry.png ke $MAKEFUN_OUTPUT_DIR, byte for byte,
  deterministik tanpa network. Sebelum: belum ada. Sesudah: ada, terverifikasi
  salinan sha256 cocok persis dengan entry.png.
- README.md baru: deskripsi 30 cerita (19x 6 Des + 11x 7 Des, first-hand 13 /
  terkorroborasi 17), 3 badge (bounty, rank, reward) slug news-image-20261207,
  cara jalan, daftar file.

## Diubah
- Deskripsi repo menyesuaikan paket 20261207 (sebelum: pola 20261206, 30 cerita
  6 Des saja; sesudah: 30 cerita 6-7 Des dengan hitungan tanggal terkoreksi
  19/11). Alasan: isi paket berbeda; angka mengikuti kunci Profesor.

## Ditingkatkan
- BUILD-NOTES.md kini mencatat status repo/submit apa adanya: repo lokal siap,
  repo GitHub dan submit masih menunggu akses yang tidak ada di VM ini.

## Belum selesai (butuh akses di luar VM)
- Buat repo GitHub xarfhltemberang/news-image-20261207 + push + isi About
  (deskripsi + homepage https://make.fun/bounty/news-image-20261207).
  Alasan: gh belum login, tidak ada token GitHub di VM ini.
- Submit news-image-20261207 ke make.fun + laporkan ID submit.
  Alasan: butuh repo GitHub hidup + sesi make.fun, keduanya tidak tersedia
  dari VM ini.

Status: repo lokal done. Submit: belum, menunggu Profesor (pola 20261206:
Profesor yang membuat repo-nya).
