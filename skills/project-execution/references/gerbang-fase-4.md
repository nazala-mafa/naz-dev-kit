# Gerbang Fase 4: QA & rilis

Fase 4 selesai bila **semua** kriteria di bawah lulus. Angka diambil dari RTM lewat `project-sqa report`,
bukan dihitung ulang di sini. Yang memutuskan lulus atau tidak adalah pengguna; skill hanya menyajikan tabel.

## Syarat masuk

- Gerbang Fase 3 lulus (semua requirement Critical dan High sudah diimplementasi dan test fiturnya lulus).
- RTM sudah ada (`project-sqa init`, dari FSD yang disetujui). Tanpa RTM, Fase 4 tidak dimulai.

## Kriteria

| # | Kriteria | Lulus bila | Sumber |
|---|---|---|---|
| 1 | RTM sinkron | `sync` bersih: tidak ada test yatim, Evidence rusak, atau status Sheet yang tidak cocok dengan hasil run | `project-sqa sync` |
| 2 | Cakupan Critical | 100% Covered. Parsial tidak dihitung lulus | Coverage Summary |
| 3 | Cakupan High | 100% Covered, atau sisanya punya waiver (lihat bawah) | Coverage Summary |
| 4 | Medium dan Low | Tidak memblokir. Angkanya dilaporkan; yang belum Covered tercatat sebagai utang di `docs/status.md` | Coverage Summary |
| 5 | Tanpa kegagalan | Tidak ada requirement Critical atau High berstatus Gagal atau Blocked. Gagal di Medium atau Low punya OQ dengan keputusan | Coverage Status |
| 6 | Kejelasan | Tidak ada requirement Critical atau High berstatus Needs Clarification. Requirement yang belum jelas tidak boleh dianggap Covered | Clarity |
| 7 | OQ | Tidak ada OQ terbuka berprioritas Critical atau High. OQ lain punya keputusan tunda | Open Questions & Gaps |
| 8 | Alur | Semua WF-nn lulus sebagai test alur di level System / E2E | Workflow Coverage |
| 9 | Regresi | Seluruh suite hijau pada commit yang akan dirilis; Feature dan Browser dijalankan terpisah, hasil dicatat apa adanya | `project-sqa run` |
| 10 | UAT | Semua butir `UAT-` berhasil diisi hasilnya, butir gagal punya keputusan, dan dokumen ditandatangani pengguna bisnis | Dokumen UAT |
| 11 | Checklist rilis | Semua butir `references/checklist-rilis.md` lulus; yang tidak berlaku ditulis alasannya | Checklist |

## Waiver

Satu-satunya cara melonggarkan kriteria 2, 3, 5, 6, atau 7. Hanya pengguna yang memberi. Dicatat di
`docs/status.md` per requirement: ID, kriteria yang dilonggarkan, alasan, risiko yang diterima, tanggal.
Critical tidak boleh diberi waiver pada kriteria 2 (stok, saldo, transaksi, keamanan, isolasi data):
kalau tidak bisa diuji, rilis ditahan.

## Cara menyajikan

Di akhir `project-sqa report`, tampilkan tabel ini dengan nilai nyata (mis. "Critical 41/41") dan kolom
lulus atau tidak. Lalu satu rekomendasi: rilis, atau daftar penghalang berurutan menurut prioritas. Jangan
membulatkan: 99% adalah tidak lulus.

## Setelah lulus

- Perbarui `docs/status.md`: Fase 4 selesai, tanggal, commit rilis, waiver yang berlaku, utang Medium dan Low.
- Tag rilis dibuat hanya atas permintaan (lihat aturan tidak commit tanpa diminta).
- Perubahan scope atau requirement setelah gerbang lulus membuka gerbang lagi untuk requirement yang terdampak: `project-scoping revisi`, lalu `project-sqa sync`.
