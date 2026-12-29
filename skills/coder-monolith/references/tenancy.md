# Tenancy: isolasi data antar tenant

Dipakai hanya bila FND-09 multi-tenant. Aplikasi satu pemilik data tidak memakai berkas ini.

**Belum diuji di proyek nyata.** Pola di sini dan di file stack disusun dari dokumentasi resmi. Jangan menganggap isolasi beres sebelum "Cara membuktikan" di bawah lulus di proyek itu; temuan dari proyek pertama dicatat lewat `/naz-dev-kit:catat`.

Penerapan per stack ada di bagian "Tenancy" pada file stack; berkas ini hanya prinsipnya.

## Strategi
- Bawaan: **satu database, kolom tenant** (mis. `organization_id`) di tiap tabel milik tenant.
- Satu database per tenant (FND-10): tidak ada panduan bawaan. Rancang per proyek (koneksi, migrasi semua tenant, backup, antrean, cache) dan catat di `docs/konvensi-proyek.md` sebelum coder pertama.

## Prinsip
- **Daftar dulu tabelnya**: milik tenant atau global. Tabel baru wajib masuk salah satu.
- **Tenant aktif ditentukan server** dari keanggotaan pengguna. ID tenant dari URL, subdomain, header, atau form hanya pilihan yang harus dicocokkan dengan keanggotaan; jangan dipercaya sebagai nilai.
- **Scope di satu lapisan**, dan gagal tertutup: tanpa tenant aktif hasilnya kosong atau ditolak, bukan semua data.
- **`tenant_id` diisi server** saat membuat data dan tidak bisa diubah lewat input.
- **Relasi tidak boleh menyeberang**: ID terkait dari input diperiksa milik tenant yang sama.
- **Unik per tenant**: constraint unik memuat kolom tenant (mis. nomor invoice unik per tenant).
- **Di luar request halaman ikut ber-scope**: job antrean, perintah terjadwal, cache (kunci memuat ID tenant), berkas (path per tenant, bucket atau disk privat), ekspor, impor, laporan, pencarian, notifikasi.

## Akses admin platform
Bawaan FND-11: **Tidak**. Admin platform mengelola tenant (daftar, aktivasi, tagihan) tanpa membaca isi data tenant, dan rute panel platform tidak melewati scope tenant untuk data milik tenant.

Bila proyek memilih impersonasi atau hanya-baca: belum ada panduannya. Rancang di proyek itu (siapa, batas waktu, jejak audit yang tidak bisa dihapus admin, penanda di layar), jadikan requirement AUTH di FSD, dan konfirmasi sebelum ditulis.

## Cara membuktikan
Siapkan dua tenant, A dan B, masing-masing punya pengguna dan data. Untuk tiap tabel milik tenant, sebagai pengguna A terhadap data B, semuanya harus gagal:

| Jalur | Harus |
|---|---|
| Daftar, pencarian, hitungan, dasbor | Data B tidak ikut |
| Detail, ubah, hapus dengan ID milik B | Ditolak; data B tetap utuh |
| Buat atau ubah dengan `tenant_id` B, atau menunjuk relasi milik B | Ditolak atau diabaikan; tidak ada baris di B |
| Ekspor, unduh berkas, URL berkas B | Ditolak |
| Job dan perintah terjadwal | Hanya menyentuh tenant yang dituju |
| Cache | Hasil B tidak pernah muncul untuk A |

- Pasangkan dengan kasus berhasil (A terhadap data A), supaya test tidak lulus hanya karena semuanya ditolak.
- Buktikan test-nya bisa gagal: matikan scope satu tabel sebentar, pastikan test merah, lalu kembalikan.
- Pengguna yang anggota dua tenant diuji juga: konteks A tidak menampilkan data B.
- Tanpa lewat UI: request HTTP atau API langsung. Jalankan di mesin basis data yang sama dengan produksi bila isolasinya bergantung pada database.
