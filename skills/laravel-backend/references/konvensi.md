# Konvensi Kode Naz (Laravel)

<!-- TODO Naz: sesuaikan dengan kebiasaanmu -->

## Penamaan
- Tabel: jamak, snake_case (`service_orders`)
- Model: tunggal, PascalCase (`ServiceOrder`)
- Controller: `ServiceOrderController` (resource controller)
- Form Request: `StoreServiceOrderRequest`, `UpdateServiceOrderRequest`

## Struktur
```
app/
├── Http/Controllers/
├── Http/Requests/
├── Models/
└── Services/        → logika bisnis bersama
```

## Kebiasaan
- Pakai `$fillable`, bukan `$guarded = []`
- Soft delete untuk data transaksi
- Format uang disimpan sebagai integer (rupiah, tanpa desimal)
- Pesan validasi dalam bahasa Indonesia (`lang/id/validation.php`)
