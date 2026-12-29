# Putaran per fitur (Fase 3)

Satu fitur dikerjakan sampai selesai sebelum mengambil berikutnya. Fitur = satu paket di `docs/paket-kerja.md`
bila berkas itu ada; bila belum, satu menu di FSD.

| Langkah | Isi |
|---|---|
| 1. Siapkan | Ambil satu fitur: urutan `docs/paket-kerja.md`; bila belum ada, dependensi lalu prioritas. Baca ID requirement dan OQ-nya. Yang ambigu atau bertabrakan ditanyakan, tidak ditebak |
| 2. Rencana | Tulis singkat data, hak akses, dan test yang akan dibuat |
| 3. Code | `coder-monolith` + `ui-ux`: backend dan halamannya sekaligus |
| 4. Test | `project-sqa` `write`, lalu `run` |
| 5. Preview | Jalankan aplikasi: coba alur utama, satu kasus gagal, dan lebar 360px bila fitur punya layar |
| 6. Debug | Gagal di langkah 4 atau 5: klasifikasikan dengan `project-sqa triage`, lalu kembali ke langkah 3 |
| 7. Selesai | Penuhi syarat selesai di bawah, baru ambil fitur berikutnya |

## Batas ulang

- Kembali ke Code paling banyak 3 kali per fitur. Masih gagal setelah itu: berhenti, tandai `Blocked`, dan lapor
  (apa yang gagal, yang sudah dicoba, usulan).
- Requirement ambigu atau bertabrakan: langsung tanyakan; tidak dihitung sebagai percobaan.
- Requirement salah atau usang: keluar lewat `project-scoping revisi`, atas keputusan pengguna.

## Syarat selesai

Berurutan, semuanya wajib:

1. Test requirement fitur itu lulus. Test case level Acceptance (UAT) dan test alur WF dijalankan di Fase 4.
   Proyek belum punya alat test: usulkan pemasangannya dan tunggu persetujuan; tanpa itu fitur belum selesai.
2. "Cek sebelum selesai" di file stack `coder-monolith` lolos.
3. RTM diisi (`project-sqa report`).
4. Pengguna menerima hasilnya: tunjukkan yang dibangun, hasil test dan preview, serta yang belum, lalu tunggu.
   Ditolak: kembali ke langkah 3 (tidak dihitung dalam batas 3 kali); bila yang berubah requirement-nya, `revisi`.

Setelah diterima, ubah Status paket di `docs/paket-kerja.md` menjadi `Selesai`; bila berkas itu belum ada,
catat fiturnya di `docs/status.md`.
