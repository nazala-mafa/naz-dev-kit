# Pedoman Penulisan Dokumen

Berlaku untuk dokumen yang dibaca manusia: brief, proposal, PRD, bagian naratif FSD, fondasi, dan UAT. Tujuannya
mudah dipahami orang awam tanpa kehilangan poin penting.

Sebelum menulis, pastikan empat hal: jenis dokumen, pembacanya, apa yang harus dipahami atau dilakukan pembaca,
dan sumber isinya.

## Pembaca dan sapaan

| Dokumen | Sapaan |
|---|---|
| Dibaca klien: brief, proposal, UAT | Sebut pembaca "Bapak/Ibu" dan penulis "kami" |
| PRD | Tanpa sapaan. Pakai "Bapak/Ibu" dan "kami" bila diserahkan ke klien |
| Internal atau teknis: FSD, fondasi | Tanpa sapaan. Aturan kalimat, kata, dan susunan tetap berlaku |

## Yang tidak diubah pedoman ini

- Format tabel requirement FSD dan format RTM.
- Kalimat requirement: bentuknya mengikuti **kualitas-requirement.md**, dan yang sudah ber-ID diubah hanya lewat `revisi`.
- Judul, tabel, dan isian yang sudah ditetapkan template masing-masing.

## Nada

Sopan, tenang, dan langsung, seperti menjelaskan ke pemilik usaha sambil duduk bersama. Jangan menggurui atau
terdengar seperti iklan.

## Kalimat

- Satu kalimat berisi satu maksud, usahakan di bawah 20 kata.
- Tulis kesimpulan atau hal terpenting lebih dulu, lalu penjelasannya.
- Utamakan kalimat aktif dan sebutkan siapa melakukan apa.
- Hapus pembuka basa-basi, pengulangan, dan kata yang tidak menambah arti.
- Kalimat tetap lengkap dan enak dibaca, bukan potongan kata.

## Pilihan kata

- Pakai kata sehari-hari. Istilah teknis yang harus dipakai dijelaskan saat pertama muncul.
- Pakai satu istilah yang sama untuk satu hal.
- Pakai angka, tanggal, dan contoh nyata, bukan "cepat", "segera", "terbaik", atau "inovatif".

## Susunan

- Satu paragraf membahas satu hal, maksimal 3-4 kalimat.
- Judul bagian langsung menyebut isinya.
- Pakai daftar untuk langkah atau hal sejenis, dan tabel untuk perbandingan, biaya, atau jadwal. Selebihnya paragraf.

## Yang tidak boleh berubah saat menulis ulang

- Pertahankan semua angka, tanggal, syarat, batasan, biaya, dan risiko.
- Jangan menambah fakta atau janji yang tidak ada di sumber.
- Untuk kontrak, jangan mengubah makna hukum. Tandai kalimat yang perlu diperiksa ahli hukum.
- Yang kurang jelas ditulis `[PERLU DIPERJELAS: ...]`, tidak ditebak. Di PRD, FSD, dan fondasi, pertanyaan terbuka tetap dicatat sebagai `OQ-nn`.

## Contoh

| Sebelum | Sesudah |
|---|---|
| Dalam rangka meningkatkan efisiensi operasional, kami akan melakukan implementasi sistem inventory yang terintegrasi. | Kami membuat aplikasi pencatat stok. Setiap barang terjual, jumlah stok berkurang otomatis. |
| Revisi dapat dilakukan sesuai dengan ketentuan yang berlaku. | Bapak/Ibu dapat meminta perubahan tampilan maksimal 2 kali sebelum pembuatan dimulai. |

Angka dan rincian pada contoh hanya ilustrasi. Jangan dipakai di dokumen.

## Periksa sebelum selesai

1. Apakah orang yang tidak paham IT bisa mengerti dalam sekali baca? (Dokumen teknis: pembaca yang dituju.)
2. Apakah semua poin penting dari sumber masih ada?
3. Adakah kalimat yang bisa dihapus tanpa mengurangi arti?

Setelah dokumen diserahkan, sebutkan di luar dokumen bagian yang perlu diperjelas, bila ada.
