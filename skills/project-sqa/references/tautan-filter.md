# Tautan filter dan tautan lompat

Berlaku untuk Feature Tracker dan RTM. Pewarnaan sel ada di **dropdown.md**.

## Aturan

- Saringan memakai filter view (tampilan filter), bukan filter biasa, supaya tidak mengubah tampilan pengguna lain.
- Tiap tab yang punya filter view tersaring juga punya satu filter view tanpa saringan bernama `Semua`, dan sel `✕ Hapus filter` di baris 1, di kanan kolom terakhir, yang menuju ke sana. Sel itu bukan kolom data.
- Tautan tidak mengubah nilai sel. Sel berumus tidak diberi tautan dan rumusnya tidak diganti, kecuali `Jumlah Fitur` di tracker.
- Tracker atau RTM yang sudah berisi tidak diubah tanpa diminta. Filter view bernama sama dipakai ulang; bila saringannya berbeda, tanyakan dulu.

## Feature Tracker

| Letak | Menuju |
|---|---|
| `Progress Halaman`, angka `Jumlah Fitur` | filter view di `Progress Fitur` bernama ID halaman, saringan `ID Halaman` mengandung ID itu (satu per halaman) |
| `Progress Fitur`, sel `✕ Hapus filter` | filter view `Semua` |
| `Progress Fitur`, `ID Halaman` | baris halaman itu di `Progress Halaman`; beberapa ID dalam satu sel: satu tautan per ID. `-` tanpa tautan |
| `Progress Fitur`, `REQ ID` | baris requirement di tab Requirements Inventory RTM; beberapa ID: satu tautan per ID |

## RTM

Filter view dibuat per Menu, bukan per requirement (bisa ratusan). Bila menunya terlalu banyak untuk dikelola, per Modul; tanyakan pengguna.

| Tab | Filter view dan saringan | Tautan pada |
|---|---|---|
| Requirements Inventory | per Menu: `Modul` sama dengan dan `Menu` sama dengan; ditambah `Semua` | sel `Menu` (per Modul: sel `Modul`) |
| Test Case Inventory | sama seperti di atas | sel `Menu` (per Modul: sel `Modul`) |

Lompatan per requirement memakai tautan rentang baris: tiap ID di `Linked Requirements` (Test Case Inventory) menuju barisnya di Requirements Inventory.

Tab RTM dan Coverage Summary tidak diberi tautan atau filter view.

## Memasang

Impor CSV tidak membawa filter view, dan alamat tautan baru diketahui setelah tab dan filter view ada. Urutannya: impor, buat filter view, baru pasang tautan. Skill memasangnya hanya bila konektor Google Sheets tersedia dan pengguna menyetujui; selain itu berikan langkah manual ini.

Bentuk alamat (`gid` = ID tab, `fvid` = ID filter view):

| Tujuan | Alamat |
|---|---|
| Filter view | `#gid=<gid>&fvid=<fvid>` |
| Baris | `#gid=<gid>&range=A<baris>` |
| Baris di spreadsheet lain | `<URL spreadsheet>#gid=<gid>&range=A<baris>` |

Rumus, hanya untuk dua sel ini (pemisah argumen: lihat **Pemisah argumen rumus** di feature-tracker.md):

```
=HYPERLINK("#gid=<gid>&fvid=<fvid halaman>";COUNTIF('Progress Fitur'!A:A;"*"&A2&"*"))
=HYPERLINK("#gid=<gid>&fvid=<fvid Semua>";"✕ Hapus filter")
```

Tautan lain dipasang sebagai tautan teks, supaya nilai sel tetap.

Manual:

1. Buka tab, Data > buat tampilan filter, beri nama, atur saringannya (`Semua`: tanpa saringan).
2. Selagi tampilan filter terbuka, salin `gid` dan `fvid` dari address bar.
3. Sel rumus: ketik rumus di atas. Tautan teks: pilih selnya (atau satu ID di dalam sel), Sisipkan > Link, tempel alamatnya.

Lewat API (`batchUpdate`): `addFilterView` (balasannya memuat `filterViewId`), lalu `updateCells` dengan `textFormat.link.uri`, atau `textFormatRuns` bila satu sel memuat beberapa tautan.

Tautan baris menunjuk nomor baris. Setelah baris disisipkan, dihapus, atau diurutkan, periksa dan pasang ulang yang meleset. Menu atau halaman baru butuh filter view dan tautannya sendiri.
