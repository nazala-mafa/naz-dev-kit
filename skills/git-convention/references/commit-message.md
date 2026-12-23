# Pesan commit lengkap

Judul mengikuti berkas commit-title.md. Berkas ini menambah **isi** dan **catatan kaki**, dan memutuskan
bagaimana perubahan dibagi menjadi commit.

## Langkah

1. Baca `git status` dan `git diff`. Pesan menggambarkan diff, bukan niat.
2. Bagi menjadi commit: **satu perubahan logis, satu commit**. Bug dan test-nya boleh satu commit bila saling bergantung. Campuran yang tidak berkaitan dipecah per berkas atau per bagian. Berkas yang kebetulan ikut (log, build, rahasia) dikeluarkan.
3. Tulis judul (berkas commit-title.md), lalu isi bila diperlukan.
4. Tunjukkan pesan sebelum menjalankan commit kalau pengguna belum menyetujui isinya.

## Isi

- **Wajib** bila: perilaku berubah, ada keputusan yang tidak terlihat dari diff, ada perubahan merusak, atau commit memperbaiki OQ atau requirement.
- **Boleh dilewati** untuk perubahan jelas dari judulnya (typo, penghapusan kode mati).
- Isinya **mengapa** dan **dampak**, dalam satu sampai tiga paragraf pendek. Bukan daftar berkas, bukan pengulangan judul.

## Catatan kaki

- `BREAKING:` apa yang rusak dan cara menyesuaikan, hanya bila ada.
- ID terkait: `Refs: REQ-BR-012, OQ-27`; issue: `Closes #14`.
- Terakhir, baris atribusi (`Co-Authored-By`) yang ditentukan harness, bila ada.

---

```
tipe(scope): deskripsi singkat bentuk perintah

Alasan perubahan: masalah atau kebutuhan yang dijawab.
Dampak yang perlu diketahui: data, perilaku, migrasi.

BREAKING: <hanya bila ada: apa yang rusak dan cara menyesuaikan>
Refs: REQ-BR-012, OQ-27
Closes #14

Co-Authored-By: <baris atribusi dari harness, bila ada>
```

Contoh lengkap:

```
fix(OQ-27): validasi isian dan berkas logo di Setting General

Isian nama dan logo sebelumnya diterima kosong dan menyimpan berkas apa
pun. Sekarang nama wajib diisi dan logo dibatasi gambar maksimal 2 MB,
sesuai REQ-VAL-014.

Data lama yang tanpa nama tidak diubah; akan gagal validasi saat disimpan
ulang.

Refs: REQ-VAL-014, OQ-27
```

Contoh tanpa isi (cukup judul):

```
chore: hapus kode yang tidak terpakai
```

Dipecah atau tidak:
- Satu commit: perbaikan bug + test yang membuktikannya.
- Dipisah: fitur baru + perapian format di berkas lain.
