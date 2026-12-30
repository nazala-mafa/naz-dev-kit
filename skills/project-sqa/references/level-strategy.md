# Strategi per level

Level diambil dari kolom Test Level di RTM. Skill tidak mengubah level; kalau levelnya terasa keliru,
catat sebagai usulan dan tanyakan.

| Level | Isi |
|-------|-----|
| Unit / Feature | Logika, validasi, permission, tenant, query, aturan stok. Request HTTP tanpa browser |
| API | Endpoint untuk klien lain: auth, upload, kontrak respons |
| System / E2E | Layar dan alur dengan browser sungguhan: klik, form, JavaScript |
| Acceptance (UAT) | Penerimaan oleh pengguna bisnis, manual, lewat dokumen UAT |

Tool, lokasi file, dan perintah tiap level dibaca dari proyek (`CLAUDE.md`, konfigurasi test, test yang
sudah ada). Pakai tool yang sudah dipakai proyek. Tanyakan sebelum memperkenalkan tool baru.

## Usulan alat per stack

Dipakai hanya bila proyek belum punya alat untuk level itu. Ini usulan, bukan izin memasang: pemasangan atas
persetujuan, dan dilakukan serta diverifikasi sebelum test pertama ditulis.

| Stack (FND-13) | Unit / Feature dan API | System / E2E |
|---|---|---|
| Next.js + Supabase | Vitest ke Supabase lokal, termasuk RLS: client `supabase-js` dengan kunci publishable, sebagai tanpa login dan sebagai user (`supabase test db` untuk test di database) | Playwright |
| Laravel (PHP) | Pest (atau PHPUnit bila sudah dipakai) | Pest browser testing atau Laravel Dusk |
| Laravel for Rust | `cargo test` | Playwright |
| Golang | `go test` | Playwright |

Vitest belum mendukung Server Component `async`; layar seperti itu diuji lewat E2E. Cek versi dan cara pasang
di dokumentasi resmi saat memasang. Stack lain: usulkan runner bawaan bahasanya, dan tanyakan.

## Memilih tempat

- Aturan yang bisa dibuktikan tanpa browser (validasi, permission, stok minus, tenant) ditulis di Feature walau requirement bertema layar. Pakai E2E hanya bila test case-nya level System / E2E atau yang diuji memang interaksi browser.
- Test case level System / E2E: satu file per kelompok modul, mengikuti pola nama test proyek.
- Bukti (Evidence) di Sheet berupa path file test tanpa ekstensi.

## Group dan penamaan

Tiap test diberi group atau tag berisi ID requirement dan test case, dengan cara yang didukung test runner
proyek, supaya bisa dijalankan terarah (mis. `REQ-VAL-012`, `TC-PRD-024`).

Nama test memuat ID test case di depannya, mis. `TC-PRD-024: hapus barang keluar mengembalikan stok`.

## Alur utuh (workflow)

Baris di tab Workflow Coverage (WF-nn) diuji sebagai satu test berurutan di level System / E2E, dengan
angka antara yang diverifikasi di tiap langkah (mis. WF-01: stok 100 → terjual 30, sisa 70 → opname 68).
Test per fitur tidak menggantikan test alur, dan sebaliknya.

## Urutan kerja yang disarankan

1. Critical dan High yang belum Covered (stok, saldo, transaksi, keamanan).
2. Test case Parsial: lengkapi assertion sebelum menulis test baru.
3. Workflow lintas fitur.
4. Medium dan Low.

## Memeriksa tooling (hanya bila diminta atau test browser belum jalan)

Audit dulu, jangan ubah apa pun. Laporkan dalam tabel (Item | ada/tidak/sebagian | versi | bukti):
- Tool browser test di dependency, versinya, dan browser terpasang.
- Skill dan MCP terkait (Playwright MCP, Claude in Chrome); kalau tidak bisa dipastikan dari CLI, tulis "perlu cek manual" dan jelaskan caranya.
- Stack, package manager, versi Node, ada CI atau tidak.

Setelah tabel: untuk tiap item yang belum ada, beri perintah install, dampak (file dan dependency), prioritas
(wajib / disarankan / opsional), urutan dependensi, dan risiko (konflik versi, file tertimpa, perlu restart).
Lalu tanya item mana yang dipasang. Pasang satu per satu, verifikasi, berhenti bila error.
