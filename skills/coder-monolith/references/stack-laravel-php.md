# Stack: Laravel (PHP)

Dibaca bersama konvensi.md.

## Penerapan
- Otorisasi di controller: `Gate::authorize('products.view')`.
- Query dan CRUD di Repository; data per outlet lewat `OutletScopedRepository`.
- Proses multi-langkah di Actions. Proyek baru tidak memakai kelas `Services`.
- Validasi di Form Request per domain: `Requests/Product/StoreProductRequest`.
- Allowlist: `$fillable` atau atribut `Fillable`, bukan `guarded`.
- Pesan lewat `__()`, terjemahan di `lang/id.json`.

## Cek sebelum selesai
1. `php artisan migrate` tanpa error
2. `php artisan test` (Pest)
3. `vendor/bin/pint --test`
4. `vendor/bin/phpstan analyse` (Larastan)

Lewati alat yang tidak terpasang di proyek, dan sebutkan saat melapor.

## Tenancy
Hanya bila multi-tenant; dibaca bersama tenancy.md. **Belum diuji di proyek nyata.** Diperiksa terhadap dokumentasi dan sumber Laravel 13 pada 2026-12-30; cek versi terpasang. Bila proyek memakai paket tenancy, ikuti dokumentasi paket itu.

- Middleware menetapkan tenant aktif dari keanggotaan pengguna, menolak yang bukan anggota, lalu menyimpannya dengan `Context::addHidden('tenant_id', $id)`. Nilai Context ikut ke job antrean.
- Daftarkan middleware itu sebelum route model binding (`$middleware->prependToPriorityList(before: SubstituteBindings::class, prepend: SetActiveTenant::class)`), agar binding sudah ber-scope. Middleware autentikasi tetap berjalan lebih dulu.
- Satu global scope tenant (`#[ScopedBy]` atau trait) untuk semua model milik tenant; tanpa tenant aktif menghasilkan kosong (`whereRaw('1 = 0')`), bukan tanpa filter. Trait yang sama mengisi `tenant_id` saat `creating`; `tenant_id` tidak masuk `$fillable`. Model `User` untuk login tidak diberi scope ini.
- Tidak terkena global scope, jadi disaring sendiri:
  - `DB::table()` dan SQL mentah.
  - Aturan `unique` dan `exists`: `Rule::unique('projects')->where('tenant_id', $tenantId)`, begitu juga `Rule::exists`.
  - Model yang dipulihkan di job antrean (Laravel memuatnya tanpa scope): kirim `tenant_id` dan periksa kecocokannya di job.
- `withoutGlobalScope` hanya di kode platform yang disebut jelas; cari pemakaiannya saat review.
- Perintah terjadwal: ulangi per tenant dan tetapkan Context tiap putaran.
- Kunci cache dan path berkas memuat ID tenant; unduhan lewat route yang memeriksa hak.
