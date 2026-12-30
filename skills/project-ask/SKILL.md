---
name: project-ask
description: Mengumpulkan keputusan fondasi proyek aplikasi dalam dua ranah, yaitu non-bisnis (stack, lingkungan, login, hosting, pengujian; ditanyakan di awal) dan bisnis (jenis aplikasi, surface, tenancy, semua soal data, integrasi; ditanyakan saat brief), lalu mengunci hasilnya di docs/fondasi.md. Gunakan saat proyek baru dimulai (Fase 0), saat brief perlu pertanyaan bisnis, saat keputusan fondasi berubah, atau saat diminta "tanya dulu proyeknya seperti apa".
---

> Skill oleh Naz · naz-dev-kit v0.28.0

# Ask: keputusan fondasi

Tahap sebelum Plan. Jawaban di sini menentukan tahap berikutnya (scoping, desain, backend, test, rilis), jadi
hal yang bersifat fondasi diputuskan dan dicatat di sini, bukan ditemukan di tengah jalan. Hasilnya `docs/fondasi.md`;
skill lain membaca berkas itu, bukan riwayat chat.

## Dua ranah

Tiap pertanyaan di `pertanyaan.json` punya `ranah`:

- **non-bisnis**: teknis dan proses (nama proyek, untuk siapa, penyetuju, titik awal, stack, lingkungan, login, hosting, backup, uji, cara kerja, tampilan). Ditanyakan **di awal (Fase 0)**. Hanya ini yang dibutuhkan Gerbang 0.
- **bisnis**: aturan dan kebutuhan domain (masalah bisnis, jenis aplikasi, skala, surface, tenancy, peran, integrasi, penandatangan UAT, batas dan risiko) dan **semua yang berkaitan dengan data**: data sensitif, jejak audit, migrasi, impor-ekspor, data yang tidak boleh hilang, aturan hapus/soft delete, unggah berkas. Jangan ditanyakan di awal; ditanyakan setelah Gerbang 0, di awal `project-scoping brief`, karena jawabannya butuh percakapan domain dengan pemilik.

Pertanyaan baru: kalau menyangkut data atau aturan domain, `ranah` = `bisnis`, apa pun bagiannya.

Daftar pertanyaan ada di **references/pertanyaan.json** (sumber tunggal). Format berkas keluaran ada di
**references/format-fondasi.md**.
`docs/fondasi.md` ditulis mengikuti pedoman-penulisan.md milik skill project-scoping (dokumen internal, tanpa sapaan).

## Aturan keras

- Pertanyaan **inti** (`inti: true`) tidak dijawab sendiri dan tidak diisi default. Tanyakan sampai ada jawaban atau diputuskan `ditunda`.
- Pertanyaan non-inti: tampilkan default-nya dan tanya hanya "ada yang menyimpang?". Diam berarti `default`, dan itu dicatat sebagai default, bukan sebagai jawaban.
- Di awal hanya tanyakan ranah `non-bisnis`. Ranah `bisnis` baru dibuka lewat mode `bisnis`.
- Maksimal 5 pertanyaan per putaran, inti lebih dulu. Jangan menanyakan yang sudah terjawab di `docs/ask/jawaban.json`.
- Pertanyaan bersyarat (`kondisi`) hanya ditanya bila syaratnya terpenuhi.
- Jawaban yang belum jelas jadi `ditunda` dan OQ dengan usulan, bukan ditebak lalu ditulis sebagai fakta.
- Angka dan target pada default hanyalah usulan sampai pengguna menyetujui.
- Jangan memutuskan atas nama pengguna. Kalau sebuah jawaban berisiko atau berlebihan untuk kebutuhannya (mis. multi-tenant untuk aplikasi kecil, mode offline), sebut risikonya dan beri satu rekomendasi, lalu ikuti keputusan pengguna.
- Jangan commit, push, atau mengubah berkas di luar `docs/ask/` dan `docs/fondasi.md`.

## Mode

Tanpa argumen: baca `docs/ask/jawaban.json` dan `docs/fondasi.md`, lalu tawarkan mode berikutnya.

| Mode | Tujuan | Keluaran |
|---|---|---|
| `tanya` | Tanyakan pertanyaan **non-bisnis** per putaran sampai semua inti terjawab | `docs/ask/jawaban.json` |
| `kunci` | Susun dan minta persetujuan fondasi non-bisnis, lalu kunci (Gerbang 0) | `docs/fondasi.md` |
| `bisnis` | Tanyakan pertanyaan **bisnis** (termasuk semua soal data), dipanggil di awal `project-scoping brief` | `docs/ask/jawaban.json`, bagian Keputusan bisnis di `docs/fondasi.md` |
| `revisi` | Ubah keputusan yang sudah terkunci | Perubahan terlacak, daftar dampak |

