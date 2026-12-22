# Strategi per level

Level diambil dari kolom Test Level di RTM. Skill tidak mengubah level; kalau levelnya terasa keliru,
catat sebagai usulan dan tanyakan.

| Level | Isi | Tool (SPMS) | Lokasi | Perintah |
|-------|-----|-------------|--------|----------|
| Unit / Feature | Logika, validasi, permission, tenant, query, aturan stok. Request HTTP tanpa browser | Pest | `tests/Unit`, `tests/Feature` | `composer test`, `vendor/bin/pest tests/Feature/Xyz.php` |
| API | Endpoint mobile dan JSON: auth, upload, kontrak respons | Pest Feature | `tests/Feature/Mobile` | `vendor/bin/pest tests/Feature/Mobile` |
| System / E2E | Layar dan alur dengan browser sungguhan: klik, form, JavaScript | Pest Browser (`pestphp/pest-plugin-browser`, Playwright Chromium headless) | `tests/Browser` | `composer test:e2e`, `vendor/bin/pest tests/Browser/XyzTest.php` |
| Acceptance (UAT) | Penerimaan oleh pengguna bisnis, manual | Manusia | Dokumen UAT | tidak otomatis |

Di proyek lain, pakai tool yang sudah dipakai proyek itu. Tanyakan sebelum memperkenalkan tool baru.

## Memilih tempat

- Aturan yang bisa dibuktikan tanpa browser (validasi, permission, stok minus, tenant) ditulis di Feature walau requirement bertema layar. Pakai E2E hanya bila test case-nya level System / E2E atau yang diuji memang interaksi browser.
- Test case level System / E2E: satu file per kelompok modul, mengikuti pola `Rtm<Kelompok>Test.php`.
- Bukti (Evidence) di Sheet berupa path file test tanpa ekstensi, mis. `tests/Feature/PermissionGuardTest`.

## Group dan penamaan

Tiap test diberi group berisi ID requirement dan test case, supaya bisa dijalankan terarah:

```bash
vendor/bin/pest --group=REQ-KD-045
vendor/bin/pest --testsuite=Browser --group=REQ-KD-045
vendor/bin/pest --group=TC-GT-024
```

Nama test memuat ID test case di depannya, mis. `TC-GT-024: hapus telur keluar ikut menghapus output kemasan`.

## Alur utuh (workflow)

Baris di tab Workflow Coverage (WF-nn) diuji sebagai satu test berurutan di level System / E2E, dengan
angka antara yang diverifikasi di tiap langkah (mis. WF-01: 650/285 → 350/205 → opname 345/205/98).
Test per fitur tidak menggantikan test alur, dan sebaliknya.

## Urutan kerja yang disarankan

1. Critical dan High yang belum Covered (stok, saldo, transaksi, keamanan).
2. Test case Parsial: lengkapi assertion sebelum menulis test baru.
3. Workflow lintas fitur.
4. Medium dan Low.

## Memeriksa tooling (hanya bila diminta atau test browser belum jalan)

Audit dulu, jangan ubah apa pun. Laporkan dalam tabel (Item | ada/tidak/sebagian | versi | bukti):
- `@playwright/test` dan/atau `pestphp/pest-plugin-browser` di dependency, versi Playwright, browser terpasang.
- Skill dan MCP terkait (Playwright MCP, Claude in Chrome); kalau tidak bisa dipastikan dari CLI, tulis "perlu cek manual" dan jelaskan caranya.
- Stack, package manager, versi Node, ada CI atau tidak.

Setelah tabel: untuk tiap item yang belum ada, beri perintah install, dampak (file dan dependency), prioritas
(wajib / disarankan / opsional), urutan dependensi, dan risiko (konflik versi, file tertimpa, perlu restart).
Lalu tanya item mana yang dipasang. Pasang satu per satu, verifikasi, berhenti bila error.
