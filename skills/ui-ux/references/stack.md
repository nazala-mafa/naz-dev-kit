# Stack & Kapasitas Naz

Stack utama: **Laravel for Rust (`laravel-rust` 0.2) + Inertia v3 + React 19 + TypeScript + Tailwind CSS v4**. Standar komponen dan pola halaman: design-system-selaras.md. Kalau proyek memakai stack lain, tanyakan dulu; jangan memaksakan standar ini.

## Dikuasai (boleh dipakai bebas)
- Inertia React: halaman di `resources/js/pages/`, komponen di `resources/js/components/`, layout `AuthLayout`/`GuestLayout`
- Tailwind v4 (token di `resources/css/app.css`; dark mode lewat kelas `dark` di `<html>`)
- Vite Plus (`npm run build`), sonner untuk toast
- Pengecekan: `npm run types:check`, `npm run check`

- Preferensi tampilan disimpan per pengguna (kolom JSON `appearance` di tabel pengguna, atau tabel preferensi), dengan bawaan tingkat aplikasi bila pengguna belum mengatur.

## Bisa, tapi butuh waktu lebih
- SSR (`npm run build:ssr`)
- Animasi kustom di luar transisi 120ms bawaan
- Grafik/visualisasi data (belum ada komponen standar)

## Hindari (di luar kapasitas saat ini)
- Animasi 3D / WebGL
- Blade, Livewire, Alpine (bukan stack ini)
- Library UI pihak ketiga yang menggantikan komponen standar (tabel, dropdown, modal)

## Format output yang diinginkan
- Komponen React `.tsx` satu-file di `resources/js/components/` + kelas Tailwind, dan contohnya di `pages/DesignSystem.tsx`
- Halaman Inertia `.tsx` yang memakai `PageHeader`, `DataTable`, `FormLayout` sesuai pola
