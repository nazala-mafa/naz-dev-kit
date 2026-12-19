---
name: prd-fsd
description: Menyusun PRD (apa dan mengapa) dan FSD (perilaku per menu, requirement ber-ID) dari brief yang sudah disetujui, atau mendokumentasikan aplikasi yang sudah jadi (as-built). Gunakan setelah brief disetujui, saat diminta "buat PRD", "buat FSD", "tulis spesifikasi fungsional", saat requirement berubah, atau sebelum desain UI, RTM, dan UAT dimulai.
---

> Skill oleh Naz · naz-dev-kit v0.7.0

# PRD dan FSD

PRD dan FSD adalah sumber requirement. Desain (`ui-ux`), backend (`laravel-backend`), RTM, test, dan UAT
semuanya turun dari ID requirement di FSD. Karena itu requirement harus bisa diuji dan ID-nya tidak boleh
berubah arti.

| Dokumen | Menjawab | Pembaca | Berkas |
|---|---|---|---|
| Brief | Apa yang diminta klien, berapa lama, berapa biaya | Klien | `docs/brief.md` (skill `project-scoping`) |
| PRD | Mengapa, untuk siapa, apa batasnya, bagaimana tahu berhasil | Pemilik produk, manajemen | `docs/prd.md` |
| FSD | Bagaimana tiap menu berperilaku, requirement apa yang harus dipenuhi | Developer, QA, analis | `docs/fsd.md` |

Baca **references/keluarga-id.md** (memilih FUNC, VAL, BR, atau AUTH) dan **references/kualitas-requirement.md**
sebelum menulis requirement pertama. Baca **references/template-prd.md**, **references/template-fsd.md**, dan
**references/id-dan-keterlacakan.md** saat langkahnya membutuhkan.

## Aturan keras

- Jangan memutuskan keputusan produk. Hal yang belum jelas jadi `OQ-nn` dengan usulan, bukan ditebak lalu ditulis sebagai fakta.
- Angka target (metrik, batas, SLA) hanya usulan sampai pemilik produk menyetujui. Tulis "usulan, perlu disetujui".
- ID requirement tidak dipakai ulang dan tidak diberi nomor ulang. Requirement yang gugur ditandai, bukan dihapus (lihat id-dan-keterlacakan.md).
- Jangan menulis requirement yang tidak bisa dinyatakan lulus atau gagal ("mudah dipakai", "cepat").
- Dokumen mengikuti kenyataan. Kalau desain atau kode menemukan perilaku baru, ubah FSD lewat mode `revisi`, jangan biarkan kode jadi satu-satunya catatan.
- Bahasa Indonesia. PRD tanpa istilah teknis; FSD boleh menyebut route dan nama permission.

## Mode

Tanpa argumen: cek `docs/`, lalu tawarkan mode yang paling mungkin berikutnya.

| Mode | Tujuan | Keluaran |
|---|---|---|
| `prd` | Susun PRD dari brief | `docs/prd.md` |
| `fsd` | Susun FSD dari PRD | `docs/fsd.md` (atau `docs/fsd/` bila besar) |
| `asbuilt` | Dokumentasikan aplikasi yang sudah jadi dari kodenya | PRD dan FSD berstatus as-built, plus daftar OQ |
| `revisi` | Ubah requirement setelah dokumen disetujui | Perubahan terlacak, daftar dampak ke desain, RTM, test |
| `cek` | Periksa konsistensi PRD, FSD, dan RTM | Daftar temuan, tanpa mengubah dokumen |

### prd
1. Baca `docs/brief.md`. Kalau belum ada atau belum disetujui, hentikan dan arahkan ke `project-scoping`.
2. Tanyakan sekaligus (maksimal 5) hal yang belum ada di brief: metrik keberhasilan, persona dan hak akses, aturan bisnis yang tidak boleh dilanggar, kebutuhan non-fungsional, urutan rilis.
3. Tulis `docs/prd.md` dengan template-prd.md. Brief dan PRD tidak boleh bertentangan. Kalau PRD menambah scope, tandai dan tanyakan apakah estimasi perlu direvisi.
4. Tutup dengan daftar keputusan terbuka dan minta persetujuan sebelum lanjut.

