# Standar Desain Sistem (profil Selaras)

**Cakupan: proyek Inertia + React + TypeScript + Tailwind, apa pun bahasa backend-nya** (PHP, Rust, Golang, atau lainnya). Next.js memakai sebagian file ini menurut tabel di stack-nextjs.md. Untuk frontend lain (mis. Blade), file ini tidak berlaku; ikuti stack.md (indeks stack, termasuk jalur design system frontend lain) dan selera-visual.md.

Sumber kebenaran: file ini (bersama format-desain-sistem.md). Perbaikan yang lahir di proyek dibawa ke sini lewat `/naz-dev-kit:improve`. Path komponen di bawah adalah path di dalam proyek yang memakai standar ini; bila komponennya belum ada, buat mengikuti aturan di file ini.

Pakai standar ini sebagai bawaan untuk frontend tersebut. Boleh menyimpang hanya atas permintaan pengguna.

## Aturan emas
1. **Katalog tunggal.** Setiap komponen reusable punya contoh hidup di halaman Desain Sistem, di `<Group>` yang sesuai dan terdaftar di array `groups` (daftar isi). Komponen berdata server (MasterCrud, CategoryPicker) diwakili tampilan statis + catatan.
2. **Pakai komponen, jangan rakit ulang.** Dilarang `<table>`, `<select>`, `<input type="password">`, `<h1>` mentah, banner flash ad-hoc.
3. **Satu komponen satu file**: `export default function`, PascalCase, `interface Props`, impor lewat `@/components/...`. Komponen input membungkus `React.ComponentProps<'input'>` dan meneruskan sisanya. Jangan definisikan ulang `Field` per halaman.
4. **Teks UI bahasa Indonesia.** Label memakai Title Case: menu, breadcrumb, judul halaman, bagian, dan dialog, label field, header kolom, tombol, tab, dan opsi pilihan bawaan (mis. "Tambah Barang", "Satuan dan Harga"). Kata tugas (dan, atau, di, ke, dari, untuk, yang, dengan) huruf kecil kecuali di awal. Kalimat (deskripsi, pesan galat, toast, placeholder, state kosong) hanya kapital di awal. Data isian pengguna tidak diubah.

