---
name: laravel-backend
description: Membangun backend Laravel dengan konvensi kode dan struktur yang konsisten, yaitu migrasi, model, controller, route, validasi, dan pola CRUD. Gunakan saat membuat atau mengubah fitur backend, database, API, atau logika bisnis di proyek Laravel.
---

> Skill oleh Naz · naz-dev-kit v0.18.0

# Backend Laravel

Sebelum menulis kode, baca **references/konvensi.md** lalu file stack proyeknya: **references/stack-laravel-php.md** atau **references/stack-laravel-rust.md**.

**Proyek yang sudah punya kode:** jalankan **references/cek-gap.md** dulu. Kode mengikuti `docs/konvensi-proyek.md` hasil keputusan itu; konvensi plugin hanya untuk butir yang tidak tercatat dan tidak bertentangan.

## Alur per fitur

1. **Rancang data dulu.** Tulis tabel, kolom, dan relasi, lalu minta konfirmasi kalau ada relasi yang ambigu.
2. **Migrasi → Model → Validasi → Handler/Controller → Route → Halaman.**
3. **Uji** minimal: buat data, tampilkan, ubah, hapus atau batalkan. Pakai feature test kalau proyek sudah punya test.
4. **Jalankan "Cek sebelum selesai"** di file stack sebelum menyatakan selesai.

Pola proyek yang berbeda dari konvensi ini dikonfirmasi dulu, tidak dipilih sendiri.
