# Issue
Keluaran utama: **teks issue**. Membuatnya di GitHub (`gh issue create`) hanya bila diminta.

## Aturan

- Judul menyebut masalah atau hasil yang diinginkan, bukan solusinya. Bukan "ubah controller X" tetapi "stok bisa minus saat pengeluaran bersamaan".
- Satu issue satu masalah. Dua masalah yang tidak berkaitan menjadi dua issue.
- Bug: langkah reproduksi, hasil diharapkan vs aktual, lingkungan, dan bukti (pesan error, nama test yang gagal). Tanpa reproduksi, tulis jelas "belum bisa direproduksi" dan apa yang sudah dicoba.
- Fitur atau tugas: kebutuhan dan alasannya, lalu kriteria selesai yang bisa diperiksa. Sebut ID requirement (REQ) bila ada; kalau belum ada di FSD, itu `project-scoping revisi`, bukan diam-diam menambah.
- OQ di RTM yang dijadikan issue: salin ID OQ, ringkas gap-nya, dan tautkan kedua arah.
- Label mengikuti tipe commit (`feat`, `fix`, `docs`, ...), ditambah prioritas Critical, High, Medium, Low sesuai definisi RTM.
- Jangan menulis rahasia atau data pelanggan di issue.
- Issue untuk pekerjaan yang berasal dari FSD dibuat lewat mode `paket` (berkas issue-dari-fsd.md): satu paket per menu, requirement dirujuk dengan ID, dan pemetaan dicatat di `docs/paket-kerja.md`.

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

Terkait: <REQ-..., PRD bagian ...>
Label: feat, <prioritas>
```
