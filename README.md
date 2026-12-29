# naz-dev-kit

Plugin Claude Code berisi skill eksekusi proyek aplikasi.

## Coba langsung (mode pengembangan)
```bash
cd ~/naz-dev-kit
claude --plugin-dir .
```
Lalu cek `/help` untuk melihat `/naz-dev-kit:mulai-proyek`, dan minta misalnya "desain halaman login aplikasi bengkel" untuk menguji `ui-ux`.

## Pakai di semua proyek
Salin atau symlink tiap folder skill ke `~/.claude/skills/`:
```bash
for s in skills/*/; do ln -s "$PWD/$s" ~/.claude/skills/; done
```

## Struktur
```
.claude-plugin/plugin.json
skills/
  project-execution/   orkestrator
  project-ask/         Ask: keputusan fondasi sebelum scoping (docs/fondasi.md)
  project-scoping/     brief, proposal, PRD, FSD (requirement ber-ID)
  ui-ux/
  coder-monolith/      implementasi aplikasi monolit (Laravel, Next.js + Supabase)
  project-sqa/         SQA: init RTM dari FSD, testing berbasis RTM, UAT, Feature Tracker
  git-convention/      konvensi Git: template branch, commit, PR, issue
commands/
  mulai-proyek.md
  catat.md
  improve.md
INBOX.md                   antrean ide perbaikan
CHANGELOG.md
CLAUDE.md                  konteks untuk melanjutkan pengembangan
```

## Form Ask di situs lokal
```bash
python3 scripts/build-docs.py --tambah-proyek NAMA /jalur/ke/proyek   # sekali per proyek
python3 scripts/build-docs.py --serve                                  # buka http://127.0.0.1:8000/proyek.html
```
Form menulis hanya `docs/ask/jawaban.json` di proyek terdaftar. Fondasi dikunci lewat `/naz-dev-kit:project-ask kunci`.

## Alur improve
Tangkap dulu, olah belakangan. Jangan edit skill saat sedang mengerjakan proyek.
1. Di proyek mana pun, saat ada ide: `/naz-dev-kit:catat "isi ide"`. Satu baris masuk ke `~/naz-dev-kit/INBOX.md`, lalu kerjaan lanjut.
2. Di sesi khusus di `~/naz-dev-kit`: `/naz-dev-kit:improve`. Tiap ide diusulkan sebagai diff, kamu pilih setuju / ubah / lewati / hapus. Hasilnya menaikkan versi, menulis `CHANGELOG.md`, dan mengusulkan pesan commit (tidak commit otomatis).
3. Jalankan `claude plugin update naz-dev-kit@naz-local` agar sesi lain memakai versi baru.
