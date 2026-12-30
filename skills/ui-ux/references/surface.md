# Surface

Dipakai hanya bila aplikasi punya lebih dari satu surface (FND-08; tabelnya di FSD 2.1). Aplikasi satu surface tidak memakai berkas ini. Belum diuji di proyek nyata.

| Surface | Pengguna | Navigasi | Perangkat utama | Perlu dirancang |
|---|---|---|---|---|
| Publik (landing, halaman publik) | Pengunjung anonim | Header dan footer, sedikit tautan, satu ajakan utama | Mobile dulu | State tanpa login, jalan ke masuk atau daftar, halaman tidak ditemukan, judul dan deskripsi halaman |
| Frontend (pengguna biasa) | Pengguna yang login | Ringkas, berpusat pada tugas; bar bawah atau header di ponsel | Sesuai FSD, umumnya mobile dulu | State kosong pertama kali, sesi habis |
| Panel tenant | Admin tenant | Sidebar per modul | Desktop dulu | Nama tenant aktif selalu terlihat; pemilih tenant bila pengguna anggota beberapa tenant |
| Panel platform | Admin platform | Sidebar, menu terpisah dari panel tenant | Desktop dulu | Penanda jelas bahwa ini panel platform; tenant yang sedang ditindak disebut di layar dan di konfirmasi |

FND-15 (perangkat utama) mengalahkan kolom perangkat.

## Aturan
- **Layout terpisah per surface** (mis. route group atau layout sendiri). Token warna dan komponen dasar tetap satu design system.
- **Menu satu surface tidak muncul di surface lain**, termasuk dalam keadaan disabled. Menyembunyikan bukan pengaman: penolakan tetap di server.
- **Alur antar surface digambar** sebelum visual: daftar → masuk → frontend, undangan admin tenant, penolakan bila salah surface.
- **Ganti tenant** mengganti seluruh isi layar; filter, pilihan, dan isian dari tenant sebelumnya dibuang.
- Standar Selaras ditujukan untuk panel. Untuk publik dan frontend, pakai tokennya tetapi jangan memaksakan sidebar, tabel lebar, atau form dua panel.
