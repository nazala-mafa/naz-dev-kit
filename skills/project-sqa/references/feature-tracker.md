# Template Feature Tracker (Daftar Fitur dan Progres)

Nama berkas: `Project Tracker - <proyek>` (spreadsheet). Tulis satu CSV per tab di `docs/tracker/`, bernama `Project Tracker - <proyek> - <tab>.csv`; pengguna mengimpornya.

RTM tetap sumber kebenaran. Tracker tidak menyalin isi requirement, hanya menunjuk lewat REQ ID. Tracker berbeda dengan RTM, FSD, atau aplikasi: laporkan, jangan mengubah RTM.

Sumber isian: RTM, `docs/fsd.md`, `docs/paket-kerja.md`, dan aplikasinya.

## Tab `Progress Fitur`

```csv
ID Halaman,Modul,Menu Group,Menu,Fitur,REQ ID,Status,Tanggal Selesai,Issue
PG-01,<modul>,<menu group>,<menu>,<fitur>,REQ-FUNC-001,Open,,#14
"PG-02, PG-03",<modul>,<menu group>,<menu>,<fitur>,"REQ-FUNC-002, REQ-VAL-001",Done,<YYYY-MM-DD>,#15
-,<modul>,<menu group>,<menu>,<fitur lintas halaman>,REQ-AUTH-001,Open,,
```

- Satu baris per fitur; urutan mengikuti sidebar aplikasi.
- ID Halaman menunjuk tab `Progress Halaman`, paling kiri. Beberapa halaman dipisah koma; fitur lintas halaman atau tanpa halaman: `-`.
- Modul, Menu Group, dan Menu diisi di setiap baris, tanpa sel gabungan. Menu tanpa group: `-`.
- REQ ID disalin dari RTM; lebih dari satu dipisah koma. Fitur tanpa requirement di RTM: kosongkan dan laporkan.
- Issue: nomor issue paket yang memuat REQ ID fitur itu, disalin dari `docs/paket-kerja.md`; lebih dari satu dipisah koma. Belum ada issue: kosongkan. Kolomnya paling kanan supaya huruf kolom di rumus tidak bergeser.
- Tanggal Selesai hanya diisi bila Status `Done`. Tanggalnya tidak diketahui: kosongkan, jangan ditebak.
- Status diisi dari `docs/paket-kerja.md` (bila ada), hasil uji di RTM, dan aplikasinya. Tidak bisa dipastikan: kosongkan dan tulis "belum diperiksa" di laporan.
- Tracker sudah ada: pertahankan baris dan isian pengguna; laporkan status yang berbeda dengan temuan, jangan menimpanya.
- Tracker lama bertab `Progres`: jangan diubah nama, disusun ulang, atau ditimpa tanpa diminta. Laporkan bedanya dengan format ini dan tawarkan pemindahan.

| Status | Arti |
|---|---|
| `Open` | tercatat, belum dijadwalkan |
| `Todo` | dijadwalkan, belum dikerjakan |
| `Doing` | sedang dikerjakan |
| `Ready to Test` | selesai dikerjakan, menunggu diuji |
| `Testing` | sedang diuji |
| `Bug/Need Improvement` | ada bug atau perlu perbaikan |
| `Blocked` | tertahan |
| `Done` | lulus uji dan diterima |

## Tab `Progress Halaman`

Satu baris per halaman. Selain `Menu`, kolom `Progress Fitur` tidak diulang di sini.

```csv
ID,Menu,Halaman,Tipe Halaman,Jalur,Jumlah Fitur,Status
PG-01,<menu>,<daftar pengguna>,list,/users,<rumus Jumlah Fitur>,<rumus Status>
PG-02,<menu>,<tambah pengguna>,create,/users,<rumus Jumlah Fitur>,<rumus Status>
PG-03,<menu>,<edit pengguna>,edit,/users,<rumus Jumlah Fitur>,<rumus Status>
PG-04,-,<login>,other,/login,<rumus Jumlah Fitur>,<rumus Status>
```

- ID `PG-01` dst. ID yang sudah dipakai tidak diganti atau digunakan ulang. Lebih dari 99 halaman: pakai tiga digit (`PG-001`) untuk semua, supaya `PG-10` tidak ikut menghitung `PG-100`.
- Menu mengelompokkan halaman, namanya sama dengan di `Progress Fitur`; halaman di luar menu: `-`.
- Halaman dipecah per layar atau aksi. Layar manajemen (mis. kategori, pengguna) menjadi daftar, tambah, dan edit sebagai baris terpisah, walaupun tambah dan edit berupa dialog di rute yang sama.
- Tipe Halaman: `list`, `create`, `edit`, `detail`, `delete`, atau `other` (mis. login).
- Jalur disalin dari rute aplikasi atau Alamat di FSD; boleh sama untuk beberapa baris.

