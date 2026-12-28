# Template Proposal

Proposal penawaran jasa pembuatan aplikasi. Tulis ke `docs/proposal.md`. Pembacanya pemilik usaha yang tidak
paham IT. Setelah membaca, ia harus tahu: dapat apa, bayar berapa, dan kapan selesai.

## Data

Kumpulkan dari `docs/brief.md`, dokumen proyek lain, dan jawaban pengguna. Brief hanya salah satu sumber; harga,
ketentuan, dan profil penyusun umumnya hanya diketahui pengguna.

- Klien dan nama usaha
- Bidang usaha
- Tanggal ngobrol dengan klien
- Masalah sekarang (pakai kata-kata klien)
- Angka awal (mis. lama membuat laporan, selisih stok)
- Hasil yang diinginkan
- Bagian aplikasi atau fitur
- Jenis aplikasi (web, Android, lainnya)
- Yang tidak termasuk
- Durasi dan jadwal per tahap
- Biaya per bagian dan total
- Pajak (sudah atau belum termasuk)
- Termin pembayaran. Bawaan, bisa diubah pengguna: 30% saat tanda tangan kontrak, 40% saat uji coba akhir disetujui, 30% saat serah terima
- Biaya rutin dan siapa yang menanggung
- Jumlah pelatihan
- Batas perubahan tampilan
- Batas waktu klien menjawab pertanyaan
- Lama garansi
- Kode aplikasi (diserahkan atau hak pakai)
- Ketentuan pembatalan
- Tanggal penawaran dan masa berlaku
- Profil penyusun, proyek relevan, dan kontak

## Susunan

```markdown
# Proposal Pembuatan <nama aplikasi>

Untuk: <nama klien>, <nama usaha> (<bidang usaha>)
Dari: <nama penyusun>
Tanggal penawaran: <tanggal>. Berlaku sampai: <tanggal>.

## Ringkasan
| | |
|---|---|
| Yang Bapak/Ibu dapat | <hasil, satu atau dua kalimat> |
| Waktu pengerjaan | <durasi dan perkiraan tanggal selesai> |
| Biaya | <total, sudah atau belum termasuk pajak> |
| Pembayaran | <termin> |
| Garansi | <lama garansi> |

## 1. Masalah yang ingin diselesaikan
<Masalah dengan kata-kata klien dan angka awalnya, dari obrolan tanggal <tanggal>.>

## 2. Hasil yang dituju
| Sekarang | Setelah memakai aplikasi (target) |
|---|---|
| <keadaan dan angka awal> | <keadaan yang dituju> |

## 3. Yang kami kerjakan
<Jenis aplikasi dan cara membukanya, dalam bahasa sehari-hari.>

| Bagian | Kegunaannya bagi usaha Bapak/Ibu |
|---|---|
| <nama bagian> | <apa yang jadi lebih mudah atau bisa dipantau> |

## 4. Yang tidak termasuk
- <yang tidak dikerjakan dalam penawaran ini>

## 5. Jadwal
| Tahap | Isi | Yang Bapak/Ibu terima | Waktu |
|---|---|---|---|
| 1. <nama> | <bagian> | <hasil yang bisa dilihat atau dicoba> | <durasi dan tanggal> |

## 6. Biaya dan pembayaran
| Bagian | Biaya |
|---|---|
| <nama bagian> | <biaya> |
| **Total** | <total> |

Pajak: <sudah atau belum termasuk>.

| Termin | Saat dibayar | Persentase | Jumlah |
|---|---|---|---|
| 1 | Tanda tangan kontrak | 30% | <jumlah> |
| 2 | Uji coba akhir disetujui | 40% | <jumlah> |
| 3 | Serah terima | 30% | <jumlah> |

Biaya rutin: <jenis, perkiraan biaya, dan siapa yang menanggung>.

## 7. Yang kami butuhkan dari Bapak/Ibu
- <data, berkas contoh, orang yang bisa ditanya, orang yang ikut uji coba>
- Jawaban atas pertanyaan kami paling lambat <batas waktu>. Jika terlambat, jadwal ikut bergeser.

## 8. Garansi dan ketentuan
- Garansi: <lama dan cakupan>
- Pelatihan: <jumlah>
- Perubahan tampilan: <batas>
- Kode aplikasi: <diserahkan atau hak pakai, dijelaskan dalam satu kalimat>
- Pembatalan: <ketentuan>

## 9. Tentang kami
<Profil, proyek relevan, dan kontak.>

## 10. Langkah berikutnya dan tanda tangan
1. <langkah, mis. menyampaikan pertanyaan, tanda tangan kontrak, membayar termin pertama>

| Disetujui, Bapak/Ibu | Kami |
|---|---|
| <br><br>Nama:<br>Tanggal: | <br><br>Nama:<br>Tanggal: |
```

## Gaya penulisan

Ikuti **pedoman-penulisan.md** (proposal dibaca klien, jadi memakai sapaan). Tambahan khusus proposal:

- Ganti istilah teknis dengan kata sehari-hari, mis. "UAT" menjadi "uji coba oleh tim Bapak/Ibu". Tidak ada nama stack, ID requirement, atau poin estimasi.
- Jelaskan kegunaan setiap fitur bagi usaha klien.
- Panjang 2-3 halaman. Jangan menghapus syarat, biaya, atau batasan demi memendekkan.

## Aturan data

- Jangan mengarang angka, fitur, janji, testimoni, atau pengalaman. Biaya tidak diturunkan dari poin estimasi atau tarif pasar.
- Data yang kosong ditulis `[PERLU DIISI: nama data]`, di tempat data itu seharusnya muncul.
- Hasil yang belum terbukti ditulis sebagai target, bukan janji.
- Periksa sebelum menyerahkan: rincian biaya sama dengan total, termin berjumlah 100%, jadwal sesuai durasi. Kalau tidak cocok, beri tahu pengguna dan jangan ubah angkanya sendiri.
- Sumber yang saling bertentangan (mis. daftar fitur di brief berbeda dengan jawaban pengguna) juga dilaporkan, tidak dipilih diam-diam.

## Keluaran

1. `docs/proposal.md`: hanya proposalnya.
2. Di luar proposal (di jawaban ke pengguna): daftar data yang masih kosong dan yang tidak cocok. Proposal belum siap dikirim selama daftar itu belum kosong.
