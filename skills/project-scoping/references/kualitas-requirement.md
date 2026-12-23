# Kualitas requirement

## Bentuk kalimat

`<Aktor atau sistem> <dapat / harus / tidak boleh> <aksi> <objek>, <kondisi atau hasil yang bisa diperiksa>.`

| Lemah | Kuat |
|---|---|
| Stok harus akurat | Stok produk tidak boleh menjadi negatif lewat input, koreksi, atau penghapusan; penghapusan yang membuat stok minus ditolak. |
| Pencarian bagus | Daftar produk dapat dicari berdasarkan nama, difilter kategori dan status, diurutkan per kolom, dan dipaginasi. |
| Aman | Login API dibatasi 5 percobaan per menit; token mobile berlaku 30 hari. |
| Mudah dipakai | (bukan requirement: pindahkan ke desain, atau beri ukuran yang bisa diuji) |

## Tes kelayakan

Requirement lolos bila semua "ya":
1. Bisa dinyatakan lulus atau gagal oleh orang lain tanpa bertanya ke penulis?
2. Menyebut hasil yang terlihat (pesan, angka, status, penolakan), bukan niat?
3. Satu keluarga ID (lihat keluarga-id.md) dan satu fitur kohesif? Daftar "cari, filter, urut" boleh satu baris. Kalau kegagalan satu klausa menyembunyikan klausa lain, atau prioritasnya beda, pecah jadi dua.
4. Tidak bergantung pada keputusan yang belum diambil? Kalau bergantung, tulis `(OQ-nn)` dan jangan mengarang angkanya.
5. Tidak menyebut cara implementasi (nama kelas, tabel) kecuali memang bagian kontrak (route, nama permission, endpoint).

## Prioritas

Sama dengan RTM:

| Prioritas | Untuk |
|---|---|
| Critical | Stok, saldo, transaksi, keamanan, isolasi data |
| High | Validasi dan aturan bisnis, perhitungan, efek antar menu |
| Medium | Master data, daftar dan filter |
| Low | Tampilan |

Prioritas adalah penilaian penulis; pengguna boleh mengubahnya. Tanyakan bila ragu antara dua tingkat, jangan
menaikkan semuanya ke Critical.

## Yang sering terlewat

Telusuri tiap menu dengan daftar ini sebelum menyatakan selesai:
- **Hak akses:** siapa boleh membuka, siapa boleh tiap aksi, apa yang terjadi bila tidak boleh (403, redirect, menu tersembunyi saja?). Menu yang hanya disembunyikan tanpa pengecekan di server bukan perlindungan.
- **Isolasi data:** akses lewat URL atau ID langsung ke data penyewa lain.
- **Validasi:** wajib, unik (saat tambah saja atau juga ubah), batas minimal dan maksimal, nilai nol, format.
- **Hapus dan ubah:** kapan ditolak (sudah dipakai transaksi, punya turunan), apa efeknya ke data turunan.
- **Angka:** stok minus, pembagian nol, pembulatan, satuan.
- **Tanggal:** filter rentang termasuk hari akhir, data yang sama di tanggal yang sama.
- **Efek antar menu:** menu mana yang berubah bila data ini berubah, dan sebaliknya; yang sengaja tidak terhubung ditulis juga.
- **Export dan laporan:** mengikuti filter aktif atau tidak.
- **Proses latar:** pengingat, antrean, jadwal; kapan tidak dikirim.

## Catatan di sel requirement

| Catatan | Arti |
|---|---|
| `Disengaja (OQ-nn)` | Perilaku yang tampak janggal tetapi diputuskan pemilik produk |
| `Belum ditentukan (OQ-nn)` | Menunggu keputusan; requirement belum final |
| `Sudah diperbaiki, sebelumnya dugaan bug: ...` | As-built: ada dugaan bug yang sudah diperbaiki dan lolos test otomatis; verifikasi manual belum tentu ada |
| `Dugaan bug: ...` | As-built: kode tampak salah, belum direproduksi |

## Open Question (OQ)

Satu baris per masalah: ID, Kategori, Pertanyaan / Gap, Tindak lanjut, Prioritas. Kategori yang dipakai:
Keputusan produk, Keputusan otorisasi, Dugaan bug, Dugaan keamanan, Dugaan integritas stok, Konsistensi
dokumen, Requirement non-fungsional, Gap cakupan. Penulis mengusulkan Tindak lanjut; keputusan ada pada pengguna
atau pemilik produk.
