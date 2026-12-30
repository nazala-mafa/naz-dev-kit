---
name: project-sqa
description: SQA proyek aplikasi: menguji aplikasi dengan RTM (requirement traceability matrix di Google Sheet) sebagai sumber kebenaran. Gunakan saat diminta menyinkronkan RTM dengan test, merencanakan atau menulis test dari test case, menjalankan test per requirement, menganalisis test yang gagal, memperbarui cakupan di RTM, mencatat open question, menyusun dokumen UAT, atau membuat Feature Tracker (daftar fitur dan progres).
---

> Skill oleh Naz · naz-dev-kit v0.28.0

# SQA: testing berbasis RTM

RTM adalah kebenaran. Kalau kode atau test bertentangan dengan RTM, itu sebuah gap. Gap dicatat sebagai
Open Question (OQ), bukan disembunyikan dengan mengubah test supaya lulus.

Baca **references/rtm-schema.md** dan **references/level-strategy.md** sebelum mulai. Baca file lain di
`references/` hanya saat langkahnya membutuhkan.

## Aturan keras

- Jangan install paket atau ubah konfigurasi tanpa persetujuan. Audit dulu, laporkan, tanya, baru pasang satu per satu dan verifikasi tiap langkah.
- Jangan memutuskan arah sebuah OQ. Skill mengusulkan, pengguna memutuskan.
- Jangan menandai Penuh (Covered) kalau assertion belum menutup seluruh skenario test case. Tandai Parsial dan isi kolom Cakupan Parsial.
- Jangan commit, push, atau membuat PR tanpa diminta.
- Tulis balik ke Sheet hanya ke kolom yang boleh ditulis (lihat rtm-schema.md). Kolom berumus tidak disentuh.
- Jangan menduplikasi: test case yang sudah punya test lulus dilewati, bukan ditulis ulang.

## Mode

Tanpa argumen, jalankan `sync` lalu tawarkan langkah berikutnya. Proyek yang belum punya RTM mulai dari `init`.

| Mode | Tujuan | Keluaran |
|------|--------|----------|
| `init` | Bangun RTM dari FSD (sekali per proyek) | CSV per tab di `docs/rtm/`, usulan test case |
| `sync` | Baca RTM, bandingkan dengan test di repo | Tabel test case per level dan status; daftar yang belum punya test |
| `plan` | Tentukan test yang perlu ditulis | Rencana: test case, level, target file. Tunggu persetujuan |
| `write` | Tulis test dari test case | File test dengan group REQ/TC |
| `run` | Jalankan test per requirement | Lulus, gagal, terlewat |
| `triage` | Analisis kegagalan | Klasifikasi tiap kegagalan, usulan OQ |
| `report` | Tulis hasil ke RTM | Pembaruan di Test Case Inventory dan dokumen pemetaan |
| `uat` | Susun dokumen UAT | Dokumen dari test case level Acceptance (UAT) |
| `tracker` | Susun Feature Tracker (daftar fitur dan progres) | CSV per tab di `docs/tracker/` |

### init
Hanya bila RTM belum ada dan FSD sudah disetujui. Detail langkah, pemetaan kolom, dan pemeriksaan di
**references/rtm-init.md**. Skill menulis CSV, tidak menyentuh Sheet; pengguna mengimpornya. Semua usulan
skenario, teknik, dan level ditandai `usulan init` sampai pengguna menyetujui.

### sync
1. Baca tab Test Case Inventory dan Requirements Inventory (Google Sheets MCP; kalau tidak tersedia, minta ekspor CSV).
2. Cari test di repo lewat group `REQ-…` / `TC-…` dan kolom Evidence (spec).
3. Laporkan selisih: test case Planned tanpa test, test tanpa test case, Evidence yang menunjuk file yang tidak ada, status di Sheet yang tidak cocok dengan hasil run.

### plan
1. Untuk tiap test case tanpa test, ambil Test Level dari RTM. Jangan menaikkan atau menurunkan level sendiri.
2. Tentukan target file sesuai **level-strategy.md**.
3. Tampilkan rencana lalu berhenti. Lanjut ke `write` setelah disetujui.

