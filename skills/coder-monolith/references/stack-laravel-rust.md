# Stack: Laravel for Rust

Dibaca bersama konvensi.md. `AGENTS.md` dan skill bawaan proyek adalah acuan utama; baca dokumentasi versi yang terpasang, jangan menebak API dari Laravel PHP.

## Penerapan
- Handler per resource di `src/http/handlers/`.
- Validasi input dengan `Valid<T>`.
- Tanpa Repository: `AGENTS.md` melarang lapisan spekulatif. Scope tenant tetap di satu tempat (mis. method pada model).

## Cek sebelum selesai
1. `laravel migrate` (atau `cargo run -- migrate`) tanpa error
2. `cargo test`
3. `cargo clippy --all-targets`
4. `cargo fmt --check`
5. Bila frontend ikut berubah: `npm run types:check` dan `npm run check`

## Tenancy
Hanya bila multi-tenant; dibaca bersama tenancy.md. **Belum diuji di proyek nyata.** Diperiksa terhadap `docs/` di repo `laravel/rust-framework` pada 2026-12-30; API masih muda, baca dokumentasi versi terpasang.

- Scope di dokumentasi model bersifat eksplisit (dipanggil di query); tidak ada global scope yang didokumentasikan. Sediakan satu jalan masuk per model (mis. fungsi yang mengembalikan query tersaring tenant, atau relasi `tenant.projects()`) dan jangan memanggil `Model::query()` atau `find` langsung untuk data tenant.
- Route model binding (`project: Project`) mencari berdasarkan kunci saja. Sarangkan di bawah tenant dengan `scope_bindings()`, dan middleware memastikan pengguna anggota tenant di URL itu; atau periksa kepemilikan di policy.
- `unique` dan `exists` disaring: `Rule::unique(Member::email).filter(Member::team_id.eq(team))` di fungsi `rules`.
- Nilai `laravel::context` ikut ke job antrean; tetap saring query di dalam job dengan tenant itu.
- Kunci cache dan path berkas memuat ID tenant.
