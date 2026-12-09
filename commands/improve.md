---
description: Proses INBOX.md menjadi perbaikan skill naz-dev-kit
---

Proses ide di `/home/naz/naz-dev-kit/INBOX.md` menjadi perbaikan plugin. Kerjakan di folder `/home/naz/naz-dev-kit` dan ikuti `CLAUDE.md` di sana.

1. Baca `INBOX.md`. Kalau tidak ada baris ide, bilang saja lalu berhenti.
2. Untuk tiap ide: tentukan skill/file tujuan, tunjukkan usulan perubahan sebagai diff singkat, lalu tunggu keputusan per ide: **setuju / ubah / lewati / hapus**. Jangan menerapkan apa pun sebelum ada persetujuan.
3. Terapkan ide yang disetujui. Aturan: SKILL.md tetap ringkas, detail masuk ke `references/`, `description` fokus pada kapan skill dipakai.
4. Naikkan `version` di `.claude-plugin/plugin.json` (patch untuk perbaikan kecil, minor untuk fitur atau skill baru), lalu samakan baris kredit `> Skill oleh Naz · naz-dev-kit vX.Y.Z` di semua `SKILL.md`.
5. Tulis entri baru di bagian atas `CHANGELOG.md`: versi, tanggal, daftar perubahan.
6. Hapus ide yang sudah diproses (disetujui, diubah, atau dihapus) dari `INBOX.md`. Ide yang dilewati tetap disimpan.
7. Usulkan pesan git commit, tapi JANGAN commit sebelum disetujui.
8. Ingatkan untuk menjalankan `claude plugin update naz-dev-kit@naz-local` supaya perubahan terambil di sesi lain.
