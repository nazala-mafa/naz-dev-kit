# naz-dev-kit: konteks pengembangan

Folder ini adalah plugin Claude Code berisi skill-skill untuk eksekusi proyek aplikasi.

## Keputusan yang sudah diambil
- Dasar plugin (metode, konvensi, nilai bawaan) ada di dalam plugin, tidak bersumber dari luar (repo lain, Drive). Sheet yang dibuat saat mengerjakan proyek boleh.
- Plugin harus bisa dipahami pengguna selain pembuatnya: tidak merujuk repo, proyek, atau referensi pribadi; contoh memakai istilah atau produk yang umum dikenal (mis. WordPress).
- Penamaan: skill dan command TANPA prefix `naz-` (huruf kecil, angka, tanda hubung; tanpa titik). Namespace plugin sudah memberi prefix, jadi dipanggil `/naz-dev-kit:<nama>`, contoh `/naz-dev-kit:ui-ux`, `/naz-dev-kit:catat`. Nama folder = nilai `name` di frontmatter.
- Tiap skill punya baris kredit di body: `> Skill oleh Naz · naz-dev-kit vX.Y.Z`
- Pedoman penulisan dokumen untuk dibaca manusia hanya hidup di `skills/project-scoping/references/pedoman-penulisan.md`. Skill lain merujuknya, jangan menyalin.
- Arsitektur: skill spesialis per kebutuhan + satu orkestrator tipis. Detail dipecah ke `references/`, bukan ke skill baru.
- Orkestrator hanya menyebut nama skill lain, tidak menyalin isinya.
- Sikap kerja (kritis, bukan yes-man, beri rekomendasi) hanya hidup di `hooks/sikap-kerja.md`, disuntikkan hook SessionStart. Jangan salin ke SKILL.md.
- Konflik konvensi proyek vs plugin: konfirmasi dulu, catat di `docs/konvensi-proyek.md` proyek. Aturannya di `hooks/sikap-kerja.md`; panduan cek gap backend di `coder-monolith/references/cek-gap.md`.
- Improvement lewat INBOX.md → /naz-dev-kit:improve, tidak mengedit skill langsung saat sedang mengerjakan proyek.

## Isi
- `references/glosarium.md`: istilah bawaan plugin
- `project-execution`: orkestrator (Ask + scoping + PRD/FSD → UI/UX → implementasi → QA & rilis)
- `project-ask`: Fase 0, pertanyaan fondasi (jenis, surface, tenancy, stack, auth, hosting, uji) → `docs/fondasi.md`; daftar pertanyaan terstruktur di `references/pertanyaan.json`, juga dipakai form di situs lokal (`scripts/build-docs.py --serve`, halaman Proyek)
- `project-scoping`: brief, estimasi, scope, proposal, PRD, FSD (requirement ber-ID, per menu), mode as-built; ID selaras dengan `project-sqa`
- `ui-ux`: selera visual, komponen, stack & kapasitas
- `coder-monolith`: implementasi aplikasi monolit lintas stack (Laravel, Next.js + Supabase); bagian umum di SKILL.md, detail per stack di references
- `project-sqa`: SQA, testing aplikasi dengan RTM (Google Sheet) sebagai sumber kebenaran: init, sync, plan, write, run, triage, report, uat
- `git-convention`: konvensi Git; template per mode di references: branch, commit-title, commit-message, pull-request, issue

## Yang masih harus dikerjakan
- Isi semua bagian bertanda `TODO`, yaitu `project-scoping/references/estimasi-nilai-awal.md` dan `project-execution/references/checklist-rilis.md`
- Buat Google Sheet estimasi dari `project-scoping/references/estimasi-nilai-awal.md` (metode di `estimasi.md`); sheet hanya alat hitung, nilai tetap bersumber di plugin
- Uji triggering tiap skill dengan beberapa contoh permintaan
- Naikkan `version` di `.claude-plugin/plugin.json` dan baris kredit setiap ada perubahan berarti

## Aturan saat mengedit
- `description` fokus pada *kapan* skill dipakai
- SKILL.md tetap ringkas; detail ke `references/`
