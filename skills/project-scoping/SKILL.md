---
name: project-scoping
description: Menyusun brief, scope, estimasi, PRD, dan FSD (requirement ber-ID per menu) proyek aplikasi, menyusun proposal untuk calon klien, atau mendokumentasikan aplikasi yang sudah jadi (as-built). Gunakan saat ada permintaan proyek baru dari klien, ide produk yang perlu dirumuskan, proposal atau penawaran harga, saat scope atau requirement berubah, atau sebelum desain UI, RTM, dan UAT dimulai.
---

> Skill oleh Naz · naz-dev-kit v0.21.2

# Scoping Proyek: brief, PRD, FSD

Tiga dokumen, berurutan. Brief untuk klien, PRD untuk pemilik produk, FSD untuk tim. Desain (`ui-ux`), backend
(`coder-monolith`), RTM, test, dan UAT (`project-sqa`) semuanya turun dari ID requirement di FSD.
Proposal (`docs/proposal.md`) tambahan di luar rantai itu: dibuat dari brief bila pekerjaan perlu ditawarkan ke calon klien.

| Dokumen | Menjawab | Pembaca | Berkas |
|---|---|---|---|
| Brief | Apa yang diminta klien, berapa lama, berapa biaya | Klien | `docs/brief.md` |
| PRD | Mengapa, untuk siapa, apa batasnya, bagaimana tahu berhasil | Pemilik produk, manajemen | `docs/prd.md` |
| FSD | Bagaimana tiap menu berperilaku, requirement apa yang harus dipenuhi | Developer, QA, analis | `docs/fsd.md` (atau `docs/fsd/` bila besar) |

Sebelum menulis requirement pertama, baca **references/keluarga-id.md** (memilih FUNC, VAL, BR, AUTH) dan
**references/kualitas-requirement.md**. Baca **template-prd.md**, **template-fsd.md**, dan
**id-dan-keterlacakan.md** saat langkahnya membutuhkan.
**template-proposal.md** dipakai mode `proposal`. **template-rtm.md** (pemetaan tabel requirement FSD ke format RTM
milik `project-sqa`) dipakai saat menulis tabel requirement, saat `cek` atau `revisi` pada proyek yang sudah punya
RTM, atau saat ditanya bagaimana FSD masuk RTM. Membangun RTM tetap `project-sqa` mode `init`.

Sebelum menulis dokumen apa pun (brief, proposal, PRD, bagian naratif FSD), baca **references/pedoman-penulisan.md**.

## Aturan keras

- Jangan memutuskan keputusan produk. Hal yang belum jelas jadi `OQ-nn` dengan usulan, bukan ditebak lalu ditulis sebagai fakta.
- Angka target (metrik, batas, SLA) hanya usulan sampai pemilik produk menyetujui. Tulis "usulan, perlu disetujui".
- ID requirement tidak dipakai ulang dan tidak diberi nomor ulang. Yang gugur ditandai, bukan dihapus.
- Jangan menulis requirement yang tidak bisa dinyatakan lulus atau gagal ("mudah dipakai", "cepat").
- Dokumen mengikuti kenyataan. Perilaku baru dari desain atau kode masuk FSD lewat `revisi`, bukan hanya di kode.
- Proposal dan brief tanpa istilah teknis dan tanpa requirement ber-ID. PRD tanpa istilah teknis. FSD boleh menyebut route dan nama permission.
- Harga, biaya, dan masa berlaku penawaran diisi pengguna, tidak dikarang.
- Scope terlalu besar untuk tenggatnya: usulkan pemotongan, jangan memaksakan. Tandai asumsi dengan jelas.

## Mode

Tanpa argumen: cek `docs/`, lalu tawarkan mode yang paling mungkin berikutnya.

| Mode | Tujuan | Keluaran |
|---|---|---|
| `brief` | Gali kebutuhan, pecah fitur, estimasi | `docs/brief.md` |
| `proposal` | Tawarkan pekerjaan ke calon klien | `docs/proposal.md` |
| `prd` | Susun PRD dari brief yang disetujui | `docs/prd.md` |
| `fsd` | Susun FSD dari PRD yang disetujui | `docs/fsd.md` |
| `asbuilt` | Dokumentasikan aplikasi yang sudah jadi dari kodenya | PRD dan FSD as-built, daftar OQ |
| `revisi` | Ubah requirement setelah dokumen disetujui | Perubahan terlacak, daftar dampak |
| `cek` | Periksa konsistensi brief, PRD, FSD, dan RTM | Daftar temuan, tanpa mengubah dokumen |

### brief
1. **Gali kebutuhan.** Baca `docs/fondasi.md` bila ada (dari `project-ask`). Bila pertanyaan ranah bisnis belum terjawab (termasuk semua soal data), jalankan `project-ask bisnis` dulu. Jangan tanyakan ulang yang sudah terjawab. Tanyakan maksimal 5 pertanyaan terpenting sekaligus: masalah bisnis klien, pengguna, fitur wajib, tenggat, anggaran.
2. **Pecah fitur** jadi Wajib (MVP), Penting (bisa menyusul), Nanti (ide tambahan).
3. **Estimasi** dengan references/estimasi.md: item per proyek, per fitur, dan pemicu tambahan, dalam effort point (bukan satuan waktu), dengan pengali dan buffer per fitur. Waktu tunggu dicatat terpisah.
4. **Tulis** ke `docs/brief.md` dengan references/template-brief.md.

