# Changelog

## v0.6.0 · 2026-12-17
- Tambah skill `rtm-test`: testing aplikasi dengan RTM (Google Sheet) sebagai sumber kebenaran. Mode `sync`, `plan`, `write`, `run`, `triage`, `report`, `uat`.
- `rtm-test/references/`: `rtm-schema.md` (tab, kolom, ID, kolom yang boleh ditulis), `level-strategy.md`, `conventions-to-verify.md`, `env-gotchas.md`, `git-flow.md`.
- Belum ada: folder `workflows/` dan `templates/` (alur tiap mode masih ringkas di SKILL.md).
- Baris kredit semua skill dinaikkan ke v0.6.0.

## v0.5.1 · 2026-12-09
- `ui-ux`: pisahkan stack. `references/stack.md` jadi indeks stack; isi lama pindah ke `references/stack-laravel-rust-inertia-react.md`. Stack lain mengikuti pola `stack-<nama>.md`.

## v0.5.0 · 2026-12-09
- `ui-ux`: tambah `references/format-desain-sistem.md`: konvensi variabel palet CSS tiga lapis, profil gaya per proyek (satu format untuk banyak gaya), dan personalisasi tampilan oleh pengguna (font, palet, ukuran, jarak, mode).
- `ui-ux`: aturan kursor tangan untuk elemen yang bisa diklik; komponen tanpa nilai tetap (semua lewat token).
- `ui-ux`: SKILL.md menambah langkah "tentukan profil gaya"; `stack.md` mencatat penyimpanan preferensi tampilan; `selera-visual.md` ditandai sebagai profil Selaras.

## v0.4.0 · 2026-12-09
- `ui-ux`: tambah `references/design-system-selaras.md` (standar desain sistem dari implementasi Selaras POS) sebagai referensi wajib.
- `ui-ux`: standar dibatasi untuk Laravel for Rust + Inertia React; sumber kebenaran = repo `nazala-mafa/laravel-rust-pos` (bukan path lokal); alur kerja jadi desktop-first untuk admin.
- `ui-ux`: isi `stack.md`, `selera-visual.md`, `komponen.md` dengan nilai nyata (hapus TODO); SKILL.md mewajibkan memakai komponen standar.

## v0.3.0 · 2026-12-09
- BREAKING: konvensi penamaan baru, tanpa prefix `naz-` pada skill dan command. Panggil lewat namespace plugin: `/naz-dev-kit:ui-ux`, `/naz-dev-kit:project-execution`, `/naz-dev-kit:project-scoping`, `/naz-dev-kit:laravel-backend`, `/naz-dev-kit:mulai-proyek`, `/naz-dev-kit:catat`, `/naz-dev-kit:improve`.
- Referensi nama di README, CLAUDE.md, command, dan orkestrator disesuaikan.

## v0.2.0 · 2026-12-09
- Tambah mekanisme self-improvement: `/naz-catat` (tangkap ide ke `INBOX.md`) dan `/naz-improve` (olah inbox jadi perbaikan skill).
- Tambah `INBOX.md` dan `CHANGELOG.md`.
- Tambah `marketplace.json` (marketplace lokal `naz-local`).
- README: bagian "Alur improve". CLAUDE.md: keputusan alur improvement.

## v0.1.0
- Rilis awal: 4 skill (`naz-project-execution`, `naz-project-scoping`, `naz-ui-ux`, `naz-laravel-backend`) dan `/naz-mulai-proyek`.
