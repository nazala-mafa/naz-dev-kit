# Dropdown berwarna di spreadsheet

Berlaku untuk Feature Tracker dan RTM.

## Aturan

- Kolom dibuat dropdown bila nilainya berasal dari daftar tetap dan tiap selnya berisi satu nilai.
- Bukan dropdown: nama yang daftarnya terus bertambah (Modul, Menu Group, Menu, Fitur, Halaman, Jalur) walaupun berulang, sel yang boleh berisi beberapa nilai (ID Halaman, REQ ID), dan teks bebas.
- Gaya tampilan Panah, bukan chip. Warna per nilai dipasang lewat pemformatan bersyarat, pada semua dropdown; dalam satu kolom tiap nilai berbeda warna.
- Kolom berumus tidak diberi dropdown, cukup warnanya.
- Validasi buatan pengguna pada kolom yang menurut aturan ini bukan dropdown: biarkan, jangan dihapus atau diganti; sebutkan di laporan.
- Kolom yang sudah punya dropdown dengan daftar nilai berbeda: daftarnya yang dipakai. Tampilkan perbedaannya dan ubah hanya bila disetujui. Nilai di luar tabel di bawah mendapat warna yang belum dipakai di kolom itu.
- Kolom yang disisipkan mewarisi validasi kolom sebelahnya: bersihkan validasi (dan warna yang ikut) setelah menyisipkan, lalu pasang yang sesuai.

## Warna

| Warna | Kode |
|---|---|
| abu | `#EFEFEF` |
| biru | `#CFE2F3` |
| kuning | `#FFF2CC` |
| ungu | `#D9D2E9` |
| toska | `#D0E0E3` |
| jingga | `#FCE5CD` |
| merah | `#F4CCCC` |
| hijau | `#D9EAD3` |
| merah muda | `#EAD1DC` |

## Feature Tracker

| Tab | Kolom | Nilai dan warna |
|---|---|---|
| Progress Fitur | Status | `Open` abu, `Todo` biru, `Doing` kuning, `Ready to Test` ungu, `Testing` toska, `Bug/Need Improvement` jingga, `Blocked` merah, `Done` hijau |
| Progress Halaman | Tipe Halaman | `list` biru, `create` hijau, `edit` kuning, `detail` ungu, `delete` merah, `other` abu |
| Progress Halaman | Status (berumus: warna saja) | sama dengan Status di Progress Fitur |
| Akses | tiap kolom role | `Ya` hijau, `Tidak` merah |

Tab `Rekap` tidak diberi dropdown.

## RTM

Nama nilai mengikuti rtm-schema.md dan validasi data yang sudah ada di Sheet. Baca validasinya dulu.

| Tab | Kolom | Nilai dan warna |
|---|---|---|
| Requirements Inventory | Requirement Type | `Functional` biru, `Data Validation` ungu, `Business Rule` toska, `Authorization` jingga |
| Requirements Inventory, Test Case Inventory | Priority | `Critical` merah, `High` jingga, `Medium` kuning, `Low` abu |
| Requirements Inventory | Clarity | `Clear` hijau, `Needs Clarification` kuning |
| Requirements Inventory | Coverage Status (berumus: warna saja) | `Covered` hijau, `Sebagian` kuning, `Diuji - Needs Clarification` ungu, `Blocked` jingga, `Belum Diuji` abu, `Gagal` merah |
| Test Case Inventory | Test Level | `Unit / Feature` biru, `API` toska, `System / E2E` ungu, `Acceptance (UAT)` jingga |
| Test Case Inventory | Test Technique | `Boundary` biru, `Equivalence` toska, `Decision Table` ungu, `State Transition` jingga, `Use Case` hijau |
| Test Case Inventory | Scenario Type | nilai dari Sheet, warna berurutan dari tabel Warna |
| Test Case Inventory | Automation Status | `Automated` hijau, `Planned` abu |
| Test Case Inventory | Execution Status | `Pass` hijau, `Fail` merah |
| Open Questions & Gaps | Prioritas, Kategori | Prioritas seperti Priority; Kategori nilai dari Sheet |

Tab RTM (berumus): kolom yang namanya sama dengan kolom di tabel ini memakai warna yang sama, tanpa dropdown.

Kolom `Teknik Usulan` dan `Level Usulan` boleh berisi beberapa nilai, jadi bukan dropdown. Acceptance Status diisi pengguna bisnis: pasang warna saja bila kolomnya ada (`Pending` abu), daftar nilainya tidak diubah.

## Memasang

Impor CSV hanya membawa nilai dan rumus, tidak membawa dropdown maupun warna. Pasang setelah impor. Skill memasangnya hanya bila konektor Google Sheets tersedia dan pengguna menyetujui; selain itu berikan langkah manual ini beserta daftar kolom dan warnanya.

Manual, per kolom:

1. Pilih sel data kolom itu (tanpa header). Data > Validasi data > Tambahkan aturan > Dropdown, isi nilainya.
2. Opsi lanjutan > gaya tampilan **Panah**.
3. Format > Pemformatan bersyarat > "Teks sama persis dengan", isi satu nilai, pilih warna isian. Ulangi per nilai.

Lewat API (`batchUpdate`):

- `setDataValidation`: `condition.type` = `ONE_OF_LIST`, `showCustomUi: true`, `customUiMode: "ARROW"`, `strict: true`.
- `addConditionalFormatRule`: `booleanRule` dengan `TEXT_EQ`, warna di `format.backgroundColorStyle`.

Sebelum memasang, baca validasi dan aturan format yang sudah ada supaya tidak menimpa atau menggandakannya. Nilai sel yang tidak ada di daftar dilaporkan, tidak diubah.
