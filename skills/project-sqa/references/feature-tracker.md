# Template Feature Tracker (Daftar Fitur dan Progres)

Nama berkas: `Project Tracker - <proyek>` (spreadsheet). Tulis satu CSV per tab di `docs/tracker/`, bernama `Project Tracker - <proyek> - <tab>.csv`; pengguna mengimpornya.

RTM tetap sumber kebenaran. Tracker tidak menyalin isi requirement, hanya menunjuk lewat REQ ID. Tracker berbeda dengan RTM, FSD, atau aplikasi: laporkan, jangan mengubah RTM.

Sumber isian: RTM, `docs/fsd.md`, `docs/paket-kerja.md`, dan aplikasinya.

## Tab `Progres`

```csv
Modul,Menu Group,Menu,Fitur,REQ ID,Status,Tanggal Selesai
<modul>,<menu group>,<menu>,<fitur>,REQ-FUNC-001,Open,
<modul>,<menu group>,<menu>,<fitur>,"REQ-FUNC-002, REQ-VAL-001",Done,<YYYY-MM-DD>
```

- Satu baris per fitur; urutan mengikuti sidebar aplikasi.
- Modul, Menu Group, dan Menu diisi di setiap baris, tanpa sel gabungan. Menu tanpa group: `-`.
- REQ ID disalin dari RTM; lebih dari satu dipisah koma. Fitur tanpa requirement di RTM: kosongkan dan laporkan.
- Tanggal Selesai hanya diisi bila Status `Done`. Tanggalnya tidak diketahui: kosongkan, jangan ditebak.
- Status diisi dari `docs/paket-kerja.md` (bila ada), hasil uji di RTM, dan aplikasinya. Tidak bisa dipastikan: kosongkan dan tulis "belum diperiksa" di laporan.
- Tracker sudah ada: pertahankan baris dan isian pengguna; laporkan status yang berbeda dengan temuan, jangan menimpanya.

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

## Tab `Rekap`

Jumlah fitur per status. Rumus merujuk kolom Status (F) di tab `Progres`; locale Indonesia memakai `;` sebagai pemisah argumen, jadi ganti koma di dalam rumus.

```csv
Status,Jumlah
Open,"=COUNTIF(Progres!F:F,A2)"
Todo,"=COUNTIF(Progres!F:F,A3)"
Doing,"=COUNTIF(Progres!F:F,A4)"
Ready to Test,"=COUNTIF(Progres!F:F,A5)"
Testing,"=COUNTIF(Progres!F:F,A6)"
Bug/Need Improvement,"=COUNTIF(Progres!F:F,A7)"
Blocked,"=COUNTIF(Progres!F:F,A8)"
Done,"=COUNTIF(Progres!F:F,A9)"
Total,=SUM(B2:B9)
```

Setelah diimpor, nama tab harus persis `Progres` dan `Rekap`.

## Tab `Akses` (opsional)

Matriks menu × role, dibuat hanya bila diminta. Isi dari otorisasi di kode atau requirement `REQ-AUTH`; berbeda: laporkan.

```csv
Modul,Menu Group,Menu,<role 1>,<role 2>
<modul>,<menu group>,<menu>,Ya,Tidak
```
