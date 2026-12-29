# Template FSD

Tulis ke `docs/fsd.md`. Bila lebih dari kira-kira 15 menu, pecah ke `docs/fsd/`: `00-index.md` (bagian 1-3, 12, 13)
dan satu berkas per modul. ID dan urutan tetap sama.

Pembaca: developer, QA, analis. Tujuan dan scope ada di PRD; jangan diulang di sini.

## Kerangka

```markdown
**FSD <nama aplikasi>**

Functional Specification Document. Versi 1.0, <tanggal>. Status: draf untuk ditinjau.

# 1. Pendahuluan
<Isi dokumen, pembaca, hubungan dengan PRD. Tiga butir tetap:>
- Requirement ID sama dengan yang ada di RTM, sehingga bisa ditelusuri ke test case.
- <Sumber spesifikasi: rancangan (to-be) atau mengikuti kode (as-built) per tanggal>
- <Lokasi daftar route lengkap dan kontrak API bila ada>

# 2. Gambaran Sistem
## 2.1 Arsitektur
| Bagian | Cakupan | Lokasi kode |
|---|---|---|
<Lebih dari satu surface: tabel Surface, lihat "Surface dan tenancy".>
## 2.2 Pemisahan data dan hak akses
## 2.3 Konvensi halaman daftar, form, dan pesan

# 3. Alur Lintas Menu
| ID | Alur | Urutan | Hasil yang diharapkan |
|---|---|---|---|
| WF-01 | ... | ... | ... |

# 4..N. Modul (satu bab per modul)
## <n.m> <Menu>
...(lihat "Bagian per menu")

## Requirement umum <Modul>

# N+1. Requirement Lintas Modul dan Keamanan
| ID | Fitur | Requirement | Prioritas |
|---|---|---|---|

# N+2. Gap dan Pertanyaan Terbuka
| ID | Kategori | Pertanyaan / Gap | Tindak lanjut | Prioritas |
|---|---|---|---|---|
```

## Bagian per menu

Urutan nomor mengikuti sidebar aplikasi. Hierarki: Modul (bab) > Menu Group (bila ada) > Menu (bagian) > Fitur
(baris requirement).

```markdown
### 5.2 Stok Barang
<Satu kalimat: menu ini untuk apa.>

- **Alamat:** /gudang/stok (route gudang.stok.index)
- **Hak akses:** gudang.stok.menu-stok; aksi: tambah-stok, edit-stok, hapus-stok

**Aturan dan perilaku**
- <Filter, urutan, pagination bila menyimpang dari Konvensi 2.3>
- <Field form, mana wajib, mana unik, batas nilai>
- <Perhitungan: rumus dan sumber datanya>
- <Kapan hapus atau ubah ditolak>
- <Efek ke menu lain>

**Requirement**
| ID | Fitur | Requirement | Prioritas |
|---|---|---|---|
| REQ-FUNC-010 | Tambah stok | Petugas dapat mencatat stok harian per rak. | High |
| REQ-VAL-010 | Satu data per tanggal | Stok untuk rak dan tanggal yang sama ditolak dengan pesan di field tanggal. | High |
```

## Surface dan tenancy

Dari `docs/fondasi.md` (FND-08 sampai FND-12). Satu surface dan satu pemilik data: tidak ada tambahan apa pun.

**Lebih dari satu surface.** Di 2.1, di bawah tabel arsitektur:

| Surface | Pengguna | Login | Alamat dasar |
|---|---|---|---|
| Publik | Pengunjung anonim | Tanpa | / |
| Panel tenant | Admin tenant | Wajib | /admin |

Lalu tiap menu mendapat baris `- **Surface:** <nama dari tabel 2.1>` di atas Alamat. Menu yang tampil di dua surface dengan hak atau isi berbeda ditulis sebagai dua menu. Tabel requirement tidak berubah: surface diturunkan dari menunya.

**Multi-tenant.** Di 2.2 tulis: apa itu tenant, strategi isolasi (FND-10), tabel atau data yang milik tenant dan yang global, peran per surface (FND-12), bisakah satu pengguna anggota beberapa tenant, dan akses admin platform (FND-11). Requirement AUTH isolasi tenant ditulis di "Requirement Lintas Modul dan Keamanan".

## Aturan isi

- **Tabel requirement persis empat kolom** (ID, Fitur, Requirement, Prioritas). RTM membaca tabel ini; jangan tambah atau ubah urutan kolom. Requirement Type diturunkan dari keluarga ID (FUNC, VAL, BR, AUTH); pilihannya ada di keluarga-id.md.
- **Aturan dan perilaku** menjelaskan; **Requirement** menetapkan yang harus lulus. Setiap butir aturan yang bisa gagal harus punya requirement.
- **Konvensi 2.3** memuat perilaku standar (format kolom, filter tanggal, export, pagination, pesan validasi, konfirmasi hapus). Menu hanya menulis penyimpangannya.
- **ID** memakai empat keluarga (lihat keluarga-id.md dan id-dan-keterlacakan.md); modul tidak masuk ID.
- **Catatan** di sel requirement dipakai untuk: `Sudah diperbaiki, sebelumnya dugaan bug: ...`, `Disengaja (OQ-nn)`, `Belum ditentukan (OQ-nn)`.
- **Alur lintas menu (WF-nn)**: hanya alur yang melewati lebih dari satu menu atau modul. Alur satu menu cukup requirement. Kolom Hasil berisi hal yang bisa diperiksa. Bila belum didefinisikan, tulis "Belum didefinisikan (lihat OQ-nn)".
- **Requirement umum <Modul>** untuk aturan yang berlaku di seluruh menu satu modul (mis. stok tidak boleh minus, hapus ditolak bila sudah dipakai).
- **Requirement lintas modul dan keamanan** memuat login, otorisasi per menu dan aksi, isolasi data antar penyewa, dan efek antar modul (termasuk yang sengaja tidak terhubung).
- **Gap dan pertanyaan terbuka** diisi `OQ-nn`. Setelah RTM ada, status OQ dikelola di RTM; FSD menyimpan daftar awal dan menyebut itu di judul bagiannya.
- **Modul tanpa layar** (API mobile, proses terjadwal): ganti Alamat dengan endpoint atau jadwal, tetap pakai tabel requirement yang sama. Kontrak lengkap tetap di file kontrak (mis. OpenAPI), FSD merujuknya.
