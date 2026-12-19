# Jebakan lingkungan test (SPMS: Pest Browser)

Berlaku untuk proyek SPMS. Cek dokumentasi test proyek (`documentation/testing/e2e-browser.md`) untuk versi terbaru.

## Setup

```bash
composer install
npm ci
npx playwright install chromium
npm run build
```

- Ubuntu 26.04: `PLAYWRIGHT_HOST_PLATFORM_OVERRIDE=ubuntu24.04-x64 npx playwright install chromium`.
- Versi Playwright dikunci di 1.58.2. Versi 1.60 ke atas keluar sendiri saat dijalankan plugin, jangan dinaikkan tanpa menguji.
- Database test SQLite `:memory:` (`phpunit.xml`); data disiapkan per test lewat helper di `tests/Pest.php`.
- Test browser butuh internet: Alpine, Select2, dan SweetAlert2 dimuat dari CDN.
- Screenshot test gagal ada di `tests/Browser/Screenshots/` (tidak di-commit).

## Menulis test browser

- Tunggu Alpine sebelum mengklik tombol `x-on`: `->assertScript(ALPINE_SIAP)`.
- Pilih elemen lewat `name`: `byName('items[0][jumlah]')`.
- Server test plugin tidak membaca form `multipart`. Panggil `e2eUpload()` (middleware `Tests\Support\ParseMultipart`) untuk form multipart, termasuk yang tanpa berkas (mis. edit user).
- Server test browser membatasi body 128 KB. Uji batas upload (mis. 2 MB) di Feature, bukan browser.
- Menu sidebar modul tidak muncul saat test (`adminlteConfig()` dilewati di console), jadi navigasi memakai URL.

## Batasan angka

- Di SQLite pembagian bilangan bulat membuat HDP/HHP tampil 0, jadi angkanya tidak bisa diverifikasi di sini. Catat sebagai batasan di Notes, jangan ditandai lulus; verifikasi di MySQL atau manual.

## Yang belum dicakup (per 2026-12-17)

Telur negeri, pindah grading, grinding, karantina, afkir, export/import, dan panel `/admin` (hanya smoke).
Periksa `documentation/testing/e2e-browser.md` apakah daftar ini masih berlaku sebelum mengandalkannya.

## Saat test gagal

1. Baca screenshot dan pesan galat dulu; jangan langsung menambah `sleep`.
2. Bedakan flaky (CDN, Alpine belum siap) dari gagal sungguhan dengan menjalankan ulang satu test.
3. Jangan mengubah assertion supaya lulus sebelum `triage` mengklasifikasikan penyebabnya.