### tanya
1. Baca `pertanyaan.json` dan `docs/ask/jawaban.json` (bila ada). Hitung yang belum terjawab, hanya ranah `non-bisnis`.
2. Putaran 1: pertanyaan inti dari bagian identitas. Lanjutkan per bagian sampai semua inti non-bisnis terjawab.
3. Sesudahnya tampilkan tabel default untuk semua pertanyaan non-inti non-bisnis yang berlaku. Tanyakan satu kali: mana yang menyimpang?
4. Tulis tiap jawaban ke `jawaban.json` saat diterima (status `dijawab`, `default`, atau `ditunda`).
5. Pertanyaan bertipe `matriks` (FND-14: basis data, cache, antrean, sesi, penyimpanan berkas, email untuk dev, test, produksi) ditanyakan per baris. Hasilnya menjadi tabel Lingkungan di `fondasi.md`, yaitu checklist lingkungan default proyek.
6. Pertanyaan berkunci `ikut` (FND-14, FND-30): pakai opsi dan default dari `varian` yang cocok dengan jawaban yang diikuti (FND-13), jadi tanyakan FND-13 lebih dulu. Tidak ada varian yang cocok: tanpa default. FND-13 berubah: tanyakan ulang pertanyaan yang mengikutinya.

Jawaban juga bisa diisi lewat form di situs lokal (halaman Proyek, `python3 scripts/build-docs.py --serve`). Form menulis berkas yang sama, jadi baca ulang `jawaban.json` di awal setiap sesi dan jangan menanyakan yang sudah terisi di sana.

### kunci
1. Syarat: semua pertanyaan inti **non-bisnis** berstatus `dijawab` atau `ditunda` (tidak ada yang kosong), dan pertanyaan bersyarat yang berlaku sudah ditangani. Ranah bisnis tidak menghalangi Gerbang 0.
2. Periksa alat test di repo (dependensi, konfigurasi test, perintah test) per level yang diminta FND-40. Ini fakta dari repo, bukan pertanyaan, jadi tidak masuk `jawaban.json`. Catat di bagian "Alat test": ada (sebutkan alatnya) atau belum ada. Belum ada, termasuk proyek yang belum punya kode, menjadi OQ dengan usulan dari `level-strategy.md` milik skill `project-sqa`. Jangan memasang apa pun. FND-40 "Tidak ada test otomatis": catat itu, tanpa OQ.
3. Tulis `docs/fondasi.md` dengan format-fondasi.md. Bagian "Keputusan bisnis" ditulis "belum ditanyakan, diisi saat brief".
4. Tampilkan, lalu minta persetujuan. Setelah disetujui: isi `terkunci` di `jawaban.json`, perbarui `docs/status.md` (Fase 0 selesai, keputusan penting, OQ terbuka).

### bisnis
1. Syarat: Gerbang 0 sudah lulus. Baca `docs/fondasi.md` dan `jawaban.json`; jangan tanyakan ulang yang sudah terjawab.
2. Tanyakan ranah `bisnis` per putaran (aturan di atas), inti lebih dulu: identitas masalah, jenis, surface dan tenancy, data, integrasi, UAT, batas dan risiko. Pertanyaan data digabung dalam satu putaran supaya aturan hapus, data kritis, audit, dan impor-ekspor diputuskan bersama.
3. Tulis tiap jawaban ke `jawaban.json`. Setelah semua inti bisnis selesai: perbarui bagian "Keputusan bisnis" dan "Dampak" di `fondasi.md`, minta persetujuan, isi `terkunci_bisnis`.
4. Bila jawaban bisnis mengubah keputusan non-bisnis yang sudah terkunci (mis. multi-tenant mengubah basis data), jangan diam-diam: sebut dan jalankan `revisi`.

### revisi
Ikuti bagian "Revisi setelah terkunci" di format-fondasi.md. Jangan mengubah `jawaban.json` yang terkunci tanpa persetujuan pengguna.

## Serah terima

- **`project-scoping`**: `brief` memulai dengan mode `bisnis` dari skill ini, lalu membaca `docs/fondasi.md` dan tidak menanyakan ulang yang sudah terjawab. Surface (FND-08) menjadi tabel FSD 2.1, tenancy dan peran (FND-09 sampai FND-12) menjadi FSD 2.2. Jawaban `ditunda` menjadi OQ.
- **`ui-ux`**: stack, gaya, mode gelap, dan perangkat utama (FND-13, FND-15, FND-30 sampai FND-32) menentukan file stack dan profil gaya.
- **`coder-monolith`**: stack, basis data, dan pendaftaran akun (FND-13, FND-14, FND-48) dari ranah non-bisnis; hak tulis, tenancy, aturan hapus, dan jejak audit (FND-49, FND-09, FND-10, FND-26, FND-22) dari ranah bisnis, tersedia setelah mode `bisnis`.
- **`project-sqa`**: tingkat uji, RTM, penandatangan UAT, dan isolasi tenant per surface (FND-40 sampai FND-42, FND-09, FND-08).
- **`git-convention`**: struktur issue (FND-50) dipakai mode `paket`.
- **`project-execution`**: hosting, perawatan, backup, dan pelatihan (FND-34 sampai FND-39) menjadi bahan checklist rilis.
