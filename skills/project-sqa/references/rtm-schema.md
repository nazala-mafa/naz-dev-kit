# Skema RTM

Susunan tab dan kolom bawaan. Sheet proyek bisa berbeda: minta pengguna mengonfirmasi tab dan kolom sebelum
`sync` pertama. Selalu baca baris header (baris 1) saat `sync` dan cocokkan nama kolom, jangan
mengandalkan huruf kolom.

## Tab

| Tab | Isi | Ditulis oleh |
|-----|-----|--------------|
| Requirements Inventory | Satu baris per requirement; usulan skenario, teknik, level; Coverage Status dan Daftar TC otomatis | Manusia (kolom input); rumus (kolom otomatis) |
| RTM | Requirement × test case (satu baris per pasangan) | Rumus |
| Test Case Inventory | Satu baris per test case; **tempat hasil uji diisi** | Skill, setelah disetujui |
| Workflow Coverage | Alur lintas fitur (WF-nn): urutan, aktor, hasil bisnis, requirement dan TC terkait | Manusia |
| Coverage Summary | Angka total dan per modul | Rumus |
| Open Questions & Gaps | OQ-nn: gap, tindak lanjut, prioritas, status perbaikan | Skill menambah baris dan mengisi Status perbaikan setelah disetujui |
| Catatan | Sumber, metode, cara update, definisi status | Manusia |

## Kolom penting

**Requirements Inventory:** Requirement ID, Modul, Menu Group, Menu, Fitur, Requirement Description,
Requirement Type, Priority, Clarity, Clarification Note, # TC Dieksekusi, Coverage Status, Test Case
Terkait (UAT), Usulan Skenario Uji, Teknik Usulan, Level Usulan, Cakupan Parsial, Daftar TC (otomatis).

**Test Case Inventory:** Test Case ID, Modul, Menu Group, Menu, Fitur, Test Scenario, Scenario Type,
Test Level, Test Technique, Priority, Automation Status, Execution Status, Defect ID, Evidence (spec),
Linked Requirements, Notes.

**Open Questions & Gaps:** ID, Kategori, Pertanyaan / Gap, Tindak lanjut, Prioritas, catatan sementara,
Status perbaikan.

Hierarki: Modul > Menu Group > Menu > Fitur, mengikuti sidebar aplikasi. `-` berarti tanpa group.

Kolom bernilai tetap dibuat dropdown berwarna; daftar kolom dan warnanya di **dropdown.md**.
Tautan filter, hapus filter, dan lompat baris diatur di **tautan-filter.md**.

## Format ID

| Pola | Arti |
|------|------|
| `REQ-FUNC/VAL/BR/AUTH-nnn` | Requirement; keluarga = Requirement Type (Functional, Data Validation, Business Rule, Authorization). Batas VAL dan BR: `project-scoping/references/keluarga-id.md` |
| `REQ-<kode modul>-nnn` | Hanya untuk ID bermodul yang sudah terbit di proyek lama (tetap berlaku). Proyek baru tidak memakainya |
| `TC-<kode>-nnn` | Test case usulan |
| `UAT-<kode>-nnn` | Test case dari dokumen UAT lama |
| `WF-nn` | Workflow lintas fitur |
| `OQ-nn` | Open question atau gap |

Satu requirement bisa punya beberapa test case; satu test case bisa menutup beberapa requirement
(kolom Linked Requirements).

## Nilai

- **Test Level:** `Unit / Feature`, `API`, `System / E2E`, `Acceptance (UAT)`. Sumber: kolom Test Level (jangan ditebak).
- **Automation Status:** `Automated`, `Planned`, dan nilai lain yang ada di validasi data sel. Baca validasi data sebelum menulis nilai baru.
- **Execution Status:** `Pass`, `Fail`, dan nilai lain di validasi data. Idem.
- **Coverage Status** (otomatis): Covered = ada TC Pass dan requirement jelas. Sebagian = ada TC lulus tapi belum menguji seluruh isi requirement. Diuji - Needs Clarification. Blocked. Belum Diuji = hanya TC Planned. Gagal = ada TC Fail.
- **Acceptance Status:** Pending sampai ada sign-off pengguna bisnis. Skill tidak mengubahnya.
- **Priority:** Critical = stok, saldo, transaksi, keamanan; High = validasi dan aturan bisnis; Medium = master data; Low = tampilan.

## Yang boleh ditulis skill

Hanya setelah pengguna menyetujui isinya:

| Tab | Kolom |
|-----|-------|
| Test Case Inventory | Automation Status, Execution Status, Defect ID, Evidence (spec), Notes |
| Requirements Inventory | Cakupan Parsial (kosongkan bila TC parsial sudah dilengkapi) |
| Open Questions & Gaps | Baris OQ baru; Status perbaikan |

Tidak boleh: tab RTM, Coverage Summary, kolom Coverage Status, # TC Dieksekusi, Daftar TC (otomatis),
Acceptance Status, Requirement Description, Test Level. Perubahan requirement dan level adalah keputusan
Pengguna.

Pengecualian, hanya atas permintaan atau persetujuan pengguna: pewarnaan, filter view, dan tautan menurut dropdown.md dan
tautan-filter.md. Nilai sel tidak berubah.

Sebelum menulis, baca ulang sel yang akan diubah dan tampilkan perbedaannya (nilai lama → nilai baru).
Ada cadangan versi lama di folder Drive yang sama, tetapi jangan mengandalkannya sebagai pengaman.

## Aturan status yang jujur

- Penuh/Covered: skenario di Test Scenario diuji dan lulus, dan Requirement Description tertutup.
- Parsial: ada bagian yang belum diuji. Tulis bagian itu di Cakupan Parsial, jangan hanya "sebagian".
- Test yang dimock (mis. importer di-mock) dicatat di Notes.
- Angka yang tidak bisa diverifikasi di lingkungan test (lihat env-gotchas.md) dicatat sebagai batasan, bukan lulus.
