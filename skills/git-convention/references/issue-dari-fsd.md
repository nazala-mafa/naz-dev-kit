# Paket pekerjaan: dari FSD ke issue

Mode `paket`. Mengubah FSD yang disetujui menjadi daftar issue yang bisa dikerjakan satu per satu, tanpa
kehilangan keterlacakan ke ID requirement. FSD tetap sumber kebenaran: issue **merujuk**, tidak menyalin
kalimat requirement (supaya tidak berbeda bila FSD direvisi).

## Prasyarat

- `docs/fsd.md` disetujui (gerbang Fase 1) dan lolos `project-scoping cek`.
- Kalau RTM sudah ada (`project-sqa init`), ID di RTM dan FSD sama; kalau belum, tetap bisa jalan.

## Satuan paket

| Di FSD | Jadi | Aturan |
|---|---|---|
| Satu menu (bagian x.y) | **Satu issue** (default) | Backend dan halamannya sekaligus, supaya test per fitur bisa jalan |
| Menu dengan banyak requirement (lebih dari 8) atau dua pekerjaan berbeda | Dipecah per **Fitur** (kolom Fitur) | Tiap issue tetap utuh secara vertikal |
| Beberapa menu kecil satu Menu Group, hak akses sama, total 5 requirement atau kurang | Boleh **digabung** | Sebut tiap menu di judul isi |
| Requirement umum, Lintas Modul dan Keamanan, Gambaran Sistem (tenant, permission) | Satu issue **fondasi** per modul, atau satu untuk seluruh proyek | Dikerjakan paling dulu |
| Baris WF-nn | Satu issue **alur** per WF | Dikerjakan setelah semua menu yang dilaluinya selesai |
| Baris OQ-nn yang belum diputuskan | Satu issue **keputusan** | Memblokir requirement yang menyebutnya |

Satu ID requirement muncul di tepat satu issue. ID yang muncul di dua issue atau tidak muncul di mana pun
adalah cacat pemetaan. Satu-satunya pengecualian: issue bug (lihat Struktur issue).

## Struktur issue

Susunannya diputuskan saat inisiasi proyek: FND-50 di `docs/fondasi.md`. Belum tercatat (proyek lama) atau
`Datar`: satu issue per paket tanpa induk, seperti tabel di atas. Proyek lama yang ingin bersusun: tanyakan
lewat `project-ask`; issue yang sudah ada tidak disusun ulang tanpa diminta.

Bersusun (mis. modul > menu > fitur):

- Maksimal 3 tingkat. Tingkat yang hanya beranak satu dilewati: modul dengan satu menu tidak punya issue modul, menu dengan satu kelompok fitur langsung menjadi issue paket.
- Hanya issue paling bawah yang berisi ID requirement; itulah paket yang dikerjakan, diberi branch dan PR. Induk hanya berisi tujuan dan ditutup setelah semua sub-issue-nya selesai.
- Sub-issue dibuat per **kelompok fitur** (fitur yang berbagi kode dan data, mis. CRUD satu entitas), bukan per baris tracker. Dipecah per halaman hanya bila kode halamannya terpisah.
- Fondasi, WF, dan OQ menjadi sub-issue modul terkait; yang lintas modul tetap tanpa induk.
- **Bug** menjadi sub-issue di menu terkait, memakai template bug di issue.md, dan menyebut ID yang dilanggar. ID itu boleh ada di issue fiturnya juga. Menu tanpa issue induk (dilewati): jadikan sub-issue issue induk terdekat, atau tautkan ke issue paketnya bila tidak ada induk.

Di GitHub pakai sub-issue: induk dibuat dulu, lalu anaknya dengan `gh issue create --parent <nomor>`;
issue yang sudah ada dengan `gh issue edit <induk> --add-sub-issue <nomor>`. `gh` yang belum mengenal opsi itu:
REST `POST /repos/{owner}/{repo}/issues/{nomor induk}/sub_issues` dengan `sub_issue_id` = `id` issue anak
(bukan nomornya). Bukan GitHub: issue induk berisi checklist anaknya.

## Langkah

1. **Inventaris.** Daftar semua ID requirement per menu dari FSD, beserta WF dan OQ. Hitung jumlah per keluarga dan prioritas.
2. **Bentuk paket** menurut tabel di atas. Beri nama paket: `<modul> / <menu>` atau `<modul> / <menu> / <fitur>`.
3. **Urutkan** menurut dependensi, lalu prioritas:
   1. Fondasi: autentikasi, permission, tenant (AUTH).
   2. Master data (Medium), karena transaksi bergantung padanya.
   3. Transaksi (Critical, High): stok, saldo, penjualan.
   4. Laporan dan tampilan (Low).
   5. Alur WF, setelah menu terkait.
   Requirement yang tergantung OQ terbuka ditandai **Blocked** dan paketnya menunggu issue keputusan.
