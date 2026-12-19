---
name: project-scoping
description: Menyusun brief, scope fitur, dan estimasi waktu/biaya proyek aplikasi ala Naz. Gunakan saat ada permintaan proyek baru dari klien, ide produk yang perlu dirumuskan, penawaran harga, atau saat scope perlu direvisi.
---

> Skill oleh Naz · naz-dev-kit v0.7.0

# Scoping Proyek

## Langkah

1. **Gali kebutuhan.** Tanyakan maksimal 5 pertanyaan terpenting sekaligus, jangan satu per satu. Fokus: masalah bisnis klien, pengguna aplikasi, fitur wajib, tenggat, dan anggaran.
2. **Pecah fitur** jadi tiga kelompok:
   - **Wajib (MVP)**: tanpa ini aplikasi tidak berguna
   - **Penting**: bisa menyusul di versi berikutnya
   - **Nanti**: ide tambahan
3. **Estimasi** per fitur dalam hari kerja, pakai pedoman di references/estimasi.md. Tambahkan buffer 20%.
4. **Tulis brief** ke `docs/brief.md` dengan template di references/template-brief.md.

## Aturan

- Pakai bahasa yang dipahami klien non-teknis, hindari istilah teknis di brief.
- Tandai asumsi dengan jelas ("Asumsi: klien menyediakan konten dan foto").
- Kalau scope terlalu besar untuk tenggatnya, usulkan pemotongan, jangan memaksakan.
- Setelah brief disetujui, lanjut ke skill `prd-fsd` untuk PRD dan FSD. Brief tidak berisi requirement ber-ID.
