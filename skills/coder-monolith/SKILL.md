---
name: coder-monolith
description: Mengimplementasikan fitur aplikasi monolit (satu codebase untuk halaman, logika server, dan data) lintas stack, yaitu skema dan migrasi, otorisasi, validasi, logika server, route, penyambungan halaman, dan test. Gunakan saat membuat atau mengubah fitur, database, API, login, atau logika bisnis di proyek Laravel (PHP), Laravel for Rust, atau Next.js + Supabase.
---

> Skill oleh Naz · naz-dev-kit v0.25.0

# Implementasi Aplikasi Monolit

Sebelum menulis kode, tentukan stack dari `docs/fondasi.md` (FND-13) atau dari repo, lalu baca **references/konvensi.md** dan file stack-nya:

| Stack | File |
|---|---|
| Laravel (PHP) | references/stack-laravel-php.md |
| Laravel for Rust | references/stack-laravel-rust.md |
| Next.js + Supabase | references/stack-nextjs-supabase.md |

Stack di luar tabel: pakai konvensi.md, ikuti dokumentasi versi yang terpasang, dan sebelum menulis kode pertama catat di `docs/konvensi-proyek.md` proyek letak validasi, otorisasi, logika, migrasi, serta perintah cek sebelum selesai (konfirmasi dulu).

**Multi-tenant** (FND-09): baca juga **references/tenancy.md** dan bagian "Tenancy" di file stack. Satu pemilik data: lewati.

**Proyek yang sudah punya kode:** jalankan **references/cek-gap.md** dulu. Kode mengikuti `docs/konvensi-proyek.md` hasil keputusan itu; konvensi plugin hanya untuk butir yang tidak tercatat dan tidak bertentangan.

## Alur per fitur

1. **Rancang data dulu.** Tulis tabel, kolom, relasi, dan siapa boleh membaca atau menulisnya, lalu minta konfirmasi kalau ada yang ambigu.
2. **Migrasi (termasuk aturan akses) → Model atau tipe data → Validasi → Logika dan handler → Route → Halaman.** Tampilan halamannya mengikuti skill `ui-ux`.
3. **Uji** minimal: buat data, tampilkan, ubah, hapus atau batalkan, dan satu percobaan oleh pihak yang tidak berhak yang harus ditolak. Pakai test otomatis kalau proyek sudah punya alatnya.
4. **Jalankan "Cek sebelum selesai"** di file stack sebelum menyatakan selesai.

Pola proyek yang berbeda dari konvensi ini dikonfirmasi dulu, tidak dipilih sendiri.
