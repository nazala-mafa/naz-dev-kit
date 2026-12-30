---
name: git-convention
description: Konvensi dan template Git: nama branch, judul commit, pesan commit lengkap, pull request, dan issue. Gunakan saat diminta membuat atau menamai branch, menulis atau memperbaiki pesan commit, menyiapkan PR atau issue, atau merapikan riwayat Git sebelum diserahkan.
---

> Skill oleh Naz · naz-dev-kit v0.28.0

# Konvensi Git

Satu pola untuk semua proyek supaya riwayat terbaca tanpa konteks. Keluaran utama tiap mode adalah
**teks** (nama, judul, pesan, deskripsi). Perintah Git atau `gh` dijalankan hanya bila diminta. Repo yang
punya pola berbeda: konfirmasi dulu, lalu catat di `docs/konvensi-proyek.md` (keputusan yang sudah
tercatat langsung dipakai).

## Aturan keras

- Jangan commit, push, atau membuat PR/issue tanpa diminta. Persetujuan untuk satu kali tidak berlaku untuk berikutnya.
- Jangan bekerja di branch default (`master`/`main`); usulkan branch dulu.
- Jangan `--no-verify`, `--amend`, atau force push pada commit yang sudah di-push atau branch bersama, kecuali pengguna memintanya.
- Jangan meng-commit rahasia (`.env`, kunci, kredensial). Kalau ada di perubahan, hentikan dan laporkan.
- Baca `git status` dan `git diff` sebelum menulis. Teks menggambarkan diff, bukan niat.

- Setelah PR di-merge, langsung hapus branch asalnya yang tidak terpakai (aturan dan pengecualian: `references/pull-request.md`).

## Mode dan template

Tanpa argumen: lihat `git status`, lalu tawarkan mode yang cocok. Tiap berkas berisi aturan, template, dan contoh.

| Mode | Keluaran | Berkas |
|---|---|---|
| `branch` | `<tipe>/<slug>` | `references/branch.md` |
| `commit-title` | Satu baris judul `tipe(scope): deskripsi` | `references/commit-title.md` |
| `commit-message` | Judul + isi + catatan kaki, dan cara membagi commit | `references/commit-message.md` |
| `pull-request` | Judul dan deskripsi PR | `references/pull-request.md` |
| `issue` | Teks issue | `references/issue.md` |
| `paket` | Daftar paket pekerjaan dari FSD, lalu issue per paket | `references/issue-dari-fsd.md` |

Baca hanya berkas mode yang dipakai. `commit-message` memakai aturan `commit-title`, jadi baca keduanya.

## Sebelum menyerahkan

Tampilkan `git log --oneline` branch ini. Periksa: tiap commit berdiri sendiri, judul cocok dengan isi
diff, tidak ada berkas yang kebetulan ikut, dan test yang relevan sudah dijalankan.
