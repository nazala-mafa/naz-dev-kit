# Changelog

## v0.28.0 · 2026-12-30
- `project-ask`: opsi dan default FND-14 (lingkungan) mengikuti stack di FND-13, termasuk di form situs lokal; default FND-16 tidak lagi menyebut `decimal(15,2)` (#37). Golang dan stack lainnya tidak punya default lingkungan.
- `ui-ux`: `references/stack-nextjs.md` (shadcn/ui + Tailwind) beserta bagian Selaras yang berlaku; FND-30 tidak menawarkan Selaras untuk stack yang tidak didukung (#38). Belum diuji di proyek nyata.
- `coder-monolith`: contoh Server Action Next.js tidak lagi memakai `redirect()`; action mengembalikan path, form menampilkan toast sukses lalu `router.push`, selaras dengan `stack-nextjs.md`.
- `project-ask` `kunci` mencatat ada tidaknya alat test (belum ada menjadi OQ), dan `project-sqa` memberi usulan alat per stack (#39). Belum diuji di proyek nyata.
- Baris kredit semua skill dinaikkan ke v0.28.0.

## v0.27.0 · 2026-12-30
- Otorisasi data untuk basis data yang diakses dari browser (#36): pertanyaan inti FND-48 (pendaftaran akun) dan FND-49 (siapa boleh menulis), butir periksa RLS, Storage, dan signup di `cek-gap.md`, serta test tolak-tulis di `conventions-to-verify.md`.
- Issue bersusun (#40): FND-50 (susunan issue), induk dan sub-issue di mode `paket`, kolom `Induk` di `docs/paket-kerja.md`, dan kolom `Issue` di Feature Tracker.
- Baris kredit semua skill dinaikkan ke v0.27.0.
- Belum diuji di proyek nyata.

## v0.26.1 · 2026-12-30
- `project-sqa`: contoh rumus di `feature-tracker.md` dan `tautan-filter.md` memakai pemisah `;`; rumus `Jumlah Fitur` dan `Status` berkoma menghasilkan `#ERROR!` di locale `in_ID`. Satu catatan locale berlaku untuk semua rumus. Locale lain dan rumus lewat impor CSV belum diuji.
- Baris kredit semua skill dinaikkan ke v0.26.1.

## v0.26.0 · 2026-12-30
- `project-sqa`: `references/tautan-filter.md`, tautan filter, hapus filter, dan lompat baris untuk Feature Tracker dan RTM, beserta cara memasangnya karena tidak ikut impor CSV (#34). Belum diuji di Google Sheets.
- `project-sqa`: tab RTM memakai warna yang sama dengan kolom sumbernya.
- Baris kredit semua skill dinaikkan ke v0.26.0.

## v0.25.0 · 2026-12-30
- `project-sqa`: `references/dropdown.md`, kolom bernilai tetap di Feature Tracker dan RTM dibuat dropdown gaya Panah dengan warna per nilai, beserta cara memasangnya setelah impor CSV (#31).
- `project-sqa`: Feature Tracker memakai tab `Progress Fitur` (kolom `ID Halaman`) dan `Progress Halaman` (menggantikan `Progres`), dengan jumlah fitur dan status halaman berumus (#32). Tracker lama tidak ditimpa tanpa diminta. Rumus belum diuji di Google Sheets.
- Baris kredit semua skill dinaikkan ke v0.25.0.

## v0.24.0 · 2026-12-30
- `coder-monolith`: `references/tenancy.md`, isolasi data antar tenant (bawaan satu database + kolom tenant, akses admin platform "Tidak", cara membuktikan dengan test lintas tenant), dan bagian "Tenancy" di ketiga file stack. Belum diuji di proyek nyata.
- `ui-ux`: `references/surface.md` untuk aplikasi dengan lebih dari satu surface.
- `project-scoping`: template FSD memuat tabel surface (2.1), isi tenancy (2.2), dan baris "Surface:" per menu.
- `project-sqa`: uji akses per surface dan isolasi tenant, tanpa kolom RTM baru.
- Proyek satu surface dan satu pemilik data tidak berubah.
- Baris kredit semua skill dinaikkan ke v0.24.0.

## v0.23.0 · 2026-12-30
- `project-sqa`: mode `tracker` dan `references/feature-tracker.md`, template Feature Tracker (daftar fitur dan progres) dengan tab `Progres`, `Rekap`, dan `Akses` opsional.
- Baris kredit semua skill dinaikkan ke v0.23.0.

## v0.22.1 · 2026-12-30
- `project-scoping`: `estimasi.md` menyatakan Google Sheet proyek opsional; tanpa sheet, hitung di brief.
- `project-scoping`: contoh di `estimasi-nilai-awal.md` dibulatkan per fitur (F = 101,5; total 190,5 poin).
- `CLAUDE.md`: butir "Yang masih harus dikerjakan" yang sudah selesai dihapus.
- Baris kredit semua skill dinaikkan ke v0.22.1.

## v0.22.0 · 2026-12-30
- `project-execution`: `putaran-fitur.md` mengatur alat test di langkah Siapkan, persetujuan rencana, waktu branch dan commit, perubahan kecil, revisi requirement sebelum Code, pengisi RTM, status `Menunggu penerimaan`, aturan Preview, dan peringatan perintah yang menghapus data.
- `coder-monolith`: cek Next.js + Supabase memakai `supabase migration up`; `supabase db reset` hanya bila database tidak dipakai atau disetujui.
- `project-sqa`: `triage` menambah kelas cacat UX tanpa requirement.
- `ui-ux`: jalur design system untuk frontend selain Inertia (`docs/desain-sistem.md`).
- `git-convention`: status paket `Menunggu penerimaan`.
- Baris kredit semua skill dinaikkan ke v0.22.0.

## v0.21.2 · 2026-12-30
- `ui-ux`: `gali-selera.md` menambah penetapan warna dasar (logo atau 3 hue), pemetaan pasangan kata ke token, 3 arah awal sebagai cadangan saat pengguna tanpa acuan, lokasi HTML perbandingan, serta syarat kunci (kontras AA, mode gelap bila FND-31 = Ya, batas 5 putaran lalu OQ).
- Baris kredit semua skill dinaikkan ke v0.21.2.

## v0.21.1 · 2026-12-30
- `git-convention`: checklist di deskripsi PR menjadi opsional dan secara bawaan tidak ditulis; dipakai bila diminta atau diputuskan di `docs/konvensi-proyek.md`.
- Templat PR repo ini tidak lagi memuat "Checklist sign-off".
- CI "Checklist PR terisi": hanya memeriksa kotak di bawah judul yang memuat "Checklist"; PR tanpa checklist lulus.
- Baris kredit semua skill dinaikkan ke v0.21.1.

## v0.21.0 · 2026-12-30
- `project-execution`: `references/putaran-fitur.md`, putaran per fitur di Fase 3 (siapkan, rencana, code, test, preview, debug maksimal 3 kali, selesai) dengan penerimaan pengguna tiap fitur. Fase 3 dan 4 tetap terpisah.
- Gerbang 3 diperketat: semua requirement Critical dan High sudah diimplementasi dan test fiturnya lulus. Syarat masuk Fase 4, diagram alur, dan panduan cepat mengikuti.
- Baris kredit semua skill dinaikkan ke v0.21.0.

## v0.20.2 · 2026-12-30
- `coder-monolith`: `references/stack-nextjs-supabase.md` memuat konvensi validasi form dan pesan galat (skema tunggal client dan server, konversi angka, pesan per field dengan atribut ARIA, pemetaan galat server ke field, pemeriksaan `error` Supabase, batas berkas) beserta contoh kode.
- Baris kredit semua skill dinaikkan ke v0.20.2.

## v0.20.1 · 2026-12-29
- `project-execution`: `references/checklist-rilis.md` memuat butir periksa soal pendaftaran akun, hak tulis database dan storage, kunci rahasia, isian bawaan di form, port layanan lokal, galat simpan/hapus/unggah, aturan hapus data, serta env dan gambar di produksi. Penanda `TODO` dihapus.
- Baris kredit semua skill dinaikkan ke v0.20.1.

## v0.20.0 · 2026-12-29
- `project-scoping`: mode baru `proposal` dengan `references/template-proposal.md`, penawaran untuk pemilik usaha tanpa istilah teknis; data yang kosong ditandai `[PERLU DIISI]`, total biaya, termin, dan jadwal diperiksa.
- `project-scoping`: `references/template-rtm.md`, pemetaan tabel requirement FSD ke format RTM milik `project-sqa`. Pemetaan dipindahkan dari `id-dan-keterlacakan.md`; rujukan di `project-sqa` mengikuti.
- Pedoman penulisan dokumen di `project-scoping/references/pedoman-penulisan.md`, dirujuk `project-scoping`, `project-ask` (fondasi), dan `project-sqa` (UAT).
- Baris kredit semua skill dinaikkan ke v0.20.0.

## v0.19.0 · 2026-12-29
- BREAKING: skill `laravel-backend` menjadi `coder-monolith` (`/naz-dev-kit:coder-monolith`), skill implementasi aplikasi monolit lintas stack. Panduan Laravel (PHP) dan Laravel for Rust dipertahankan.
- `coder-monolith`: panduan baru `references/stack-nextjs-supabase.md` (App Router, client Supabase, kunci publishable dan secret, RLS tabel dan Storage, pendaftaran akun, migrasi SQL, validasi, test tolak-tulis, verifikasi).
- `coder-monolith`: uji minimal mencakup percobaan oleh pihak yang tidak berhak; stack di luar tabel dicatat dulu di `docs/konvensi-proyek.md`.
- `project-ask`: FND-13 menambah opsi Next.js + Supabase.
- `ui-ux`: stack tanpa panduan UI mengikuti jalur `docs/stack-ui.md`.
- Baris kredit semua skill dinaikkan ke v0.19.0.

## v0.18.5 · 2026-12-29
- `git-convention`: setelah PR di-merge, branch asal yang tidak terpakai langsung dihapus; branch berumur panjang dikecualikan.
- Baris kredit semua skill dinaikkan ke v0.18.5.

## v0.18.4 · 2026-12-28
- `git-convention`: aturan judul issue diperjelas (pernyataan, maksimal 72 karakter, bukan pertanyaan).
- Baris kredit semua skill dinaikkan ke v0.18.4.

## v0.18.3 · 2026-12-28
- `git-convention`: issue `feat` wajib merujuk ID requirement; `fix` menyebut ID yang dilanggar atau OQ.
- `project-execution`: siklus per item di Fase 3 dikeluarkan dari diagram alur, karena mengatur pembagian kerja agen dan bukan metode.
- `git-convention`: syarat item layak dikerjakan (`ready`) di mode `paket`.
- Baris kredit semua skill dinaikkan ke v0.18.3.

## v0.18.2 · 2026-12-28
- `project-execution`: diagram alur fase dikelompokkan menjadi Perancangan dan Pembangunan, ditambah siklus per item di Fase 3.
- Baris kredit semua skill dinaikkan ke v0.18.2.

## v0.18.1 · 2026-12-24
- `ui-ux`: label antarmuka memakai Title Case; kalimat tetap hanya kapital di awal.
- `ui-ux`: pilihan yang merujuk data master memakai `SearchableSelect` di form apa pun: bisa dicari, tambah cepat di dalam daftar, dan opsi bisa dihapus.
- `ui-ux`: tombol tambah baris pada repeater berada di pojok kanan atas header kartu.
- Baris kredit semua skill dinaikkan ke v0.18.1.

## v0.18.0 · 2026-12-23
- Plugin disiapkan untuk pemakai umum: "Naz" sebagai pelaku diganti "pengguna" (kredit dan nama penulis tetap). Istilahnya dicatat di `glosarium.md`.
- Stack dipilih per proyek: FND-13 tidak lagi punya default, dengan opsi Laravel for Rust, Laravel (PHP), atau lainnya. Frontend lain dicatat di `docs/stack-ui.md` proyek.
- `ui-ux`: panduan UI berlaku untuk Inertia React TypeScript apa pun bahasa backend-nya; file stack menjadi `stack-inertia-react.md`. FND-13 menambah opsi Golang.
- `project-ask`: default uang (FND-16) menjadi `decimal(15,2)`, selaras dengan konvensi backend.
- `project-scoping`: estimasi memuat hitungan relasi, SSO menurut jenis (A8-A10), daftar integrasi yang ditanyakan, dan desain UI sebagai jenis pekerjaan tersendiri (G1). Bagian "Poin per proyek" yang tertulis ganda dihapus.
- `ui-ux`: `design-system-selaras.md` diganti nama menjadi `ui-design-system-selaras.md`.
- `project-scoping`: nilai estimasi ditinjau berdasarkan pengalaman dan ditandai belum terukur; penanda `TODO` dihapus.
- Pesan yang diawali `ask:` dijawab singkat; boleh membaca berkas, tanpa mengubah berkas atau menjalankan perintah dan skill (`hooks/sikap-kerja.md`).
- Penanda `TODO Naz` menjadi `TODO`.
- `ui-ux`: `gali-selera.md`, langkah menggali selera visual (pasangan kata dan perbandingan A/B satu atribut per putaran).
- Baris kredit semua skill dinaikkan ke v0.18.0.

## v0.17.2 · 2026-12-23
- `references/glosarium.md`: glosarium bawaan plugin, berisi istilah acuan menurut asalnya (bawaan, proyek, titipan, sesi, lokal) dan padanan Inggrisnya.
- `ui-ux`: rujukan ke repo pribadi dilepas; `contoh-bagus.md` diisi pola acuan per jenis layar dengan contoh yang umum dikenal. Aturannya dicatat di `CLAUDE.md`.
- Baris kredit semua skill dinaikkan ke v0.17.2.

## v0.17.1 · 2026-12-23
- `project-sqa`: `conventions-to-verify.md` dibuat umum. Berisi butir yang diperiksa dengan contoh netral; nilainya dibaca dari proyek.
- `project-sqa`: `env-gotchas.md` dibuat umum; detail lingkungan dibaca dari dokumentasi proyek.
- `project-sqa`, `project-scoping`, `git-convention`: sisa konteks SPMS dilepas. Contoh memakai domain netral; tool dan perintah test dibaca dari proyek.
- Baris kredit semua skill dinaikkan ke v0.17.1.

## v0.17.0 · 2026-12-23
- `project-scoping`: `estimasi.md` disusun ulang menjadi tiga lapis (per proyek, per fitur, pemicu tambahan), dengan daftar periksa aktivitas, design system, jenis uji, pihak ketiga, dan pemisahan waktu tunggu. Estimasi memakai effort point, bukan satuan waktu, dengan CRUD dasar (5,5 poin) sebagai acuan dan daftar jenis pekerjaan A1–E6. `estimasi.md` hanya memuat metode hitung (acuan, pengali, buffer menggantikan 20% rata, pekerjaan per proyek). Nilai bawaan sementara ada di `estimasi-nilai-awal.md`; Google Sheet hanya alat hitung opsional.
- `project-scoping`: langkah estimasi dan template brief disesuaikan.
- Dasar plugin ada di dalam plugin: `design-system-selaras.md` menjadi sumber kebenaran, repo `laravel-rust-pos` hanya contoh penerapan. Aturan dicatat di `CLAUDE.md`.
- Baris kredit semua skill dinaikkan ke v0.17.0.

## v0.16.0 · 2026-12-22
- `laravel-backend`: `konvensi.md` dibuat agnostik bahasa/framework. Penerapan dan cek sebelum selesai dipisah ke `stack-laravel-php.md` dan `stack-laravel-rust.md`.
- Uang menjadi `decimal(15,2)` (sebelumnya integer rupiah di konvensi, `decimal(12,2)` di design system). Transaksi tidak dihapus, pakai status batal/void.
- Konvensi plugin: pola proyek yang bertentangan harus dikonfirmasi, tidak diikuti atau ditimpa otomatis. Keputusan dicatat di `docs/konvensi-proyek.md` proyek.
- `laravel-backend`: panduan baru `references/cek-gap.md`, dengan ukuran dampak migrasi (kecil/sedang/besar) dan pilihan proyek, plugin untuk kode baru, atau plugin beserta migrasi.
- Baris kredit semua skill dinaikkan ke v0.16.0.

## v0.15.0 · 2026-12-22
- Form Ask di situs lokal: bagian pertanyaan kini berupa tab (bukan collapsible). Tiap tombol tab menampilkan indikator `terjawab/total` (status dijawab atau default, pertanyaan bersyarat yang tersembunyi tidak dihitung) dan berubah hijau saat lengkap.
- Daftar proyek dan detail proyek menampilkan full path folder proyek (`path` di `/api/proyek` dan `/api/pertanyaan`).
- Baris kredit semua skill dinaikkan ke v0.15.0.

## v0.14.0 · 2026-12-20
- `project-ask`: pertanyaan dipisah dua ranah lewat field `ranah` di `pertanyaan.json`. **non-bisnis** (26 pertanyaan: stack, lingkungan, login, hosting, uji, tampilan, proses) ditanyakan di awal dan menjadi syarat Gerbang 0. **bisnis** (21 pertanyaan: jenis, skala, surface, tenancy, peran, integrasi, UAT, batas, dan semua soal data: data sensitif, audit, migrasi, impor-ekspor, data kritis, aturan hapus, unggah berkas) ditanyakan setelah Gerbang 0 lewat mode baru `bisnis`, dipanggil di awal `project-scoping brief`.
- FND-01 dipersempit jadi nama proyek; masalah bisnis pindah ke FND-47 (bisnis).
- `jawaban.json`: tambah `terkunci_bisnis`. `fondasi.md`: bagian Keputusan non-bisnis dan Keputusan bisnis.
- Form situs lokal: dua kelompok (teknis dan proses, bisnis dan data), kemajuan dan kunci per ranah.
- Orkestrator, alur fase, dan panduan cepat menyesuaikan Gerbang 0.
- Baris kredit semua skill dinaikkan ke v0.14.0.

## v0.13.0 · 2026-12-20
- Form Ask di situs dokumentasi lokal: halaman **Proyek** (`proyek.html`) berisi daftar proyek dengan kemajuan (pertanyaan inti, fase aktif dari `docs/status.md`, status kunci) dan form 46 pertanyaan per bagian. Per pertanyaan: simpan jawaban, pakai default (hanya non-inti), atau tunda. Pertanyaan bersyarat muncul sesuai jawaban, bentuk pertanyaan mengikuti tipe (teks, pilih, ya-tidak, multi, matriks).
- `scripts/build-docs.py`: endpoint `GET /api/proyek`, `GET /api/pertanyaan`, `POST /api/jawaban`. Hanya menulis `docs/ask/jawaban.json` di proyek terdaftar. Pengaman: bind 127.0.0.1, cek Host dan Origin, token per sesi, validasi nilai terhadap `pertanyaan.json`, tulis atomik, hash `rev` untuk bentrok dengan sesi Claude (409), berkas terkunci ditolak (423), jalur di luar folder proyek ditolak.
- Daftar proyek di `~/.config/naz-dev-kit/proyek.json` (di luar repo). Perintah: `--tambah-proyek NAMA PATH`, `--daftar-proyek`, `--hapus-proyek NAMA`.
- `project-ask`: FND-14 jadi tipe `matriks` (basis data, cache, antrean, sesi, penyimpanan berkas, email untuk dev, test, produksi) dengan default usulan; hasilnya menjadi bagian Lingkungan di `fondasi.md`. FND-38 disederhanakan jadi ya/tidak.
- Sidebar dokumentasi: judul "Skill" di atas daftar skill.
- Baris kredit semua skill dinaikkan ke v0.13.0.

## v0.12.0 · 2026-12-20
- Tambah skill `project-ask`: tahap Ask (Fase 0) sebelum Plan, untuk memutuskan fondasi proyek: jenis aplikasi, surface, tenancy, stack, autentikasi, data, integrasi, hosting, dan pengujian. Mode `tanya`, `kunci`, `revisi`.
- `project-ask/references/pertanyaan.json`: 46 pertanyaan terstruktur (id `FND-nn`, 12 bagian, 15 pertanyaan inti, default untuk sisanya, pertanyaan bersyarat untuk multi-tenant, daftar skill pembaca). Sumber tunggal untuk skill dan, nanti, form di situs lokal.
- `project-ask/references/format-fondasi.md`: format `docs/ask/jawaban.json` (status `dijawab`/`default`/`ditunda`) dan `docs/fondasi.md`, serta aturan revisi setelah terkunci.
- Orkestrator: tambah Fase 0 dan Gerbang 0 (nomor Fase 1 sampai 4 tidak berubah). `docs/status.md` memakai fase 0 sampai 4. Diagram `alur-fase.md`, `mulai-proyek`, dan panduan cepat disesuaikan.
- `project-scoping brief` membaca `docs/fondasi.md` dan tidak menanyakan ulang yang sudah terjawab.
- Baris kredit semua skill dinaikkan ke v0.12.0.

## v0.11.0 · 2026-12-20
- Tambah hook `SessionStart` (`hooks/hooks.json`) yang menyuntikkan `hooks/sikap-kerja.md` ke tiap sesi: jangan sekadar mengiyakan; kritisi permintaan yang lemah, berisiko, atau berlebihan, beri rekomendasi konkret, lalu ikuti keputusan akhir Naz. Satu sumber untuk semua skill, termasuk yang dipanggil langsung.
- Baris kredit semua skill dinaikkan ke v0.11.0.

## v0.10.0 · 2026-12-20
- Tambah skill `git-convention`: konvensi Git dengan lima template di `references/`: `branch.md` (`<tipe>/<slug>`), `commit-title.md` (`tipe(scope): deskripsi`), `commit-message.md` (isi, catatan kaki, cara membagi commit), `pull-request.md`, `issue.md`. Mode memakai penamaan dari daftar pertimbangan Naz (`branch`, `commit-title`, `commit-message`, `pull-request`, `issue`).
- `git-convention` mode `paket`: memetakan FSD ke issue (satu menu = satu issue; fondasi, WF, dan OQ punya issue sendiri; tiap ID requirement di tepat satu issue), urutan dependensi, tabel `docs/paket-kerja.md`, template issue paket, keterlacakan ke branch/commit/PR, dan penanganan saat FSD direvisi. Detail di `references/issue-dari-fsd.md`.
- Aturan keras: keluaran berupa teks; commit, push, PR, dan issue dijalankan hanya bila diminta; tidak di branch default; tidak `--no-verify` atau force push ke branch bersama; tidak meng-commit rahasia.
- `project-sqa/references/git-flow.md` menunjuk ke skill git untuk aturan umum; yang khusus RTM/OQ tetap di sana.
- Baris kredit semua skill dinaikkan ke v0.10.0.

## v0.9.0 · 2026-12-20
- `project-sqa`: tambah mode `init`: membangun RTM dari FSD yang disetujui. Keluaran CSV per tab di `docs/rtm/` (Requirements Inventory, Workflow Coverage, Open Questions, Test Case Inventory usulan); skill tidak menulis ke Sheet. Usulan skenario, teknik, dan level per keluarga ID. Detail di `references/rtm-init.md`, termasuk pemeriksaan jumlah sebelum diserahkan.
- `project-sqa report`: ditutup dengan tabel gerbang Fase 4.
- `project-execution`: tambah `references/gerbang-fase-4.md`: 11 kriteria terukur (sinkron, cakupan Critical/High, kegagalan, kejelasan, OQ, alur, regresi, UAT, checklist rilis), aturan waiver (hanya Naz; Critical tidak boleh di-waiver untuk cakupan), dan langkah setelah lulus. Gerbang di tabel orkestrator menunjuk ke berkas ini.
- `project-execution`: Fase 3 "Backend" jadi "Implementasi" (backend dan halaman per fitur, test per fitur lewat `project-sqa`); gerbang Fase 3 = semua requirement Critical dan High sudah diimplementasi. Tambah `references/alur-fase.md` berisi diagram mermaid semua fase.
- Baris kredit semua skill dinaikkan ke v0.9.0.

## v0.8.0 · 2026-12-19
- BREAKING: skill `prd-fsd` dilebur ke `project-scoping`. Mode `brief`, `prd`, `fsd`, `asbuilt`, `revisi`, `cek` ada di satu skill; referensi PRD/FSD (`template-prd.md`, `template-fsd.md`, `id-dan-keterlacakan.md`, `keluarga-id.md`, `kualitas-requirement.md`) pindah ke `project-scoping/references/`. `/naz-dev-kit:prd-fsd` tidak ada lagi.
- BREAKING: skill `rtm-test` diganti nama jadi `project-sqa` (isi dan mode tetap). Deskripsi dan judul menyebut SQA. `/naz-dev-kit:rtm-test` tidak ada lagi.
- Orkestrator: Fase 1 = `project-scoping` (brief, PRD, FSD); Fase 4 = `project-sqa` lalu checklist rilis, dengan gerbang Requirement Critical dan High Covered, UAT ditandatangani, checklist rilis lulus.
- Entri v0.7.0 di bawah memakai nama lama (`prd-fsd`, `rtm-test`) sebagai riwayat.
- Baris kredit semua skill dinaikkan ke v0.8.0.

## v0.7.0 · 2026-12-19
- Tambah skill `prd-fsd`: menyusun PRD dan FSD dari brief (Fase 1, setelah `project-scoping`), atau mendokumentasikan aplikasi yang sudah jadi (as-built). Mode `prd`, `fsd`, `asbuilt`, `revisi`, `cek`.
- `prd-fsd/references/`: `template-prd.md`, `template-fsd.md` (tabel requirement empat kolom, per menu), `id-dan-keterlacakan.md` (ID dan pemetaan ke RTM), `kualitas-requirement.md`, `keluarga-id.md`.
- ID requirement memakai empat keluarga penuh: `REQ-FUNC/VAL/BR/AUTH-nnn`, nomor satu deret per proyek, modul tidak di ID. `keluarga-id.md` menetapkan batas VAL vs BR (isian dan master statis = VAL; saldo, status, riwayat = BR; keunikan = VAL; efek antar menu = BR; kalimat campuran dipecah).
- `rtm-test/references/rtm-schema.md`: tabel format ID diselaraskan; ID bermodul ditandai khusus Peternakan.
- Sumber pola: PRD, FSD, dan RTM proyek Peternakan (SPMS). ID dan hierarki FSD sengaja sama dengan skema `rtm-test` supaya RTM dan UAT turun langsung dari FSD.
- Orkestrator: Fase 1 sekarang `project-scoping` lalu `prd-fsd`. `project-scoping` menunjuk ke `prd-fsd` setelah brief disetujui.
- Baris kredit semua skill dinaikkan ke v0.7.0.

## v0.6.0 · 2026-12-17
- Tambah skill `rtm-test`: testing aplikasi dengan RTM (Google Sheet) sebagai sumber kebenaran. Mode `sync`, `plan`, `write`, `run`, `triage`, `report`, `uat`.
- `rtm-test/references/`: `rtm-schema.md` (tab, kolom, ID, kolom yang boleh ditulis), `level-strategy.md`, `conventions-to-verify.md`, `env-gotchas.md`, `git-flow.md`.
- Belum ada: folder `workflows/` dan `templates/` (alur tiap mode masih ringkas di SKILL.md).
- Baris kredit semua skill dinaikkan ke v0.6.0.

## v0.5.1 · 2026-12-09
- `ui-ux`: pisahkan stack. `references/stack.md` jadi indeks stack; isi lama pindah ke `references/stack-laravel-rust-inertia-react.md`. Stack lain mengikuti pola `stack-<nama>.md`.

## v0.5.0 · 2026-12-09
- `ui-ux`: tambah `references/format-desain-sistem.md`: konvensi variabel palet CSS tiga lapis, profil gaya per proyek (satu format untuk banyak gaya), dan personalisasi tampilan oleh pengguna (font, palet, ukuran, jarak, mode).
- `ui-ux`: aturan kursor tangan untuk elemen yang bisa diklik; komponen tanpa nilai tetap (semua lewat token).
- `ui-ux`: SKILL.md menambah langkah "tentukan profil gaya"; `stack.md` mencatat penyimpanan preferensi tampilan; `selera-visual.md` ditandai sebagai profil Selaras.

## v0.4.0 · 2026-12-09
- `ui-ux`: tambah `references/design-system-selaras.md` (standar desain sistem dari implementasi Selaras POS) sebagai referensi wajib.
- `ui-ux`: standar dibatasi untuk Laravel for Rust + Inertia React; sumber kebenaran = repo `nazala-mafa/laravel-rust-pos` (bukan path lokal); alur kerja jadi desktop-first untuk admin.
- `ui-ux`: isi `stack.md`, `selera-visual.md`, `komponen.md` dengan nilai nyata (hapus TODO); SKILL.md mewajibkan memakai komponen standar.

## v0.3.0 · 2026-12-09
- BREAKING: konvensi penamaan baru, tanpa prefix `naz-` pada skill dan command. Panggil lewat namespace plugin: `/naz-dev-kit:ui-ux`, `/naz-dev-kit:project-execution`, `/naz-dev-kit:project-scoping`, `/naz-dev-kit:laravel-backend`, `/naz-dev-kit:mulai-proyek`, `/naz-dev-kit:catat`, `/naz-dev-kit:improve`.
- Referensi nama di README, CLAUDE.md, command, dan orkestrator disesuaikan.

## v0.2.0 · 2026-12-09
- Tambah mekanisme self-improvement: `/naz-catat` (tangkap ide ke `INBOX.md`) dan `/naz-improve` (olah inbox jadi perbaikan skill).
- Tambah `INBOX.md` dan `CHANGELOG.md`.
- Tambah `marketplace.json` (marketplace lokal `naz-local`).
- README: bagian "Alur improve". CLAUDE.md: keputusan alur improvement.

## v0.1.0
- Rilis awal: 4 skill (`naz-project-execution`, `naz-project-scoping`, `naz-ui-ux`, `naz-laravel-backend`) dan `/naz-mulai-proyek`.
