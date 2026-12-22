# Pedoman Estimasi

Estimasi dinyatakan dalam **effort point (poin)**, bukan jam atau hari. Poin mengukur besar pekerjaan relatif
terhadap CRUD acuan; konversi ke waktu atau harga dilakukan terpisah.

Estimasi punya tiga lapis: **per proyek**, **per fitur**, dan **pemicu tambahan**. Isi hanya yang berlaku,
jangan memaksakan semua aktivitas ke semua item.

## 1. Per proyek (dihitung sekali)

| Item | Isinya |
|---|---|
| Discovery dan riset lapangan | siapa end user dan seakrab apa dengan aplikasi (desain, pelatihan, putaran revisi), perangkat dan koneksi, cara kerja sekarang (kertas, Excel, WA: impor dan transisi), kunjungan dan perjalanan |
| Dokumen | brief, PRD, FSD |
| Design system | lihat tabel di bawah; terpisah dari desain layar |
| UAT | termasuk perbaikan sesudahnya dan uji regresi |
| Rilis | server, konfigurasi produksi, data awal, dokumentasi dan pelatihan |

| Design system | Pekerjaan | Ukuran |
|---|---|---|
| Profil yang sudah ada (mis. Selaras) | pasang token dan komponen, cek halaman Desain Sistem | S |
| Profil baru, komponen sama | palet, font, radius, kepadatan, mode gelap, cek kontras | M |
| Komponen dari nol atau stack lain | token, komponen dasar, katalog | L |

Komponen baru di luar katalog dihitung di fitur yang memintanya. Pengaturan > Tampilan (font, palet,
kepadatan) dihitung sebagai fitur sendiri, bukan bagian gratis dari design system.

## 2. Per fitur: daftar periksa aktivitas

| Aktivitas | Isinya | Berlaku bila |
|---|---|---|
| Analisa | alur, aturan bisnis, kasus tepi, hak akses | selalu |
| Komunikasi | klarifikasi, demo, tindak lanjut jawaban | selalu |
| Riset | dokumentasi, sandbox, bukti konsep | ada hal yang belum pernah dikerjakan |
| Desain | layar, state kosong dan error | ada tampilan |
| Implementasi | migrasi, backend, frontend | selalu |
| Uji | test, uji manual, perbaikan bug | selalu |
| Rilis | konfigurasi khusus fitur, data awal | sesuai kebutuhan |

### Jenis uji
Istilah level mengikuti `project-sqa`.

| Jenis uji | Berlaku bila |
|---|---|
| Unit/Feature (validasi, hak akses, aturan bisnis) | selalu |
| API (kontrak respons) | ada mobile atau endpoint JSON |
| System/E2E browser | alur kritis (usulan: uang, stok, login) atau interaksi JavaScript |
| Alur lintas menu (WF) | fitur bagian dari alur, mis. order, bayar, stok |
| Integrasi (sandbox, gagal, timeout, callback ganda) | ada pihak ketiga |
| Isolasi tenant | multi-tenant |
| Perangkat dan browser | end user mobile atau perangkat tertentu |
| Performa | data besar atau banyak pengguna bersamaan |
| Impor dan migrasi data | ada data lama |

## 3. Pemicu tambahan: pihak ketiga

- **Dua arah** (ada PIC atau support): tambah koordinasi, rapat, uji bersama.
- **Satu arah** (hanya dokumentasi): tambah riset mandiri dan coba-coba, risiko lebih tinggi.

Periksa keduanya:
- **Syarat dan ketentuan:** dokumen legal, jenis badan usaha yang diterima, biaya, batas pemakaian.
- **Akses:** ada sandbox atau tidak, proses verifikasi produksi.
- **Teknis:** autentikasi, callback/webhook, penanganan gagal, rekonsiliasi.
- **Pengurus:** Naz atau klien; tulis sebagai asumsi di brief.

## Aturan

- **Poin dipisah dari waktu tunggu** (verifikasi akun, jawaban klien). Waktu tunggu masuk jadwal, bukan poin.
- **Riset yang belum jelas diberi batas poin** ("maksimal 8 poin"); implementasinya diestimasi setelah riset selesai.
- Usulan, belum diputuskan Naz: discovery ditagih terpisah sebelum harga final; klien hanya melihat total per fitur, rincian aktivitas internal.

## Metode hitung

### Acuan poin
CRUD dasar: satu entitas, field hanya `varchar` (usulan: sampai 5), dengan validasi unik.

| Operasi | Poin |
|---|---|
| Create | 1 |
| Read list, dengan sort dan filter dasar | 2 |
| Read detail | 1 |
| Update | 1 |
| Delete | 0,5 |

Sudah termasuk validasi, hak akses dasar, Feature test, dan tinjauan. Belum termasuk desain khusus, E2E, riset,
dan komunikasi. Jenis pekerjaan lain diberi poin relatif terhadap acuan ini; entitas yang hanya butuh sebagian
operasi dihitung per operasi.

### Per fitur
`poin fitur = (poin dasar x (1 + jumlah tambahan) + poin desain khusus) x (1 + buffer)`

- Tambahan **dijumlahkan**, tidak dikalikan berantai. Bulatkan hasil ke 0,5.
- Pemicu tambahan: field banyak, hak akses per data, perhitungan uang atau stok, System/E2E, multi-tenant,
  mobile atau perangkat tertentu, performa, pihak ketiga dua arah atau satu arah.
- Jangan hitung tambahan yang sudah termasuk di poin dasar (mis. perhitungan uang pada transaksi stok).
- Buffer satu per fitur, menurut ketidakpastian: sudah pernah dikerjakan; sebagian baru; atau belum pernah,
  pihak ketiga satu arah, atau kebutuhan kabur.
- Desain layar yang mengikuti pola design system tidak menambah poin; desain khusus dihitung per layar.

### Per proyek
`total = F + poin proyek`, dengan **F** = jumlah semua poin fitur.

Tiap item proyek dihitung dari pemicunya: per peran (discovery, pelatihan), per kunjungan (riset lapangan),
per menu (FSD, panduan), persentase dari F (komunikasi, UAT), atau tetap (brief, PRD, design system, setup,
deploy, data awal). Item yang tidak berlaku tidak dihitung.

## Nilai dan Google Sheet
Nilai bawaan (poin per jenis pekerjaan, tambahan, buffer, rumus proyek) ada di `estimasi-nilai-awal.md`; itu
sumbernya, sehingga estimasi bisa dihitung tanpa apa pun di luar plugin. Google Sheet hanya alat hitung yang
diisi dari nilai tersebut, tempat angka dicoba dan disetel. Skill tidak mensyaratkan sheet; angka yang sudah
mantap disalin balik ke plugin.

## Kalibrasi
- Catat per fitur: kode, poin, waktu Naz (brief, tinjau, uji, perbaikan), jumlah putaran perbaikan. Waktu mesin tidak dicatat.
- Setelah 3–5 contoh per jenis, pakai mediannya untuk menyetel nilai. Bila model atau alur kerja berubah,
  catatan terbaru menggantikan yang lama.