## Fondasi
- **Warna** (nilai ini adalah profil Selaras dari format-desain-sistem.md; penamaan variabel mengikuti konvensi itu.). Token Tailwind, tanpa hex liar: primer `teal-700` (#0F766E), primer tua/hover `teal-800`, tint hover/menu aktif `teal-50`, aksen `amber-500` (satu sorotan saja; teks di atasnya #14201F), teks `gray-900`, teks redam `gray-500`, garis `--color-line` (#eceff1), latar `gray-50`, bahaya `red-600`.
- **Permukaan**: kartu/menu/input pakai `bg-surface`, bukan `bg-white`. Bingkai pakai `border-line` (default border sudah diatur di `@layer base`).
- **Tipografi**: Instrument Sans. Judul halaman `text-2xl semibold`, judul bagian `text-lg semibold`, isi `text-sm`, label/keterangan `text-xs` abu.
- **Ikon**: satu set garis lewat `Icon`; warna mengikuti teks.
- **Mode gelap**: kelas `dark` di `<html>`; palet gray/teal dibalik lewat variabel di `.dark`. Karena itu pakai kelas gray/teal polos, jangan `dark:` per elemen. Komponen baru wajib dicek di kedua mode.
- **Angka uang**: lewat `formatDecimal` (`lib/number.ts`); dua desimal hanya bila pecahan bukan nol (`1.500` bukan `1.500,00`; `1.500,50` tetap). Simpan/validasi `decimal(15,2)`. Jangan `toLocaleString()` polos.
- **Lebar konten** lewat prop `width` pada `AuthLayout`: `sm` 576, `md` 768 (detail), `lg` 1024, `xl` 1280 (form tambah/ubah), `2xl` 1536 (default, tabel). Halaman tidak boleh menambah `mx-auto max-w-*` sendiri; rata kiri.
- **Hover**: satu standar teal-50 + teks teal-800 lewat utilitas `hover-tint` (tombol/link/menu), `control` (tombol/pemilih berbingkai), `hover-row` (baris tabel, latar saja). Dilarang `hover:bg-gray-*` manual.
- **Fokus input**: cincin teal tipis (sudah di CSS dasar), bukan outline browser.
- **Kursor**: `@layer base` memuat `cursor: pointer` untuk semua elemen yang bisa diklik.

## Pola halaman
- **Judul**: selalu `PageHeader` (`title`, `description` satu baris wajib, `actions` opsional di kanan).
- **Daftar/tabel**: selalu `DataTable` (lebar penuh, pencarian, kolom bisa diurut, pemilih kolom, ekspor CSV/Excel via `exportName`, kolom aksi `fixed: true`). Paginasi dari server (`paginator`), bukan buatan sendiri.
- **Form tambah/ubah**: dua panel ala WordPress. `FormLayout` (`main` + `aside` lengket), `FormPanel`, `FormActions` selalu pertama di aside, di dalam `AuthLayout width="xl"`.
- **Baris berulang (repeater)**: tombol tambah baris di pojok kanan atas header kartunya (`FormPanel` prop `actions`, ukuran kecil, `control`), bukan di bawah baris terakhir. Tombol hapus ada di tiap baris.
- **Detail**: `AuthLayout width="md"`.
- **Hapus/aksi berbahaya**: `ConfirmDialog`, tombol merah.
- **Personalisasi tampilan** (Pengaturan > Tampilan): font, palet, ukuran, kepadatan, mode, dengan pratinjau langsung. Komponen `AppearanceSettings`; contohnya wajib ada di halaman Desain Sistem (grup Fondasi). Detail: format-desain-sistem.md.
- **Setiap mutasi** (simpan, ubah, hapus, login, logout) berakhir dengan toast: handler mengirim flash `status` (sukses) atau `error` (gagal), `Toaster` yang menampilkan. Layout baru wajib memasang `<Toaster />`.

## Pola input
- Sandi: `PasswordInput` (+ `PasswordStrength` bila membuat sandi). Angka: `NumberInput` (`decimals={0}` untuk stok/jumlah; uang string di frontend, Decimal di backend). Telepon: `PhoneInput` (`Field type="tel"`, simpan lewat `formatPhone`). Tanggal: `DateRangePicker`. Gambar: `ImageInput`.
- Pilihan: `Dropdown` atau `SearchableSelect`, tidak pernah `<select>` bawaan. Setiap pilihan di form transaksi memakai `QuickSelect` (tambah cepat lewat `QuickAddModal`), kecuali yang merujuk transaksi lain (mis. Invoice). Pilihan yang merujuk data master (mis. kategori, satuan) memakai `SearchableSelect` yang bisa dicari, di form apa pun termasuk form master. Tambah cepat ada di dalam daftarnya (baris "Tambah …" di bawah opsi, bukan tombol terpisah); setelah disimpan, data baru langsung terpilih dan isian form tidak hilang. Tiap opsi bisa dihapus dari daftar lewat `ConfirmDialog`; server menolak data yang masih dipakai. Ini juga bentuk `QuickSelect`. Saringan daftar memakai pilihan yang sama tanpa tambah dan hapus.
- Tombol utama: `btn-primary` (satu per layar). Sekunder/pendamping: `control`.

## Katalog grup di halaman Desain Sistem
| Grup | Isi |
|---|---|
| Fondasi | Merek, Warna, Tipografi, Ikon, Lebar konten, Mode gelap, Interaksi hover |
| Aksi dan umpan balik | Tombol dan aksi, Toast, Modal dan konfirmasi |
| Navigasi dan menu | Tab, Dropdown dan pilihan, Menu akun |
| Form dan input | Form, Pilihan dengan pencarian, Tanggal, Baris berulang |
| Data dan daftar | Lencana dan avatar, Tabel data, Katalog produk |

## Saat merancang layar baru
1. Cek dulu daftar komponen di `resources/js/components/` dan halaman Desain Sistem; susun layar dari yang ada.
2. Kalau butuh elemen baru: buat komponen satu-file, tambahkan contohnya di Desain Sistem (grup + daftar isi) pada perubahan yang sama.
3. Jangan menambah warna, ukuran font, atau pola hover baru tanpa memperbarui halaman Desain Sistem dan app.css.