### write
Belum ada alat test untuk level itu: usulkan menurut **level-strategy.md**, pasang hanya dengan persetujuan, dan verifikasi sebelum menulis test pertama.

1. Satu test case, satu test. Beri group `REQ-…` dan `TC-…`.
2. Assertion harus menutup kolom Test Scenario dan Requirement Description, termasuk konvensi di **conventions-to-verify.md** yang relevan dengan layarnya.
3. Cek **env-gotchas.md** sebelum menulis test browser.
4. Test yang butuh data menyiapkannya sendiri lewat helper atau factory milik proyek.

### run
1. Jalankan per group, bukan seluruh suite, kecuali diminta. Feature dan Browser dijalankan terpisah.
2. Catat perintah yang dipakai dan hasilnya apa adanya. Kegagalan tidak diringkas menjadi "sebagian lulus".

### triage
Tiap kegagalan masuk satu dari empat kelas, dengan bukti:
- **Bug aplikasi.** Usulkan OQ baru (template di **git-flow.md**) atau perbaikan `fix(OQ-xx)`.
- **Test salah.** Perbaiki test.
- **Requirement salah atau usang.** Tanyakan ke pengguna. Requirement berubah hanya atas keputusan pengguna; kalau fitur dihapus, test case ikut dihapus.
- **Cacat UX tanpa requirement** (mis. notifikasi menutupi tombol). Muncul karena perubahan yang sedang dikerjakan: perbaiki. Sudah ada sebelumnya atau di luar fitur: jangan diperbaiki, usulkan OQ (kategori Celah cakupan) dan lapor.

### report
1. Perbarui Test Case Inventory: Automation Status, Execution Status, Defect ID, Evidence (spec), Cakupan Parsial, Notes.
2. Tab RTM, Coverage Status, dan Coverage Summary mengikuti lewat rumus. Setelah menulis, baca ulang Coverage Summary untuk memastikan angkanya masuk akal.
3. Perbarui dokumen pemetaan RTM ke test (bila proyek memilikinya) dengan status Penuh atau Parsial dan buktinya.
4. Perbaikan OQ dicatat di kolom Status perbaikan tab Open Questions & Gaps, lengkap dengan tanggal dan commit.
5. Tutup dengan tabel gerbang Fase 4 (kriteria, nilai, lulus atau tidak) sesuai berkas gerbang-fase-4.md milik skill project-execution. Angka dibaca dari Sheet, tidak dihitung dari ingatan.

### uat
Tulis mengikuti pedoman-penulisan.md milik skill project-scoping (dibaca klien, jadi memakai sapaan).
Hanya test case dengan level Acceptance (UAT) yang masuk dokumen UAT. Format tiap butir: ID, prasyarat,
langkah manual, hasil yang diharapkan, kolom hasil dan tanda tangan. Acceptance Status tetap Pending sampai
pengguna bisnis menandatangani; skill tidak mengisinya.

### tracker
Daftar fitur dan status pengerjaannya, menunjuk RTM lewat REQ ID. Format, status, dan aturan isian di
**references/feature-tracker.md**. Skill menulis CSV; pengguna mengimpornya, lalu dropdown berwarna dipasang menurut
**references/dropdown.md**, dan tautan filter menurut **references/tautan-filter.md**.

## Alur kerja Git

Lihat **references/git-flow.md**: satu branch per paket pekerjaan, satu commit per OQ atau per test case.

## Referensi

- `references/rtm-init.md`: membangun RTM dari FSD (mode `init`)
- `references/rtm-schema.md`: tab dan kolom RTM, format ID, nilai status, kolom yang boleh ditulis
- `references/level-strategy.md`: level test, tool, lokasi file, perintah
- `references/conventions-to-verify.md`: butir konvensi yang ikut diuji (nilainya dari proyek)
- `references/env-gotchas.md`: jebakan umum lingkungan test (yang khusus proyek dari dokumentasi proyek)
- `references/git-flow.md`: branch, commit, PR, template OQ
- `references/feature-tracker.md`: template Feature Tracker (mode `tracker`)
- `references/dropdown.md`: kolom dropdown berwarna di Feature Tracker dan RTM, dan cara memasangnya
- `references/tautan-filter.md`: tautan filter, hapus filter, dan lompat baris di Feature Tracker dan RTM
