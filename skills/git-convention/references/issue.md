# Issue
Keluaran utama: **teks issue**. Membuatnya di GitHub (`gh issue create`) hanya bila diminta.

## Aturan

- Judul: pernyataan singkat (maksimal 72 karakter, tanpa titik, bukan pertanyaan) tentang apa yang salah atau apa yang ingin dicapai, bukan cara memperbaikinya. Bukan "ubah controller X" tetapi "stok bisa minus saat pengeluaran bersamaan". Tanpa awalan kosong seperti "penyelesaian masalah". Tugas teknis yang tindakannya sudah diputuskan boleh menyebut tindakannya. Prefix `tipe(modul):` hanya untuk issue paket.
- Satu issue satu masalah. Dua masalah yang tidak berkaitan menjadi dua issue.
- Bug: langkah reproduksi, hasil diharapkan vs aktual, lingkungan, dan bukti (pesan error, nama test yang gagal). Tanpa reproduksi, tulis jelas "belum bisa direproduksi" dan apa yang sudah dicoba.
- Fitur atau tugas: kebutuhan dan alasannya, lalu kriteria selesai yang bisa diperiksa. Aturan ID requirement ada di bawah.
- ID requirement menurut label, untuk proyek yang punya FSD:
  - `feat`: **wajib**. Belum ada ID berarti `project-scoping revisi` dulu, baru issue dibuat. Ide yang belum diputuskan tidak perlu jadi issue.
  - `fix`: sebut ID yang dilanggar. Tidak ada yang cocok berarti celah di FSD: catat sebagai OQ dan sebut ID OQ-nya.
  - `chore`, `refactor`, `ci`: tidak perlu, karena tidak mengubah perilaku.
- OQ di RTM yang dijadikan issue: salin ID OQ, ringkas gap-nya, dan tautkan kedua arah.
- Label mengikuti tipe commit (`feat`, `fix`, `docs`, ...), ditambah prioritas Critical, High, Medium, Low sesuai definisi RTM.
- Jangan menulis rahasia atau data pelanggan di issue.
- Issue untuk pekerjaan yang berasal dari FSD dibuat lewat mode `paket` (berkas issue-dari-fsd.md): satu paket per menu atau kelompok fitur, requirement dirujuk dengan ID, pemetaan dicatat di `docs/paket-kerja.md`, dan susunan induk dan sub-issue mengikuti FND-50 (termasuk bug sebagai sub-issue).

---

## Bug

```
Judul: <masalah yang terjadi, bukan solusi>

## Konteks
<di mana dan kapan muncul; lingkungan>

## Langkah reproduksi
1. ...
2. ...

## Diharapkan vs aktual
Diharapkan: ...
Aktual: ...

## Bukti
<pesan error, nama test yang gagal, tangkapan layar>

## Selesai bila
- [ ] <kriteria yang bisa diperiksa>

Terkait: <REQ-..., OQ-..., WF-...>
Label: fix, <prioritas>
```

## Fitur atau tugas

```
Judul: <hasil yang diinginkan>

## Kebutuhan
<apa dan mengapa, bahasa pengguna>

## Selesai bila
- [ ] <kriteria yang bisa diperiksa>

## Di luar cakupan
<yang sengaja tidak termasuk>

Terkait: <REQ-... (wajib untuk feat), PRD bagian ...>
Label: feat, <prioritas>
```
