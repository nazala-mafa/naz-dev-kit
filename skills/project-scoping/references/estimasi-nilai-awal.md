# Nilai Awal Estimasi (sementara)

Nilai bawaan estimasi, dipakai bersama `estimasi.md` dan untuk mengisi Google Sheet estimasi bila dibuat.
Semua nilai selain CRUD acuan adalah tebakan awal.

<!-- TODO Naz: koreksi poin setelah ada catatan realisasi -->

### Pembanding CRUD (sementara)

| Operasi | Acuan | Berelasi | Induk-rincian |
|---|---|---|---|
| Create | 1 | 1,5 | 3 |
| Read list | 2 | 3 | 3 |
| Read detail | 1 | 1,5 | 2 |
| Update | 1 | 1,5 | 4 |
| Delete | 0,5 | 1 | 1 |
| **Total** | **5,5** | **8,5** | **13** |

### Jenis pekerjaan lain (sementara)

<!-- TODO Naz: koreksi poin; angka di luar acuan adalah tebakan awal -->

| Kode | Pekerjaan | Cakupan | Poin |
|---|---|---|---|
| A1 | Login dan logout | sesi, pembatasan percobaan | 4 |
| A2 | Registrasi dan verifikasi email | form, email, kirim ulang | 6 |
| A3 | Lupa dan reset password | token, email, kedaluwarsa | 4 |
| A4 | Kelola pengguna | daftar, tambah, ubah, nonaktifkan | 8 |
| A5 | Role dan permission | matriks hak, penjagaan route dan menu | 13 |
| B1 | CRUD dasar | acuan | 5,5 |
| B2 | CRUD berelasi | pilihan relasi, filter, tambah cepat | 8,5 |
| B3 | CRUD induk-rincian | baris berulang, total, simpan atomik | 13 |
| B4 | Unggah berkas atau gambar | validasi, penyimpanan, pratinjau | 3 |
| C1 | Transaksi sederhana | nomor dokumen, status, batal/void | 13 |
| C2 | Transaksi stok atau saldo | mutasi, riwayat, data bentrok, pembalikan | 24 |
| C3 | Persetujuan bertingkat | status, aktor, notifikasi, riwayat | 17 |
| C4 | Kasir atau input cepat | keyboard, keranjang, cetak struk | 30 |
| D1 | Laporan tabel | filter periode, total | 5 |
| D2 | Ekspor CSV/Excel | mengikuti filter | 2 |
| D3 | Cetak PDF | template dokumen, tata letak | 7 |
| D4 | Dashboard | per 4 widget atau grafik | 10 |
| E1 | Notifikasi email atau WA | template, antrean, gagal kirim | 8 |
| E2 | Payment gateway | tagihan, callback, kedaluwarsa, rekonsiliasi | 40 |
| E3 | API mobile | per 5 endpoint, auth token, kontrak | 10 |
| E4 | Impor data lama | pemetaan, validasi, laporan baris gagal | 13 |
| E5 | Setup proyek | repo, stack, layout dasar | 6 |
| E6 | Deploy pertama | server, domain, SSL, backup | 8 |
| A6 | Profil dan ganti password | data diri, foto, sandi | 4 |
| A7 | Log aktivitas | pencatatan, daftar, filter | 8 |
| F1 | Pengaturan aplikasi | identitas usaha, preferensi | 5 |
| F2 | Pengaturan > Tampilan | font, palet, kepadatan, mode, pratinjau | 13 |
| F3 | Notifikasi dalam aplikasi | daftar, tanda baca, lencana | 8 |
| F4 | Tugas terjadwal | jadwal, gagal dan ulang, log | 5 |
| F5 | Barcode atau QR | buat, cetak, pindai | 8 |
| F6 | Halaman publik | per halaman statis atau landing | 4 |
| F7 | Dasar multi-tenant | isolasi data, pindah tenant, undangan | 30 |

E5 dan E6 dihitung sebagai pekerjaan per proyek.

## Pengali

`poin fitur = poin dasar x (1 + jumlah tambahan) x (1 + buffer)`

Tambahan **dijumlahkan**, bukan dikalikan berantai. Bulatkan hasil ke 0,5. Nilai di bawah sementara.

