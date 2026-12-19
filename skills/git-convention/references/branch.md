# Nama branch
Keluaran utama: **nama branch**. Membuat branch (`git switch -c`) hanya bila diminta. Kalau
sedang di branch default (`master`/`main`) dan akan mengubah kode, usulkan nama lalu minta persetujuan.

## Aturan

- Format `<tipe>/<slug>`: huruf kecil, kata dipisah tanda hubung, tanpa spasi dan tanpa tanggal (riwayat Git sudah menyimpannya).
- Tipe sama dengan tipe commit: `feat`, `fix`, `refactor`, `docs`, `test`, `chore`, `ci`.
- Slug 2 sampai 5 kata, menyebut hasilnya, bukan langkahnya. Sertakan ID bila ada (`oq-27`, `req-br-012`, `issue-14`).
- Satu branch per paket pekerjaan. Pekerjaan yang tidak berkaitan dipindah ke branch lain.
- Cabang dari branch dasar yang ditentukan Naz atau repo (SPMS: `dev`). Tidak jelas: tanya.
- Repo yang sudah punya pola penamaan sendiri yang konsisten: ikuti, dan sebut perbedaannya.

---

```
<tipe>/<slug-singkat>
<tipe>/<id>-<slug-singkat>
```

| Tipe | Dipakai untuk | Contoh |
|---|---|---|
| `feat` | Fitur atau menu baru | `feat/laporan-stok-gudang` |
| `fix` | Perbaikan bug, OQ | `fix/oq-27-validasi-logo` |
| `refactor` | Ubah struktur tanpa ubah perilaku | `refactor/pisah-cek-tenant` |
| `docs` | Dokumen: PRD, FSD, README | `docs/fsd-modul-penjualan` |
| `test` | Test dan RTM | `test/rtm-tc-feature` |
| `chore` | Pembersihan, dependensi | `chore/hapus-kode-mati` |
| `ci` | Pipeline dan validasi | `ci/validasi-plugin` |

Dihindari: `fix-bug`, `perbaikan`, `naz/coba-coba`, `feat/Laporan Stok`, nama yang memuat tanggal.