### fsd
1. Baca PRD yang sudah disetujui. Ambil daftar modul dan fitur, jadikan daftar menu (Modul > Menu Group > Menu).
2. Tunjukkan daftar menu (Modul > Menu Group > Menu) ke Naz untuk disetujui **sebelum** menulis isi. Struktur menu menentukan hierarki RTM.
3. Tulis FSD per menu dengan template-fsd.md: alamat, hak akses, aturan dan perilaku, tabel requirement.
4. Pecah aturan yang berlaku di banyak menu ke "Konvensi" dan "Requirement umum" supaya tidak ditulis berulang.
5. Tulis alur lintas menu (WF-nn) dan requirement lintas modul dan keamanan.
6. Jalankan `cek` sendiri sebelum menyerahkan. Serahkan modul demi modul kalau FSD besar, jangan sekaligus.

### asbuilt
Untuk aplikasi yang sudah ada tanpa dokumen (atau dokumennya sudah usang). Hasilnya cermin kode, bukan keinginan.
1. Mulai dari daftar route atau menu dan permission, bukan dari tebakan fitur.
2. Tulis perilaku sesuai kode. Kalau kode tampak salah, tulis perilakunya apa adanya, tambahkan Catatan "dugaan bug", dan buat OQ. Jangan diam-diam menulis perilaku yang seharusnya.
3. Tandai dokumen: "Spesifikasi mengikuti kode (as-built) per <tanggal>". Dugaan bug belum direproduksi sampai diuji.
4. Setelah Naz memutuskan arah tiap OQ, ubah requirement lewat `revisi`.

### revisi
1. Catat perubahan di `docs/status.md` (keputusan) dan di FSD (riwayat versi di bagian atas).
2. Requirement baru: ID berikutnya di modulnya. Requirement berubah makna: ID lama ditandai Diganti, ID baru dibuat. Typo atau penjelasan tanpa ubah makna: boleh diubah di tempat.
3. Laporkan dampak: layar yang perlu didesain ulang (`ui-ux`), migrasi atau route (`laravel-backend`), baris RTM dan test yang usang (`rtm-test` mode `sync`).
4. Perubahan scope: tanyakan apakah estimasi perlu direvisi (aturan orkestrator).

### cek
Periksa dan laporkan, jangan perbaiki diam-diam:
- Tiap fitur di PRD ada di FSD, tiap menu FSD punya minimal satu requirement.
- Tiap requirement punya ID unik, Fitur, kalimat yang bisa diuji, dan Priority.
- Keluarga ID sesuai keluarga-id.md: stok atau saldo bukan VAL, keunikan bukan BR, kalimat campuran sudah dipecah.
- Tiap WF-nn menyebut urutan, aktor, dan hasil yang bisa diperiksa.
- Tiap OQ yang disebut di requirement ada di daftar OQ, dan sebaliknya.
- Metrik PRD punya jalur uji (requirement atau WF yang membuktikannya).
- Kalau RTM sudah ada: ID di FSD dan RTM sama, tidak ada yatim di kedua sisi.

## Serah terima

- **`ui-ux`**: satu menu FSD = satu layar atau kelompok layar. Alamat, hak akses, dan aturan jadi masukan; desain tidak mengubah aturan. State kosong, loading, dan error dirancang di `ui-ux`, tetapi pesan validasi dan penolakan yang disebut FSD wajib tampil.
- **`laravel-backend`**: requirement dan permission jadi daftar kerja migrasi, route, dan validasi. Nama permission dan route mengikuti konvensi proyek (lihat FSD bagian Gambaran Sistem).
- **`rtm-test`**: RTM dibangun dari tabel requirement FSD. Hierarki Modul > Menu Group > Menu > Fitur dan ID diambil apa adanya; keluarga ID (FUNC, VAL, BR, AUTH) menjadi Requirement Type. WF-nn jadi tab Workflow Coverage, OQ-nn jadi tab Open Questions & Gaps, metrik PRD dan alur lintas menu jadi bahan test case level Acceptance (UAT).