| Tambahan | Nilai | Jangan dipakai pada |
|---|---|---|
| Field banyak, per kelipatan 5 di atas 5 field | +0,2 | |
| Hak akses per data (hanya milik atau cabang sendiri) | +0,3 | A5 |
| Perhitungan uang atau stok | +0,3 | C1–C4, E2 (sudah termasuk) |
| System/E2E browser | +0,3 | |
| Multi-tenant (termasuk uji isolasi) | +0,2 | F7 |
| Tampilan khusus mobile atau perangkat tertentu | +0,2 | |
| Data besar atau banyak pengguna bersamaan (uji performa) | +0,2 | |
| Pihak ketiga dua arah (koordinasi, uji bersama) | +0,25 | |
| Pihak ketiga satu arah (riset mandiri) | +0,5 | |

| Buffer (pilih satu per fitur) | Nilai |
|---|---|
| Sudah pernah dikerjakan | 10% |
| Sebagian baru | 25% |
| Belum pernah, pihak ketiga satu arah, atau kebutuhan kabur | 40% |

Desain layar tidak masuk pengali: layar yang mengikuti pola design system 0 poin, layar dengan desain khusus
+3 poin per layar.

## Poin per proyek
Dihitung setelah total poin fitur (**F**, sudah termasuk pengali dan buffer). Nilai sementara.

| Item | Rumus poin |
|---|---|
| Discovery | 5 + 3 per peran pengguna |
| Riset lapangan | 8 per kunjungan |
| Brief | 5 |
| PRD | 8 |
| FSD | 1,5 per menu |
| Design system | S 3, M 8, L 30 |
| Setup proyek (E5) | 6 |
| Komunikasi dan demo | 10% x F |
| UAT, perbaikan, dan regresi | 10% x F, minimal 8 |
| Pengguna kurang akrab dengan aplikasi | tambah 5% x F |
| Deploy pertama (E6) | 8 |
| Data awal | 3 |
| Pelatihan | 5 per peran yang dilatih |
| Panduan pengguna | 1 per menu |

Impor data lama memakai E4. Item yang tidak berlaku tidak dihitung.

## Contoh
Aplikasi stok kecil, 2 peran, 10 menu, tanpa pihak ketiga.

| Fitur | Hitungan | Poin |
|---|---|---|
| Login (A1), E2E | 4 x 1,3 x 1,1 | 5,5 |
| Role dan permission (A5) | 13 x 1,1 | 14,5 |
| 3 CRUD dasar (B1) | 3 x 5,5 x 1,1 | 18 |
| 2 CRUD berelasi (B2) | 2 x 8,5 x 1,1 | 18,5 |
| Transaksi stok (C2), E2E, sebagian baru | 24 x 1,3 x 1,25 | 39 |
| Laporan (D1) | 5 x 1,1 | 5,5 |
| **F** | | **101** |

| Per proyek | Poin |
|---|---|
| Discovery (2 peran) | 11 |
| Brief, PRD, FSD (10 menu) | 28 |
| Design system S | 3 |
| Setup, deploy, data awal | 17 |
| Komunikasi 10%, UAT 10% | 20 |
| Pelatihan 2 peran | 10 |
| **Jumlah** | **89** |

**Total proyek: 190 poin.** Waktu tunggu dicatat terpisah.

## Poin per proyek
Dihitung setelah total poin fitur (**F**, sudah termasuk pengali dan buffer). Nilai sementara.

| Item | Rumus poin |
|---|---|
| Discovery | 5 + 3 per peran pengguna |
| Riset lapangan | 8 per kunjungan |
| Brief | 5 |
| PRD | 8 |
| FSD | 1,5 per menu |
| Design system | S 3, M 8, L 30 |
| Setup proyek (E5) | 6 |
| Komunikasi dan demo | 10% x F |
| UAT, perbaikan, dan regresi | 10% x F, minimal 8 |
| Pengguna kurang akrab dengan aplikasi | tambah 5% x F |
| Deploy pertama (E6) | 8 |
| Data awal | 3 |
| Pelatihan | 5 per peran yang dilatih |
| Panduan pengguna | 1 per menu |

Impor data lama memakai E4. Item yang tidak berlaku tidak dihitung.
