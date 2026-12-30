# Mode init: membangun RTM dari FSD

Dipakai sekali per proyek, setelah FSD disetujui dan sebelum test pertama ditulis. FSD yang menjadi
sumber; RTM tidak boleh punya requirement yang tidak ada di FSD. Untuk proyek yang RTM-nya sudah ada, jangan `init`: pakai `sync`.

## Prasyarat

- `docs/fsd.md` ada, berstatus disetujui, dan lolos `project-scoping cek` (ID unik, tiap menu punya Alamat dan Hak akses, tiap OQ ber-ID).
- Pengguna menyebut tempat RTM: salinan template Sheet, atau "belum ada". Skill tidak membuat Sheet sendiri.
- Jangan menimpa RTM yang sudah berisi baris. Kalau ada isi, berhenti dan sarankan `sync`.

## Keluaran

Skill tidak menulis ke Sheet pada `init`. Ia menulis CSV per tab ke `docs/rtm/` dan berhenti. Pengguna
mengimpornya ke salinan template RTM (rumus tab RTM, Coverage Status, dan Coverage Summary ikut
template, jadi tidak dibuat ulang). Dropdown berwarna tidak ikut lewat CSV: setelah impor, periksa dan pasang menurut
**dropdown.md**, lalu tautan filter menurut **tautan-filter.md**. Setelah diimpor dan pengguna menyetujui, `sync` berjalan seperti biasa.

| Berkas | Tab | Sumber di FSD |
|---|---|---|
| `requirements-inventory.csv` | Requirements Inventory | Tabel requirement tiap menu |
| `workflow-coverage.csv` | Workflow Coverage | Bagian Alur Lintas Menu (WF-nn) |
| `open-questions.csv` | Open Questions & Gaps | Bagian Gap dan OQ-nn |
| `test-case-inventory.csv` | Test Case Inventory | Usulan skill dari requirement (lihat Langkah 3) |

## Langkah

### 1. Requirements Inventory
Satu baris per ID requirement di FSD. Pemetaan kolom sesuai tabel "Pemetaan ke RTM" di
`project-scoping/references/template-rtm.md`:

- Requirement ID, Modul, Menu Group, Menu, Fitur, Requirement Description, Priority: disalin apa adanya, tanpa mengubah kalimat.
- Requirement Type: dari keluarga pada ID (FUNC, VAL, BR, AUTH). Tidak ditebak dari kalimat.
- Clarity: `Needs Clarification` bila requirement disebut di OQ yang belum diputuskan, selain itu `Clear`. Isi Clarification Note dengan ID OQ-nya.
- Requirement bertanda `[Dihapus ...]` atau `[Diganti oleh ...]`: ikut diimpor dengan Description apa adanya, tetapi tanpa test case. Jangan dihilangkan; ID tidak boleh hilang dari RTM.
- Kolom otomatis (Coverage Status, # TC Dieksekusi, Daftar TC) dikosongkan.

### 2. Workflow Coverage dan Open Questions
- WF-nn: urutan, aktor, hasil bisnis, dan requirement terkait disalin dari FSD.
- OQ-nn: ID, kategori, pertanyaan, tindak lanjut, prioritas disalin. Status perbaikan kosong.

### 3. Usulan test case
Tiap requirement mendapat usulan skenario, teknik, level, dan test case. Semuanya berstatus usulan dan
ditandai di Notes `usulan init`; pengguna yang memutuskan.

| Keluarga | Skenario minimal | Teknik | Level usulan |
|---|---|---|---|
| VAL | satu valid, satu per aturan yang dilanggar, batas bawah dan atas bila ada angka | Boundary, Equivalence | Unit / Feature |
| BR | skenario lulus, skenario ditolak, dan satu skenario perubahan data lain yang membalik hasil | Decision Table, State Transition | Unit / Feature |
| AUTH | punya hak, tidak punya hak, tidak login, dan lintas tenant bila FSD menyebut tenant | Decision Table | Unit / Feature |
| FUNC | alur normal; alur alternatif bila FSD menyebutnya | Use Case | Unit / Feature; System / E2E hanya bila yang diuji interaksi layar |

Surface dan tenant (hanya bila FSD memuatnya; tanpa kolom RTM baru, surface dibaca dari baris "Surface:" di menu FSD):
- AUTH menu yang punya baris Surface: tambah skenario penolakan untuk pengguna surface lain (termasuk pengunjung tanpa login), lewat alamat atau endpoint langsung.
- Multi-tenant: tiap menu yang memuat data tenant punya test case lintas tenant (baca, tulis, dan ekspor atau berkas bila ada) pada requirement AUTH isolasi. Kasusnya di `coder-monolith/references/tenancy.md`, bagian "Cara membuktikan".

Aturan tambahan:
- Level diusulkan sesuai **level-strategy.md** (bukti tanpa browser ditulis di Feature). Level adalah usulan, bukan keputusan.
- Test case Acceptance (UAT) diusulkan dari metrik dan aturan produk di PRD, bukan dari tiap requirement. Nomornya `UAT-<kode>-nnn`.
- Test case alur: satu per WF-nn, level System / E2E.
- Satu test case boleh menaut beberapa requirement (Linked Requirements) bila skenarionya sama.
- `<kode>` di `TC-<kode>-nnn`: dua sampai tiga huruf per modul, disepakati dengan pengguna sebelum dipakai. Nomor berurutan per kode.
- Automation Status = `Planned`, Execution Status dan Defect ID kosong. Priority mengikuti requirement.

### 4. Periksa sebelum menyerahkan
Laporkan angka ini; kalau tidak cocok, jangan serahkan CSV:
- Jumlah baris Requirements Inventory = jumlah ID di FSD (per keluarga).
- Tiap requirement aktif punya minimal satu test case; yang tidak punya dijelaskan.
- Tiap Critical punya skenario negatif atau penolakan, bukan hanya jalur lulus.
- Tiap WF-nn punya test case alur.
- Tiap ID di test case ada di Requirements Inventory.

Lalu tampilkan ringkasan (jumlah per keluarga, per prioritas, per level, jumlah Needs Clarification)
dan tunggu persetujuan pengguna. Perubahan setelah impor memakai `sync`, bukan `init` ulang.
