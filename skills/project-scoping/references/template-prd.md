# Template PRD

Tulis ke `docs/prd.md`. Pembaca: pemilik produk dan manajemen. Tanpa istilah teknis, tanpa nama route.
Sertakan baris versi di bawah judul: `Versi x.y, <tanggal>. Status: draf untuk ditinjau | disetujui.`

```markdown
**PRD <nama aplikasi> (<kepanjangan>)**

Product Requirements Document. Versi 1.0, <tanggal>. Status: draf untuk ditinjau.

# 1. Ringkasan
<Tiga sampai empat kalimat: aplikasi apa, untuk siapa, fokus versi ini, kondisi saat ini.>

# 2. Latar Belakang dan Masalah
- <Masalah nyata yang dialami pengguna, satu per butir, dalam bahasa bisnis>

# 3. Tujuan dan Metrik Keberhasilan
Angka target di bawah adalah usulan yang perlu disetujui pemilik produk.

| Tujuan | Metrik |
|---|---|
| <hasil yang diinginkan> | <angka atau kondisi yang bisa diperiksa> |

# 4. Pengguna
| Persona | Kebutuhan utama |
|---|---|
| <peran> | <apa yang dilakukan dan butuh dari aplikasi> |

<Catatan bila role dan hak akses dibuat sendiri oleh admin, bukan tetap.>

# 5. Ruang Lingkup
## 5.1 Fitur per modul
### <Modul>
- <fitur>
## 5.2 Di luar lingkup versi ini
- <yang tidak dikerjakan, dan alasannya bila bukan hal jelas>

# 6. Alur Bisnis Utama
1. <Alur ringkas per modul: dari awal sampai hasil>

# 7. Aturan Produk
- <Aturan yang tidak boleh dilanggar: isolasi data, stok tidak minus, hak akses, bahasa UI>

# 8. Kebutuhan Non-Fungsional
- <Keamanan, integritas data, operasional, performa, browser, backup. Yang belum ditetapkan: tulis belum ditetapkan + OQ-nn>

# 9. Risiko dan Keputusan Terbuka
## 9.1 Risiko dan hal menunggu verifikasi
- <...>
## 9.2 Keputusan pemilik produk
- <Keputusan yang sudah diambil, dengan rujukan OQ-nn>

# 10. Rencana Rilis
Urutan yang diusulkan, tanpa tanggal bila belum disepakati:
1. <tahap>

# 11. Referensi
- Brief, FSD, RTM (tautan)
```

## Catatan mengisi

- **Metrik** harus bisa diperiksa: angka, atau kondisi ya/tidak ("100% jadwal punya status"). Metrik tanpa cara memeriksa dibuang atau diubah.
- **Aturan produk** adalah sumber requirement berprioritas Critical dan High di FSD. Tiap aturan harus muncul sebagai requirement.
- **Di luar lingkup** wajib ada. Daftar kosong berarti scope belum dipikirkan.
- **Keputusan terbuka** yang menunggu pemilik produk ditulis sebagai OQ, bukan dibiarkan jadi asumsi diam-diam.
- Satu PRD per produk atau per modul besar (modul yang punya PRD sendiri disebut di Di luar lingkup beserta lokasi filenya).
