# Putaran per fitur (Fase 3)

Satu fitur dikerjakan sampai selesai sebelum mengambil berikutnya. Fitur = satu paket di `docs/paket-kerja.md`
bila berkas itu ada; bila belum, satu menu di FSD.

Perubahan kecil pada fitur yang sudah ada (tanpa migrasi, tanpa ubah hak akses, tanpa menu baru) juga satu
putaran, tetapi ringkas: Siapkan hanya requirement yang terdampak, Rencana 1-2 baris, test perubahan itu
ditambah test fitur yang sudah ada. Syarat selesai tetap sama.

| Langkah | Isi |
|---|---|
| 1. Siapkan | Ambil satu fitur: urutan `docs/paket-kerja.md`; bila belum ada, dependensi lalu prioritas. Baca ID requirement dan OQ-nya. Yang ambigu atau bertabrakan ditanyakan, tidak ditebak. Periksa alat test (lihat di bawah) |
| 2. Rencana | Tulis singkat data, hak akses, test, nama branch, dan commit yang akan dibuat, lalu tunggu persetujuan (lihat di bawah) |
| 3. Code | Buat branch fitur, lalu `coder-monolith` + `ui-ux`: backend dan halamannya sekaligus |
| 4. Test | `project-sqa` `write`, lalu `run` |
| 5. Preview | Jalankan aplikasi: coba alur utama, satu kasus gagal, dan lebar 360px bila fitur punya layar (lihat di bawah) |
| 6. Debug | Gagal di langkah 4 atau 5: klasifikasikan dengan `project-sqa triage`, lalu kembali ke langkah 3 |
| 7. Selesai | Penuhi syarat selesai di bawah, baru ambil fitur berikutnya |

## Alat test

Di langkah Siapkan, pastikan alat test untuk level yang dibutuhkan sudah terpasang. Belum ada: usulkan
pemasangannya (usulan per stack di `level-strategy.md` milik skill `project-sqa`; bawaan dari OQ di
`docs/fondasi.md`) sebelum Code, dan jangan memasang tanpa persetujuan. Selama belum ada, cek sementara (skrip di
luar repo, tanpa memasang paket di proyek) boleh untuk Preview dan Debug, mengikuti aturan lingkungan bersama.
Cek sementara tidak menggantikan syarat selesai 1.

## Rencana dan persetujuan

- Rencana ditulis di percakapan; agen yang menerima tugas menulisnya di laporan. Tidak perlu berkas baru.
- Tunggu persetujuan sebelum Code, kecuali penugasannya sudah menyetujui rencana itu. Agen yang tidak bisa
  menunggu: berhenti dan lapor rencananya.
- Rencana yang disetujui mencakup test yang tercantum (tidak perlu persetujuan `project-sqa plan` lagi),
  branch, dan commit lokal.

## Branch dan commit

- Satu branch per fitur, dibuat sebelum Code dari branch dasar proyek; nama mengikuti `git-convention`.
- Commit lokal setelah syarat selesai 1 (bila alat test ada) dan 2 lolos, sebelum minta penerimaan, supaya yang
  ditinjau tetap. Perbaikan sesudahnya menjadi commit baru.
- Push, PR, dan merge hanya bila diminta.

## Requirement berubah

Perilaku yang berbeda dari FSD, atau belum ada di sana: `project-scoping revisi` dulu, baru Code. `docs/`
dipegang pihak lain: minta revisi ke pemegangnya dan tunggu. Code mendahului revisi hanya bila pengguna
mengizinkan; catat di laporan, dan fitur belum `Selesai` sampai FSD dan RTM menyusul.

## Preview

- Pakai peramban terpisah (profil sendiri atau headless), bukan sesi pengguna.
- Pakai akun uji bawaan proyek atau buat sendiri; jangan mengubah akun atau sandi pengguna.
- Beri penanda pada data uji. Setelahnya hapus hanya yang dibuat sendiri, dan lapor yang tersisa.
- Server dan database yang dipakai bersama: jangan reset, jangan hentikan proses yang tidak dijalankan sendiri,
  dan beri tahu bahwa data uji sempat terlihat. Produksi tidak dipakai untuk uji.

## Batas ulang

- Kembali ke Code paling banyak 3 kali per fitur. Masih gagal setelah itu: berhenti, tandai `Blocked`, dan lapor
  (apa yang gagal, yang sudah dicoba, usulan).
- Cacat UX tanpa requirement: kelas tersendiri di `project-sqa triage`. Yang diperbaiki dihitung dalam batas ini.
- Requirement ambigu atau bertabrakan: langsung tanyakan; tidak dihitung sebagai percobaan.
- Requirement salah atau usang: keluar lewat `project-scoping revisi`, atas keputusan pengguna.

## Syarat selesai

Berurutan, semuanya wajib:

1. Test requirement fitur itu lulus. Test case level Acceptance (UAT) dan test alur WF dijalankan di Fase 4.
   Tanpa alat test, fitur belum selesai.
2. "Cek sebelum selesai" di file stack `coder-monolith` lolos. Sebelum menjalankan perintah yang menghapus data
   (reset atau migrasi ulang database, test yang mengosongkan database), pastikan database itu tidak sedang
   dipakai; bila dipakai atau tidak pasti, jangan jalankan tanpa persetujuan.
3. RTM diisi (`project-sqa report`) oleh agen yang menjalankan putaran. Dilarang menulis `docs/` atau Sheet:
   serahkan isinya (test case, status, bukti, usulan test case baru) di laporan untuk diisi pemegangnya.
   Perilaku yang belum punya test case: usulkan test case-nya.
4. Pengguna menerima hasilnya: tunjukkan yang dibangun, hasil test dan preview, serta yang belum, lalu tunggu.
   Ditolak: kembali ke langkah 3 (tidak dihitung dalam batas 3 kali); bila yang berubah requirement-nya, `revisi`.

## Status

Saat meminta penerimaan, tandai `Menunggu penerimaan` di Status paket `docs/paket-kerja.md`; bila berkas itu
belum ada, di `docs/status.md`. Setelah pengguna menjawab, agen yang menerima jawabannya mencatat hasilnya:
diterima dan syarat 1-3 terpenuhi menjadi `Selesai`, ditolak kembali `Berjalan`. Tanpa jawaban eksplisit,
status tidak berubah. Dilarang menulis `docs/`: tulis statusnya di laporan untuk dicatat pemegangnya.
