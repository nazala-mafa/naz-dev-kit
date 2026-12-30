# Stack UI: Next.js (App Router)

Stack: **Next.js App Router + React + TypeScript + Tailwind CSS v4 + shadcn/ui**. Dipakai bila FND-13 memilih Next.js. Data, auth, dan Server Action mengikuti skill `coder-monolith`; standar tampilan diambil dari profil Selaras (ui-design-system-selaras.md) sejauh tabel di bawah.

Versi Next.js dan komponen shadcn sering berubah: cek `package.json` dan `components.json`, lalu baca dokumentasi versi itu. Proyek yang sudah memakai pustaka komponen lain: ikuti aturan konflik konvensi, jangan memasang shadcn di atasnya tanpa keputusan.

## Dikuasai (boleh dipakai bebas)
- Halaman di `app/` (atau `src/app/`), komponen dasar shadcn di `components/ui/`, komponen gabungan proyek di `components/`
- Komponen shadcn: Button, Input, Field, Select, Combobox, Table, Dialog, Alert Dialog, Dropdown Menu, Tabs, Sidebar, Breadcrumb, Badge, Calendar, Popover, Skeleton
- Tambah komponen lewat CLI (`npx shadcn@latest add <nama>`); memasang shadcn atau dependensi baru butuh persetujuan
- Toast: komponen bawaan shadcn sesuai basis proyek (`sonner` pada Radix, `toast` pada Base UI), satu `Toaster` di layout akar
- Mode gelap: `next-themes` dengan kelas `dark` di `<html>`
- Token warna sebagai CSS variable di `app/globals.css`

## Bisa, tapi butuh waktu lebih
- Tabel dengan urut, pilih kolom, dan ekspor: resep Data Table (shadcn Table + `@tanstack/react-table`), bukan komponen siap pakai
- Grafik (komponen Chart shadcn)
- Animasi kustom di luar bawaan komponen

## Hindari (di luar kapasitas saat ini)
- Animasi 3D / WebGL
- Pustaka komponen kedua di samping shadcn
- `'use client'` di halaman atau layout hanya demi satu bagian interaktif

## Format output yang diinginkan
- Komponen `.tsx` + kelas Tailwind, dan contohnya di halaman Desain Sistem (`app/design-system/page.tsx`)
- Halaman Server Component yang memakai `PageHeader`, `DataTable`, `FormLayout` sesuai pola
- Cek: script di `package.json`, lihat "Cek sebelum selesai" di file stack `coder-monolith`

## Bagian Selaras yang berlaku

Path `resources/js/...`, layout `AuthLayout`/`GuestLayout`, komponen `Icon`, dan flash Inertia di ui-design-system-selaras.md **tidak berlaku**. Selebihnya:

| Bagian Selaras | Berlaku | Penyesuaian di Next.js |
|---|---|---|
| Aturan emas 1, 2 (katalog, pakai komponen) | ya | Komponen dasar dari `components/ui/`; elemen HTML mentah hanya di dalamnya |
| Aturan emas 3 (bentuk berkas komponen) | sebagian | `components/ui/` dibiarkan bergaya shadcn (kebab-case, named export). Komponen gabungan mengikuti pola proyek |
| Aturan emas 4 (teks UI, Title Case) | ya | |
| Warna, permukaan | ya, nilainya | Petakan ke token shadcn: primer `--primary`, tint hover/menu aktif `--accent`, teks `--foreground`, teks redam `--muted-foreground`, garis `--border`, latar `--background`, permukaan `--card`/`--popover`, bahaya `--destructive`, fokus `--ring`. Aksen amber memakai token baru (mis. `--highlight`). Pakai kelas token (`bg-primary`), bukan `teal-700` |
| Tipografi | ya | Instrument Sans lewat `next/font` |
| Ikon | ya | Satu set garis: `lucide-react` |
| Mode gelap | ya, hasilnya | Caranya beda: variabel token didefinisikan ulang di `.dark`, bukan membalik palet gray/teal. Tidak perlu `dark:` per elemen |
| Angka uang | tampilannya | Helper di `lib/` (`formatDecimal`). Simpan dan validasi mengikuti `coder-monolith` |
| Lebar konten | ya, nilainya | Prop `width` pada komponen layout proyek |
| Hover, fokus, kursor | ya, hasilnya | Satu standar tint; Tailwind v4 tidak memberi `cursor: pointer` pada tombol, tambahkan di `@layer base` |
| Pola halaman (judul, daftar, form dua panel, repeater, detail, hapus) | ya | `PageHeader`, `DataTable`, `FormLayout`, `FormPanel`, `FormActions` dibuat di proyek; `ConfirmDialog` dari Alert Dialog. Paginasi, urut, dan cari di server lewat `searchParams` |
| Personalisasi tampilan | ya | Preferensi per pengguna di tabel Supabase ber-RLS |
| Toast tiap mutasi | ya | Tidak ada flash: Server Action mengembalikan hasil, komponen client menampilkan toast. Bila sukses harus pindah halaman, kembalikan path tujuan dan panggil `router.push` setelah toast; `redirect()` di action membuat komponen tidak menerima hasil. Contoh kodenya di stack-nextjs-supabase.md milik skill `coder-monolith` |
| Pola input | ya | `PasswordInput`, `NumberInput`, `PhoneInput`, `ImageInput` di atas Input; `SearchableSelect`/`QuickSelect` dari Combobox (+ Dialog); `DateRangePicker` dari Calendar + Popover |
| Katalog grup Desain Sistem, "Saat merancang layar baru" | ya | Path komponen dan token seperti di atas |
