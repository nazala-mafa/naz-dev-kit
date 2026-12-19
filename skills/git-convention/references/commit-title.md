# Judul commit
Keluaran utama: **satu baris judul**. Untuk pesan lengkap (isi dan catatan kaki), pakai mode `commit-message`.


## Aturan

- Format: `tipe(scope): deskripsi`. Scope opsional: modul, skill, atau ID (`fix(OQ-27): ...`).
- Bahasa Indonesia, huruf kecil setelah tipe, bentuk perintah ("tambah", "perbaiki"), tanpa titik, maksimal 72 karakter.
- Menggambarkan **perilaku yang berubah**, bukan nama berkas atau niat. Baca `git diff --staged` dulu; judul yang tidak cocok dengan diff harus ditulis ulang.
- Satu judul untuk satu perubahan logis. Kalau judul butuh "dan" untuk dua hal yang tidak berkaitan, itu dua commit.
- Perubahan yang merusak: tambah `!` setelah tipe (`feat(api)!: ...`) dan jelaskan di isi (berkas commit-message.md).
- Di repo naz-dev-kit, versi plugin ikut di akhir judul dalam kurung: `feat(project-sqa): tambah mode init (v0.9.0)`.
- Dilarang judul generik: `update`, `fix bug`, `perubahan`, `wip`.

---

```
tipe(scope): deskripsi singkat bentuk perintah
```

| Tipe | Dipakai untuk |
|---|---|
| `feat` | Kemampuan baru yang terlihat pengguna |
| `fix` | Perbaikan bug atau OQ |
| `refactor` | Ubah struktur tanpa ubah perilaku |
| `docs` | Dokumen saja |
| `test` | Test dan RTM |
| `chore` | Pembersihan, dependensi, inbox |
| `ci` | Pipeline dan validasi |

Contoh:
- `feat(laporan): tambah laporan stok per gudang`
- `fix(OQ-27): validasi isian dan berkas logo di Setting General`
- `refactor(auth): pisahkan pengecekan tenant dari controller`
- `test(RTM): test Feature untuk requirement level Unit / Feature`
- `docs: sinkronkan pemetaan RTM dengan test terbaru`
- `chore: hapus kode yang tidak terpakai`
- `ci: tambah validasi struktur plugin`

Sebelum dan sesudah:
- `update stok` → `fix(stok): tolak pengeluaran yang melebihi saldo`
- `perbaikan controller` → `refactor(penjualan): pindahkan hitung total ke service`
