# Konvensi Implementasi

Berlaku untuk semua bahasa dan framework. Penerapan dan cek sebelum selesai ada di file stack:

| Stack | File |
|---|---|
| Laravel (PHP) | stack-laravel-php.md |
| Laravel for Rust | stack-laravel-rust.md |
| Next.js + Supabase | stack-nextjs-supabase.md |

Kalau proyek sudah punya pola yang berbeda, jalankan cek-gap.md. Keputusan di `docs/konvensi-proyek.md` proyek mengalahkan berkas ini.

## Penamaan
- Tabel: jamak, snake_case (`service_orders`). Kolom: snake_case.
- Entitas/model: tunggal. Nama kelas, file, dan fungsi mengikuti gaya bahasanya.
- Operasi CRUD memakai nama standar: index, show, create, store, edit, update, destroy.

## Data
- Uang: desimal presisi tetap `decimal(15,2)`, tidak pernah float.
- Data master: soft delete. Transaksi: tidak dihapus, pakai status batal/void.
- Status dan jenis: enum, bukan string bebas.
- Perubahan skema lewat migrasi maju. Migrasi yang sudah jalan di produksi tidak diubah.
- Data milik tenant/outlet selalu diakses lewat satu lapisan yang ber-scope. Aplikasi multi-tenant: tenancy.md.

## Alur request
- Handler/controller tipis: otorisasi, panggil logika, kembalikan respons.
- Validasi di lapisan input tersendiri, bukan di handler.
- Field yang boleh diisi dari input didaftar eksplisit (allowlist).
- Logika multi-langkah atau dipakai di lebih dari satu tempat dipisah dari handler.
- Operasi yang menulis ke beberapa tabel dibungkus transaksi database.

## Pesan
- Pesan ke pengguna (validasi, sukses, gagal) tersedia dalam bahasa Indonesia.
