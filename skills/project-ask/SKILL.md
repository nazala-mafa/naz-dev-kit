---
name: project-ask
description: Mengumpulkan keputusan fondasi proyek aplikasi sebelum scoping, yaitu jenis aplikasi, surface, tenancy, stack, autentikasi, data, integrasi, hosting, dan pengujian, lalu mengunci hasilnya di docs/fondasi.md. Gunakan saat proyek baru dimulai (Fase 0), sebelum brief atau PRD, saat keputusan fondasi berubah, atau saat diminta "tanya dulu proyeknya seperti apa".
---

> Skill oleh Naz · naz-dev-kit v0.13.0

# Ask: keputusan fondasi

Tahap sebelum Plan. Jawaban di sini menentukan tahap berikutnya (scoping, desain, backend, test, rilis), jadi
hal yang bersifat fondasi diputuskan dan dicatat di sini, bukan ditemukan di tengah jalan. Hasilnya `docs/fondasi.md`;
skill lain membaca berkas itu, bukan riwayat chat.

Daftar pertanyaan ada di **references/pertanyaan.json** (sumber tunggal). Format berkas keluaran ada di
**references/format-fondasi.md**.

## Aturan keras

- Pertanyaan **inti** (`inti: true`) tidak dijawab sendiri dan tidak diisi default. Tanyakan sampai ada jawaban atau diputuskan `ditunda`.
- Pertanyaan non-inti: tampilkan default-nya dan tanya hanya "ada yang menyimpang?". Diam berarti `default`, dan itu dicatat sebagai default, bukan sebagai jawaban.
- Maksimal 5 pertanyaan per putaran, inti lebih dulu. Jangan menanyakan yang sudah terjawab di `docs/ask/jawaban.json`.
- Pertanyaan bersyarat (`kondisi`) hanya ditanya bila syaratnya terpenuhi.
- Jawaban yang belum jelas jadi `ditunda` dan OQ dengan usulan, bukan ditebak lalu ditulis sebagai fakta.
- Angka dan target pada default hanyalah usulan sampai Naz menyetujui.
- Jangan memutuskan atas nama Naz. Kalau sebuah jawaban berisiko atau berlebihan untuk kebutuhannya (mis. multi-tenant untuk aplikasi kecil, mode offline), sebut risikonya dan beri satu rekomendasi, lalu ikuti keputusan Naz.
- Jangan commit, push, atau mengubah berkas di luar `docs/ask/` dan `docs/fondasi.md`.

## Mode

Tanpa argumen: baca `docs/ask/jawaban.json` dan `docs/fondasi.md`, lalu tawarkan mode berikutnya.

| Mode | Tujuan | Keluaran |
|---|---|---|
| `tanya` | Tanyakan per putaran sampai semua pertanyaan inti terjawab | `docs/ask/jawaban.json` |
| `kunci` | Susun dan minta persetujuan fondasi, lalu kunci (Gerbang 0) | `docs/fondasi.md` |
| `revisi` | Ubah keputusan yang sudah terkunci | Perubahan terlacak, daftar dampak |

### tanya
1. Baca `pertanyaan.json` dan `docs/ask/jawaban.json` (bila ada). Hitung yang belum terjawab.
2. Putaran 1: pertanyaan inti dari bagian identitas dan jenis. Lanjutkan per bagian sampai semua inti terjawab.
3. Sesudahnya tampilkan tabel default untuk semua pertanyaan non-inti yang berlaku. Tanyakan satu kali: mana yang menyimpang?
4. Tulis tiap jawaban ke `jawaban.json` saat diterima (status `dijawab`, `default`, atau `ditunda`).
5. Pertanyaan bertipe `matriks` (FND-14: basis data, cache, antrean, sesi, penyimpanan berkas, email untuk dev, test, produksi) ditanyakan per baris. Hasilnya menjadi tabel Lingkungan di `fondasi.md`, yaitu checklist lingkungan default proyek.

Jawaban juga bisa diisi lewat form di situs lokal (halaman Proyek, `python3 scripts/build-docs.py --serve`). Form menulis berkas yang sama, jadi baca ulang `jawaban.json` di awal setiap sesi dan jangan menanyakan yang sudah terisi di sana.

### kunci
1. Syarat: semua pertanyaan inti berstatus `dijawab` atau `ditunda` (tidak ada yang kosong), dan pertanyaan bersyarat yang berlaku sudah ditangani.
2. Tulis `docs/fondasi.md` dengan format-fondasi.md, lengkap dengan bagian "Dampak ke tahap berikutnya".
3. Tampilkan, lalu minta persetujuan. Setelah disetujui: isi `terkunci` di `jawaban.json`, perbarui `docs/status.md` (Fase 0 selesai, keputusan penting, OQ terbuka).

### revisi
Ikuti bagian "Revisi setelah terkunci" di format-fondasi.md. Jangan mengubah `jawaban.json` yang terkunci tanpa persetujuan Naz.

## Serah terima

- **`project-scoping`**: `brief` membaca `docs/fondasi.md` dan tidak menanyakan ulang yang sudah terjawab. Surface (FND-08) menjadi tabel FSD 2.1, tenancy dan peran (FND-09 sampai FND-12) menjadi FSD 2.2. Jawaban `ditunda` menjadi OQ.
- **`ui-ux`**: stack, gaya, mode gelap, dan perangkat utama (FND-13, FND-15, FND-30 sampai FND-32) menentukan file stack dan profil gaya.
- **`laravel-backend`**: stack, basis data, tenancy, aturan hapus, dan jejak audit (FND-13, FND-14, FND-09, FND-10, FND-26, FND-22).
- **`project-sqa`**: tingkat uji, RTM, penandatangan UAT, dan isolasi tenant per surface (FND-40 sampai FND-42, FND-09, FND-08).
- **`project-execution`**: hosting, perawatan, backup, dan pelatihan (FND-34 sampai FND-39) menjadi bahan checklist rilis.