Rumus, contoh untuk baris 2, dengan pemisah argumen menurut **Pemisah argumen rumus** di bawah (salin ke bawah dengan nomor baris yang sesuai). Di CSV, bungkus rumus dengan tanda kutip dan gandakan tanda kutip di dalamnya.

Jumlah Fitur:

```
=COUNTIF('Progress Fitur'!A:A;"*"&A2&"*")
```

Status:

```
=IF(COUNTIFS('Progress Fitur'!A:A;"*"&A2&"*";'Progress Fitur'!G:G;"")>0;"";IFERROR(INDEX({"Blocked";"Bug/Need Improvement";"Open";"Todo";"Doing";"Ready to Test";"Testing";"Done"};MATCH(TRUE;ARRAYFORMULA(COUNTIFS('Progress Fitur'!A:A;"*"&A2&"*";'Progress Fitur'!G:G;{"Blocked";"Bug/Need Improvement";"Open";"Todo";"Doing";"Ready to Test";"Testing";"Done"})>0);0));""))
```

Status halaman mengikuti fitur yang paling belum maju, dengan urutan: `Blocked`, `Bug/Need Improvement`, `Open`, `Todo`, `Doing`, `Ready to Test`, `Testing`, `Done`. Fitur ber-ID Halaman `-` tidak dihitung. Status kosong bila halaman belum punya fitur atau ada fiturnya yang belum diperiksa.

## Tab `Rekap`

Jumlah fitur per status. Rumus merujuk kolom Status (G) di tab `Progress Fitur`.

```csv
Status,Jumlah
Open,"=COUNTIF('Progress Fitur'!G:G;A2)"
Todo,"=COUNTIF('Progress Fitur'!G:G;A3)"
Doing,"=COUNTIF('Progress Fitur'!G:G;A4)"
Ready to Test,"=COUNTIF('Progress Fitur'!G:G;A5)"
Testing,"=COUNTIF('Progress Fitur'!G:G;A6)"
Bug/Need Improvement,"=COUNTIF('Progress Fitur'!G:G;A7)"
Blocked,"=COUNTIF('Progress Fitur'!G:G;A8)"
Done,"=COUNTIF('Progress Fitur'!G:G;A9)"
Total,=SUM(B2:B9)
```

Setelah diimpor, nama tab harus persis `Progress Fitur`, `Progress Halaman`, dan `Rekap`. Dropdown dan warnanya tidak ikut lewat CSV: pasang menurut **dropdown.md**. Tautan filter, hapus filter, dan lompat antar tab dipasang sesudahnya menurut **tautan-filter.md**.

## Pemisah argumen rumus

Berlaku untuk semua rumus di Feature Tracker dan RTM, termasuk `HYPERLINK` di **tautan-filter.md**. Pemisah argumen mengikuti locale spreadsheet (File > Setelan, atau `properties.locale` lewat API).

- Contoh di skill ini memakai `;`. Di locale Indonesia (`in_ID`), rumus `Jumlah Fitur` dan `Status` yang ditulis lewat API dengan koma menghasilkan `#ERROR!`; dengan `;` jalan.
- Locale lain: yang desimalnya titik (mis. `en_US`) umumnya memakai koma. Ganti hanya `;` yang memisahkan argumen fungsi; `;` di dalam `{...}` (pemisah baris array) dan tanda baca di dalam teks berkutip tidak diubah. Belum diuji di skill ini.
- Sebelum menulis CSV atau sel, pakai pemisah sesuai locale spreadsheet tujuan. Locale tidak diketahui: tanyakan.
- Impor CSV: rumus belum diuji lewat jalur ini, dengan pemisah apa pun. Koma pemisah kolom CSV tetap koma. Setelah impor, periksa semua sel berumus; bila `#ERROR!` atau tampil sebagai teks, masukkan ulang rumusnya di sel dengan pemisah sesuai locale.

## Tab `Akses` (opsional)

Matriks menu × role, dibuat hanya bila diminta. Isi dari otorisasi di kode atau requirement `REQ-AUTH`; berbeda: laporkan.

```csv
Modul,Menu Group,Menu,<role 1>,<role 2>
<modul>,<menu group>,<menu>,Ya,Tidak
```
