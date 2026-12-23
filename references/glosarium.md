# Glosarium naz-dev-kit

Istilah bawaan plugin. Pakai istilah di kolom pertama agar konsisten.

## Acuan menurut asalnya

| Istilah | Padanan Inggris | Asal | Contoh | Berlaku |
|---|---|---|---|---|
| Acuan bawaan | bundled references / built-in defaults | ikut terbawa di plugin | `references/*.md`, `hooks/sikap-kerja.md` | semua proyek, di mesin yang memasang plugin |
| Acuan proyek | project conventions | dibuat untuk satu proyek | `docs/fondasi.md`, `docs/konvensi-proyek.md` | proyek itu saja |
| Acuan titipan | user-provided context | dibawa pengguna dari luar percakapan | brief klien, contoh desain, tautan | tugas itu, kecuali dicatat ke acuan proyek |
| Acuan sesi | session context | terbentuk di dalam percakapan | arahan di chat, keputusan yang disepakati, temuan agen saat cek repo, asumsi kerja | sesi itu, kecuali dicatat ke acuan proyek |
| Acuan lokal | user-level settings | sudah ada di laptop, di luar plugin dan proyek | `~/.claude/CLAUDE.md`, memory, config aplikasi | laptop itu saja |

## Catatan

- **Pengguna** = orang yang memakai plugin ini (developer). Pemakai aplikasi yang dibangun disebut **pengguna aplikasi**.
- Acuan lokal tidak menjadi dasar skill. Kalau isinya penting, pindahkan ke acuan bawaan lewat `/naz-dev-kit:catat`.
- Acuan titipan dan acuan sesi yang berlaku seterusnya dicatat ke acuan proyek. Dari acuan sesi, hanya yang sudah disetujui; asumsi yang belum disetujui tidak dicatat sebagai keputusan.
- Di Claude Code, `local` berarti setelan pribadi untuk satu proyek (`.claude/settings.local.json`). Acuan lokal di sini setara dengan `user` scope.
