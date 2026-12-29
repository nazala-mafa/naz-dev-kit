# Panduan cepat

Plugin ini kelihatan rumit karena isinya banyak, tetapi pemakaiannya tiga jalur. Halaman ini memetakan "mau apa" ke "pakai apa".

## 1. Tiga jalur pakai

1. **Proyek baru atau lanjut proyek:** `/naz-dev-kit:mulai-proyek <ringkasan>`. Orkestrator `project-execution` mengatur urutan fase dan memanggil skill lain.
2. **Satu pekerjaan saja:** panggil skill spesialisnya langsung, tanpa menjalankan seluruh alur (misalnya "desain halaman login" langsung ke `ui-ux`).
3. **Ada ide perbaikan kit saat sedang mengerjakan proyek:** `/naz-dev-kit:catat "ide"`. Jangan edit skill di tengah proyek; olah nanti lewat `/naz-dev-kit:improve`.

## 2. Mau apa, pakai apa

| Kebutuhan | Skill | Mode atau berkas |
|---|---|---|
| Menjalankan proyek dari awal sampai rilis | `project-execution` | Fase 0 sampai 4, status di `docs/status.md` |
| Memutuskan fondasi proyek (jenis, surface, tenancy, stack, hosting) | `project-ask` | `tanya`, `kunci`, `revisi`; atau isi lewat form di halaman Proyek (`--serve`) |
| Brief, estimasi, harga | `project-scoping` | `brief` |
| Proposal untuk calon klien | `project-scoping` | `proposal` |
| PRD dan FSD (requirement ber-ID) | `project-scoping` | `prd`, `fsd` |
| Mendokumentasikan aplikasi yang sudah jadi | `project-scoping` | `asbuilt` |
| Requirement berubah | `project-scoping` | `revisi`, lalu `cek` |
| Desain layar, alur, komponen | `ui-ux` | Alur kerja di SKILL.md |
| Implementasi fitur (Laravel, Next.js + Supabase) | `coder-monolith` | `references/konvensi.md`, `references/stack-*.md` |
| RTM dari FSD | `project-sqa` | `init` |
| Test per requirement | `project-sqa` | `sync`, `plan`, `write`, `run` |
| Test gagal | `project-sqa` | `triage`, lalu `report` |
| Dokumen UAT | `project-sqa` | `uat` |
| Daftar fitur dan progres | `project-sqa` | `tracker` |
| Nama branch, judul dan pesan commit, PR, issue | `git-convention` | `branch`, `commit-title`, `commit-message`, `pull-request`, `issue`, `paket` |

## 3. Benang merahnya: ID requirement

Semua skill berpegang pada satu hal: **ID requirement di FSD** (`REQ-FUNC`, `REQ-VAL`, `REQ-BR`, `REQ-AUTH`).

```
Brief → PRD → FSD (ID requirement) → desain layar → kode → RTM → test → UAT
```

Desain, backend, RTM, test, dan UAT semuanya turun dari ID itu. Kalau bingung harus mulai dari mana, tanyakan: "requirement ID mana yang sedang saya kerjakan?"

## 4. Lima fase dan gerbangnya

| Fase | Skill utama | Lanjut bila |
|---|---|---|
| 0. Ask | `project-ask` | Pertanyaan inti non-bisnis terjawab, fondasi disetujui dan terkunci (bisnis dan data ditanya saat brief) |
| 1. Scoping | `project-scoping` | Brief, PRD, FSD disetujui |
| 2. UI/UX | `ui-ux` | Layar utama disetujui |
| 3. Implementasi | `coder-monolith`, `ui-ux`, `project-sqa` | Semua requirement Critical dan High sudah diimplementasi dan test fiturnya lulus |
| 4. QA dan rilis | `project-sqa` | 11 kriteria gerbang lulus |

Di Fase 3, satu fitur dikerjakan sampai selesai: siapkan, rencana, code, test, preview, debug (maksimal 3 kali), lalu kamu terima hasilnya.

Diagram lengkap ada di halaman Alur fase.

## 5. Dua hal yang berlaku di semua tempat

- **Sikap kerja** (kritis, bukan yes-man, beri rekomendasi) disuntikkan otomatis oleh hook `SessionStart` ke tiap sesi. Tidak perlu dipanggil.
- **Gaya komunikasi**: inti di awal, ringkas, satu rekomendasi, jujur soal kesalahan.
