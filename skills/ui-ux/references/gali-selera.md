# Menggali Selera Visual

Dipakai bila profil Selaras tidak cukup: FND-30 memilih branding pemilik, pengguna bilang tampilannya belum pas, atau minta gaya baru tetapi sulit menjelaskannya. Di luar itu lewati dan pakai Selaras.

Sasaran: satu profil gaya (format-desain-sistem.md) dalam sekitar 30 menit.

## 1. Titik awal
Baca FND-30 sampai FND-33, logo, dan warna yang sudah ada. Yang sudah terjawab tidak ditanyakan lagi. Minta 1-2 aplikasi atau situs yang disukai dan 1 yang tidak, lalu tanyakan bagian mana persisnya (warna, huruf, jarak, sudut).

Tanpa acuan: tampilkan 3 arah awal (mis. tenang, padat, ramah) pada layar perbandingan (langkah 3), HTML yang sama dengan set token berbeda dan hue yang sama. Pengguna memilih satu sebagai titik awal, lalu lanjut ke langkah 2.

## 2. Pasangan kata
Pengguna memilih satu sisi atau "bebas" untuk tiap pasangan:

| Atribut | Sisi A | Sisi B | Token |
|---|---|---|---|
| Suasana | tenang | berenergi | tidak ada: hanya untuk menyusun nilai awal, tidak di-A/B |
| Kepadatan | rapat, banyak data | lega | `--space-unit` |
| Bentuk | tegas, bersudut | lembut, membulat | `--radius-*` |
| Kedalaman | datar, berbingkai | berbayang | `--shadow-*` |
| Huruf | netral | berkarakter | `--font-sans` |
| Warna | hemat, satu aksen | kaya | jumlah peran berwarna |

Gerak dan ikon mengikuti bawaan.

## 3. Perbandingan A/B
- Pakai satu layar nyata proyek (biasanya daftar data) dengan data contoh yang sama, dibuat sebagai halaman HTML yang bisa dibuka di browser, disimpan di `docs/selera/perbandingan.html` proyek.
- Tetapkan warna dasar (hue) lebih dulu: ambil dari logo atau warna yang sudah ada; bila tidak ada, tawarkan 3 hue pada layar yang sama.
- Tiap putaran hanya **satu atribut** yang berbeda, lewat variabel token. Kalau banyak yang berbeda, alasan pilihannya tidak bisa diketahui.
- Cukup 3-5 putaran, untuk atribut yang di langkah 2 dijawab "bebas" atau berlawanan dengan acuan di langkah 1.
- Beri rekomendasi di tiap putaran beserta alasannya. Pilihan yang merusak kontras atau keterbacaan dikatakan terus terang.

## 4. Kunci
Tampilkan layar gabungan semua pilihan. Periksa kontras teks/latar (WCAG AA), dan bila FND-31 = Ya juga mode gelapnya; perbaiki yang tidak lolos, lalu minta persetujuan.

Bila setelah 5 putaran perbandingan (termasuk perbaikan atas layar gabungan) belum disetujui, berhenti: kunci versi terbaik yang lolos pemeriksaan dan catat keberatan yang tersisa sebagai OQ.

Catat di `docs/selera-visual.md` proyek: profil (format-desain-sistem.md), disukai, dihindari, dan alasannya. Lalu tulis ke file token. Perubahan berikutnya mengubah catatan itu, tidak mengulang dari awal.

## Metode yang tidak dipakai
| Metode | Alasan |
|---|---|
| Mood board | mengumpulkan gambar lama, dan sulit diterjemahkan ke token |
| Style tile untuk beberapa arah penuh, sebagai metode utama | banyak atribut berubah sekaligus, sehingga alasan pilihan tidak diketahui; hanya cadangan saat tanpa acuan (langkah 1) |
| Uji preferensi atau desirability dengan pengguna akhir | butuh responden; berlebihan untuk aplikasi admin |
