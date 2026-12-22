# Pull request
Keluaran utama: **judul dan deskripsi PR**. Push dan pembuatan PR (`gh pr create`) hanya bila
diminta.

## Langkah

1. Baca seluruh riwayat branch terhadap branch dasar (`git log` dan `git diff <dasar>...HEAD`), bukan hanya commit terakhir.
2. Tentukan target branch dari instruksi Naz atau konvensi repo (SPMS: `dev`; deployment dari `master`). Tidak jelas: tanya.
3. Judul sama gayanya dengan judul commit (berkas commit-title.md), merangkum seluruh branch.
4. Isi deskripsi sesuai template. Jalankan test yang relevan sebelum menulis bagian "Cara menguji".

## Aturan

- Hasil uji ditulis apa adanya, termasuk yang gagal atau dilewati. Jangan menulis "sudah dites" tanpa perintah dan hasilnya.
- Sebut yang **belum** dikerjakan dan risikonya (migrasi, dampak data), jangan hanya yang selesai.
- Sebut ID terkait (REQ, OQ, WF, issue) supaya terlacak ke RTM dan FSD.
- Proyek ber-RTM: tambahkan versi kedua berisi OQ/TC yang ditutup dan yang masih parsial.
- Perubahan terlihat pengguna: tambahkan satu paragraf ringkas gaya changelog.
- Akhiri deskripsi dengan baris atribusi yang ditentukan harness, bila ada.
- PR yang memuat perubahan tidak berkaitan: sarankan dipecah.

---

```
Judul: tipe(scope): rangkuman seluruh branch

## Ringkasan
<apa yang berubah, dua sampai tiga kalimat>

## Alasan
<masalah atau requirement yang dijawab; ID: REQ-..., OQ-..., #issue>

## Perubahan
- <kelompok perubahan utama, bukan daftar berkas>

## Cara menguji
<perintah atau langkah>
Hasil: <apa adanya, termasuk yang gagal atau dilewati>

## Risiko dan yang belum
<migrasi, dampak data, hal di luar cakupan>

<baris atribusi dari harness, bila ada>
```

## Tambahan untuk proyek ber-RTM

```
## RTM / OQ
- Ditutup: OQ-27 (Covered), TC-GT-024 (Pass)
- Parsial: TC-GP-012, yang belum diuji: <bagian>
- Belum: <requirement yang menunggu keputusan>
```

## Tambahan untuk perubahan terlihat pengguna

```
## Catatan rilis
<satu paragraf, bahasa pengguna, tanpa istilah kode>
```
