---
name: project-execution
description: Menjalankan proyek aplikasi dari brief sampai rilis dengan alur kerja bertahap. Gunakan saat memulai, melanjutkan, atau mengecek status proyek aplikasi (klien maupun produk sendiri), atau saat diminta "jalankan proyek", "mulai proyek baru", "lanjut fase berikutnya".
---

> Skill oleh Naz · naz-dev-kit v0.25.0

# Orkestrator Proyek

Skill ini hanya mengatur **urutan fase**. Detail teknis tiap fase ada di skill spesialis. Jangan menyalin isinya ke sini. Diagram alur ada di references/alur-fase.md.

## Alur

| Fase | Skill | Output | Gerbang lanjut |
|---|---|---|---|
| 0. Ask | `project-ask` | `docs/ask/jawaban.json`, `docs/fondasi.md` | Pertanyaan inti non-bisnis terjawab dan fondasi disetujui (terkunci). Pertanyaan bisnis menyusul di awal brief (`project-ask bisnis`) |
| 1. Scoping | `project-scoping` | `docs/brief.md` + estimasi, `docs/prd.md`, `docs/fsd.md` | Brief, PRD, dan FSD disetujui (membaca `docs/fondasi.md`) |
| 2. UI/UX | `ui-ux` | Alur layar + mockup/komponen | Layar utama disetujui |
| 3. Implementasi | Satu fitur per putaran (references/putaran-fitur.md): `coder-monolith` + `ui-ux`, `project-sqa` (`write`, `run`, `triage`, `report`) | Fitur jalan dan diterima pengguna, test per fitur, RTM terisi bertahap | Semua requirement Critical dan High sudah diimplementasi dan test fiturnya lulus |
| 4. QA & rilis | `project-sqa` (`init` bila RTM belum ada), lalu checklist rilis | RTM terisi hasil uji, dokumen UAT | Semua kriteria di references/gerbang-fase-4.md lulus (inti: Critical dan High Covered, UAT ditandatangani, checklist rilis lulus) |

## Aturan

1. Di awal sesi, cek `docs/status.md` di proyek. Kalau belum ada, buat file itu dan mulai dari Fase 0 (Ask).
2. Kerjakan satu fase dalam satu waktu. Di akhir fase, tunjukkan output dan minta konfirmasi sebelum lanjut.
3. Perbarui `docs/status.md` setiap kali fase berubah: fase aktif, keputusan penting, dan pertanyaan terbuka.
4. Kalau pengguna hanya meminta satu bagian (misalnya "desain halaman login"), langsung pakai skill spesialisnya tanpa menjalankan seluruh alur.
5. Perubahan scope di tengah jalan: catat di `docs/status.md`, lalu tanyakan apakah estimasi perlu direvisi.
6. Berkomunikasi sesuai references/gaya-komunikasi.md: kritis, ringkas, fokus strategi.

## Format docs/status.md

```markdown
# Status Proyek: <nama>
- Fase aktif: <0-4>
- Terakhir diperbarui: <tanggal>

## Keputusan
- ...

## Pertanyaan terbuka
- ...
```
