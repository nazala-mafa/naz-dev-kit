# Konvensi yang ikut diuji

Daftar ini dari proyek SPMS (Laravel 12 + AdminLTE). Di proyek lain, ganti dengan konvensi proyek itu
(baca CLAUDE.md-nya). Saat menulis test untuk sebuah layar, pilih butir yang relevan dan tambahkan sebagai
assertion. Konvensi yang dilanggar adalah temuan: catat sebagai gap, jangan diluluskan.

## Angka dan format

- Angka memakai helper `format_angka($n, $dec)` (titik ribuan, koma desimal), dengan **2 angka di belakang koma** untuk nilai desimal. Cek e2e yang ada memakai konvensi ini, bukan format lain.
- Uang `format_uang`, satuan `format_satuan`, tanggal `format_tanggal`. Tidak ada `number_format` atau `->format()` inline di view.

## Datatable (tiap halaman daftar)

- Kolom rata kiri, kolom angka rata kanan.
- Ada filter rentang tanggal bila data bertanggal: `date_start` dan `date_end`, inklusif. Label "Range Tanggal".
- Export membawa filter aktif (search, rentang tanggal, dll.).
- Footer `<x-table-footer>`: pilihan `perPage` (10/25/50/100) di kiri, pagination di kanan. Ganti `perPage` memuat ulang di halaman 1.
- Kolom nomor urut mengikuti halaman dan `perPage`.

## Form filter

- Kartu filter terpisah dari kartu tabel, tanpa judul "Filter".
- Tiap input punya label yang terlihat.
- Tombol filter tidak melebar; di layar mobile input memenuhi lebar.

## UI

- Tombol baru tanpa icon, teks saja. Pengecualian: aksi hapus baris di repeater memakai icon tempat sampah.

## Akses dan data

- Tiap rute menu memeriksa permission. Uji URL langsung tanpa permission → ditolak (403 atau redirect), untuk daftar dan untuk aksi tulis.
- Nama permission berformat `<modul>.<grup>.<aksi>-<subjek>`; permission baru ada di PermissionSeeder.
- Isolasi tenant: pengguna peternakan A tidak melihat atau mengubah data peternakan B (daftar, detail, ubah, hapus, export).
- Superadmin lewat `Gate::before`; area `/admin` hanya untuk `is_superadmin`.

## Pesan dan galat

- Flash sukses/gagal berbahasa Indonesia dan diakhiri titik.
- Galat validasi tampil ke pengguna lewat `<x-form-alert>`; pesan exception mentah tidak boleh bocor ke layar.
- Aksi yang membuat stok minus ditolak dengan pesan yang jelas.
- Data yang masih dipakai tidak bisa dihapus (kemasan, supplier, formulasi, silo) dan pesannya menjelaskan alasannya.

## API mobile

- Perubahan endpoint mobile disertai pembaruan `documentation/mobile/openapi-mobile.json`. Cek kontrak respons di test API.

## Sinkron struktur data

- Perubahan tabel atau kolom pada data yang punya import/export harus tercermin di workbook, seeder, importer, dan exporter. Test round-trip import → export → import → export harus sama.
