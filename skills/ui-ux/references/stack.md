# Stack & Kapasitas

Panduan UI plugin ini untuk Inertia + React + TypeScript dan untuk Next.js. Pada Inertia, bahasa backend (PHP, Rust, Golang, atau lainnya) dipilih per proyek (`docs/fondasi.md`, FND-13) dan tidak mengubah panduan UI. Rancang hanya dengan kemampuan yang tercantum di file stack.

| Frontend | File | Standar komponen |
|---|---|---|
| Inertia v3 + React 19 + TypeScript + Tailwind v4 | stack-inertia-react.md | ui-design-system-selaras.md |
| Next.js (App Router) + TypeScript + Tailwind v4 + shadcn/ui | stack-nextjs.md | ui-design-system-selaras.md, sebagian (lihat tabel di stack-nextjs.md) |

## Frontend lain
Bila FND-13 memilih stack tanpa panduan UI atau proyek yang sudah ada memakai frontend lain, ikuti aturan konflik konvensi: konfirmasi dulu. Jika tetap dipakai, susun bersama pengguna berkas `docs/stack-ui.md` di proyek dengan bagian yang sama (Dikuasai, Bisa tapi butuh waktu lebih, Hindari, Format output). Konvensi token di format-desain-sistem.md tetap berlaku.

### Design system untuk frontend lain
Sumbernya `docs/desain-sistem.md` di proyek. Belum ada: susun dari komponen yang sudah dipakai proyek, ditambah aturan ui-design-system-selaras.md yang tidak bergantung framework (aturan emas, pola halaman, pola input) yang diterjemahkan ke komponen stack itu. Konfirmasi dulu, lalu catat keputusannya di `docs/konvensi-proyek.md`.