### proposal
1. Baca `docs/brief.md`. Belum ada: jalankan `brief` dulu. Brief hanya salah satu sumber data; daftar data lengkap ada di references/template-proposal.md.
2. Tanyakan sekaligus data yang belum ada. Yang belum dimiliki pengguna ditulis `[PERLU DIISI: nama data]`.
3. Tulis `docs/proposal.md` mengikuti susunan, gaya, dan aturan data di template, lalu periksa total biaya, termin, dan jadwal.
4. Di luar proposal, laporkan data yang kosong atau tidak cocok. Skill tidak mengirim proposal ke klien.

### prd
1. Baca `docs/brief.md`. Belum ada atau belum disetujui: hentikan, jalankan `brief` dulu.
2. Tanyakan sekaligus (maksimal 5) yang belum ada: metrik keberhasilan, persona dan hak akses, aturan bisnis yang tidak boleh dilanggar, kebutuhan non-fungsional, urutan rilis.
3. Tulis `docs/prd.md` dengan template-prd.md. PRD tidak boleh bertentangan dengan brief; kalau menambah scope, tandai dan tanyakan apakah estimasi perlu direvisi.
4. Tutup dengan daftar keputusan terbuka dan minta persetujuan.

### fsd
1. Dari PRD yang disetujui, ambil modul dan fitur menjadi daftar menu (Modul > Menu Group > Menu). Tunjukkan ke pengguna untuk disetujui **sebelum** menulis isi.
2. Tulis per menu dengan template-fsd.md: alamat, hak akses, aturan dan perilaku, tabel requirement. Aturan yang berlaku di banyak menu masuk "Konvensi" dan "Requirement umum".
3. Tulis alur lintas menu (WF-nn) dan requirement lintas modul dan keamanan.
4. Jalankan `cek` sendiri sebelum menyerahkan. Kalau FSD besar, serahkan modul demi modul.

### asbuilt
Untuk aplikasi tanpa dokumen atau dengan dokumen usang. Hasilnya cermin kode, bukan keinginan.
1. Mulai dari daftar route atau menu dan permission, bukan tebakan fitur.
2. Tulis perilaku apa adanya. Kode yang tampak salah: tulis perilakunya, beri Catatan "dugaan bug", buat OQ. Jangan diam-diam menulis perilaku yang seharusnya.
3. Tandai dokumen "mengikuti kode (as-built) per <tanggal>". Setelah pengguna memutuskan tiap OQ, ubah requirement lewat `revisi`.

### revisi
1. Catat di `docs/status.md` (keputusan) dan riwayat versi di bagian atas dokumen.
2. Requirement baru: nomor berikutnya di keluarganya. Makna berubah (termasuk pindah keluarga): ID lama ditandai Diganti, buat ID baru. Typo atau penjelasan tanpa ubah makna: ubah di tempat. Detail di id-dan-keterlacakan.md.
3. Laporkan dampak: layar yang perlu didesain ulang (`ui-ux`), migrasi atau route (`coder-monolith`), baris RTM dan test yang usang (`project-sqa`, mode `sync`).
4. Perubahan scope: tanyakan apakah estimasi perlu direvisi.

### cek
Periksa dan laporkan, jangan perbaiki diam-diam:
- Tiap fitur brief ada di PRD, tiap fitur PRD ada di FSD, tiap menu FSD punya minimal satu requirement.
- Tiap requirement punya ID unik, Fitur, kalimat yang bisa diuji, Priority, dan keluarga yang sesuai keluarga-id.md (stok atau saldo bukan VAL, keunikan bukan BR, kalimat campuran dipecah).
- Tiap WF-nn menyebut urutan, aktor, dan hasil yang bisa diperiksa.
- Tiap OQ yang disebut di requirement ada di daftar OQ, dan sebaliknya.
- Tiap metrik PRD punya jalur uji (requirement atau WF).
- Bila RTM sudah ada: ID di FSD dan RTM sama, tidak ada yatim di kedua sisi.

## Serah terima

- **`ui-ux`**: satu menu FSD = satu layar atau kelompok layar. Alamat, hak akses, dan aturan jadi masukan; desain tidak mengubah aturan. State kosong, loading, dan error dirancang di `ui-ux`, tetapi pesan validasi dan penolakan yang disebut FSD wajib tampil.
- **`coder-monolith`**: requirement dan permission jadi daftar kerja migrasi, route, dan validasi. Nama permission dan route mengikuti konvensi proyek (lihat FSD bagian Gambaran Sistem).
- **`project-sqa`**: RTM dibangun dari tabel requirement FSD. Hierarki dan ID diambil apa adanya; keluarga ID menjadi Requirement Type. WF-nn jadi tab Workflow Coverage, OQ-nn jadi tab Open Questions & Gaps, metrik PRD dan alur lintas menu jadi bahan test case level Acceptance (UAT).
