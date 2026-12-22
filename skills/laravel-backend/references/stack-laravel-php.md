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