4. **Tampilkan tabel pemetaan** (di bawah) dan berhenti. Tunggu persetujuan pengguna sebelum menulis atau membuat issue.
5. **Tulis issue** per paket memakai template issue di bawah, menurut Struktur issue (induk dulu). Membuat di GitHub (`gh issue create`) hanya bila diminta; setelah dibuat, isi kolom Issue di tabel.
6. **Cek pemetaan:** jumlah ID di semua issue paket = jumlah ID aktif di FSD; tidak ada ID ganda (issue bug tidak dihitung); induk tidak berisi ID; tiap WF dan OQ punya issue.

## Tabel pemetaan

Disimpan di `docs/paket-kerja.md` (satu berkas, diperbarui, bukan dibuat ulang).

| Paket | Issue | Induk | Bagian FSD | ID requirement | Prioritas tertinggi | Bergantung pada | Status |
|---|---|---|---|---|---|---|---|
| Penjualan / Order | #14 | #10 | 4.2 | REQ-FUNC-021..030, REQ-BR-012 | Critical | Fondasi, Master produk | Siap |
| Penjualan / Alur WF-01 | #19 | #10 | 3.1 | WF-01 | Critical | #14, #15 | Menunggu |
| Keputusan OQ-03 | #20 | - | 9 | OQ-03 | High | - | Terbuka |

Tabel hanya memuat paket (issue paling bawah). Kolom `Induk` berisi rantai induk dari atas, mis. `#8 > #10`;
`-` bila tanpa induk. Sebelum issue dibuat atau bukan di GitHub, isi nama induknya (`Penjualan > Order`).
`docs/paket-kerja.md` lama tanpa kolom ini: tambahkan saat berkas diperbarui.

Status: `Menunggu` (ada dependensi), `Siap`, `Berjalan`, `Blocked` (tergantung OQ, atau gagal setelah batas ulang), `Menunggu penerimaan` (putaran per fitur), `Selesai`.

## Syarat layak dikerjakan (ready)

`Siap` berarti dependensinya terpenuhi. `ready` berarti pengguna memutuskan item itu dikerjakan sekarang. Item baru boleh `ready` bila semua terpenuhi:

- [ ] ID requirement ada di FSD (untuk `feat`).
- [ ] Kriteria selesainya bisa diuji.
- [ ] Tidak ada OQ terbuka yang menyangkutnya.
- [ ] Item yang menjadi dependensinya sudah selesai.
- [ ] Desainnya sudah disetujui, bila ada layar.

Hanya pengguna yang menetapkan `ready`. Kekurangan syarat ditanyakan, tidak ditebak.

## Template issue paket

```
Judul: feat(<modul>): <menu atau fitur>

## Sumber
FSD bagian <x.y>. Requirement dirujuk dengan ID; kalimat lengkap ada di FSD.

## Requirement
- [ ] REQ-FUNC-021 · <fitur>
- [ ] REQ-VAL-007 · <fitur>
- [ ] REQ-BR-012 · <fitur>
- [ ] REQ-AUTH-004 · <fitur>

## Selesai bila
- [ ] Semua ID di atas diimplementasi (backend dan halaman)
- [ ] Test per ID lulus dan RTM terisi (`project-sqa`): Covered untuk Critical dan High
- [ ] Hak akses menu sesuai bagian "Hak akses" di FSD

## Bergantung pada
#12 (fondasi), #13 (master produk)

## Blocked oleh
<OQ-nn bila ada; kalau tidak ada, hapus bagian ini>

Label: feat, <modul>, <prioritas tertinggi>
Milestone: <modul>
```

Bila paket menyangkut `[Dihapus]` atau `[Diganti]` di FSD, tulis di bawah Requirement; jangan masuk checklist.

## Template issue induk

```
Judul: <modul atau menu>

## Tujuan
<satu-dua kalimat>. FSD bagian <x>.

## Selesai bila
- [ ] Semua sub-issue ditutup
```

Bukan GitHub: tulis anaknya sebagai butir checklist di sini.

## Keterlacakan ke Git

- Branch: `feat/issue-14-penjualan-order` (lihat `branch.md`).
- Commit: `Refs: REQ-BR-012` per commit; judul dan isi memakai `commit-title.md` dan `commit-message.md`.
- PR: `Closes #14`, dan bagian RTM/OQ di `pull-request.md` mencantumkan ID yang ditutup.
- Issue ditutup hanya bila semua kotak requirement tercentang **dan** hasil uji di RTM mendukungnya. Centang tidak menggantikan Covered.

## Bila FSD berubah (`project-scoping revisi`)

- ID baru atau diganti: tambahkan ke checklist issue yang masih terbuka. Kalau issue sudah ditutup, buka issue baru bertaut ke yang lama; jangan membuka ulang.
- ID `[Dihapus]`: coret di checklist dengan catatan tanggal, jangan hapus barisnya.
- OQ diputuskan: tutup issue keputusan, lepaskan tanda Blocked, perbarui tabel pemetaan.
- Setelah setiap revisi, jalankan langkah 6 (cek pemetaan) lagi.
