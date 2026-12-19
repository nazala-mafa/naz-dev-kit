---
name: laravel-backend
description: Membangun backend Laravel dengan konvensi kode dan struktur Naz, yaitu migrasi, model, controller, route, validasi, dan pola CRUD. Gunakan saat membuat atau mengubah fitur backend, database, API, atau logika bisnis di proyek Laravel.
---

> Skill oleh Naz · naz-dev-kit v0.13.0

# Backend Laravel ala Naz

Baca **references/konvensi.md** sebelum menulis kode.

## Alur per fitur

1. **Rancang data dulu.** Tulis tabel, kolom, dan relasi, lalu minta konfirmasi kalau ada relasi yang ambigu.
2. **Migrasi → Model → Form Request → Controller → Route → View/Resource.**
3. **Validasi** selalu di Form Request, bukan di controller.
4. **Uji** minimal: buat data, tampilkan, ubah, hapus. Pakai feature test kalau proyek sudah punya test.
5. Jalankan `php artisan migrate` dan cek tidak ada error sebelum menyatakan selesai.

## Aturan

- Ikuti struktur yang sudah ada di proyek. Konvensi di sini hanya berlaku kalau proyek belum punya pola sendiri.
- Jangan ubah migrasi yang sudah dijalankan di produksi, buat migrasi baru.
- Logika bisnis yang dipakai di lebih dari satu tempat dipindah ke Service class.
