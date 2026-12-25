# Stack UI: Inertia React TypeScript

Stack: **Inertia v3 + React 19 + TypeScript + Tailwind CSS v4**. Berlaku untuk backend apa pun yang melayani Inertia; bahasa backend tidak mengubah aturan UI. Standar komponen dan pola halaman: ui-design-system-selaras.md.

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
- Template atau UI dari sisi server (mis. Blade, Livewire, Alpine)
- Library UI pihak ketiga yang menggantikan komponen standar (tabel, dropdown, modal)

## Format output yang diinginkan
- Komponen React `.tsx` satu-file di `resources/js/components/` + kelas Tailwind, dan contohnya di `pages/DesignSystem.tsx`
- Halaman Inertia `.tsx` yang memakai `PageHeader`, `DataTable`, `FormLayout` sesuai pola
