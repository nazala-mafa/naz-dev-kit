# Menggali Selera Visual

Dipakai bila profil Selaras tidak cukup: FND-30 memilih branding pemilik, pengguna bilang tampilannya belum pas, atau minta gaya baru tetapi sulit menjelaskannya. Di luar itu lewati dan pakai Selaras.

Sasaran: satu profil gaya (format-desain-sistem.md) dalam sekitar 30 menit.

## 1. Titik awal
Baca FND-30 sampai FND-33, logo, dan warna yang sudah ada. Yang sudah terjawab tidak ditanyakan lagi. Minta 1-2 aplikasi atau situs yang disukai dan 1 yang tidak, lalu tanyakan bagian mana persisnya (warna, huruf, jarak, sudut).

## 2. Pasangan kata
Pengguna memilih satu sisi atau "bebas" untuk tiap pasangan:

| Atribut | Sisi A | Sisi B |
|---|---|---|
| Suasana | tenang | berenergi |
| Kepadatan | rapat, banyak data | lega |
| Bentuk | tegas, bersudut | lembut, membulat |
| Kedalaman | datar, berbingkai | berbayang |
| Huruf | netral | berkarakter |
| Warna | hemat, satu aksen | kaya |

## 3. Perbandingan A/B
- Pakai satu layar nyata proyek (biasanya daftar data) dengan data contoh yang sama, dibuat sebagai halaman HTML yang bisa dibuka di browser.
- Tiap putaran hanya **satu atribut** yang berbeda, lewat variabel token. Kalau banyak yang berbeda, alasan pilihannya tidak bisa diketahui.
- Cukup 3-5 putaran, untuk atribut yang di langkah 2 dijawab "bebas" atau berlawanan dengan acuan di langkah 1.
- Beri rekomendasi di tiap putaran beserta alasannya. Pilihan yang merusak kontras atau keterbacaan dikatakan terus terang.

## 4. Kunci
Tampilkan layar gabungan semua pilihan dan minta persetujuan. Catat di `docs/selera-visual.md` proyek: profil (format-desain-sistem.md), disukai, dihindari, dan alasannya. Lalu tulis ke file token. Perubahan berikutnya mengubah catatan itu, tidak mengulang dari awal.

## Metode yang tidak dipakai
| Metode | Alasan |
|---|---|
| Mood board | mengumpulkan gambar lama, dan sulit diterjemahkan ke token |
| Style tile untuk beberapa arah penuh | mahal disiapkan, dan banyak atribut berubah sekaligus |
| Uji preferensi atau desirability dengan pengguna akhir | butuh responden; berlebihan untuk aplikasi admin |
