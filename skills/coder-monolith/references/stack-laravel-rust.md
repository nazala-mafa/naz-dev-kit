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
