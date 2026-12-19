# ID dan keterlacakan

Satu ID dipakai dari FSD sampai RTM, test, dan UAT. Skema ini sama dengan `project-sqa/references/rtm-schema.md`.
Kalau skema RTM berubah, ubah keduanya.

## Format ID

| Pola | Arti | Dibuat di |
|---|---|---|
| `REQ-FUNC-nnn` | Requirement fungsional | FSD |
| `REQ-VAL-nnn` | Requirement validasi data | FSD |
| `REQ-BR-nnn` | Requirement aturan bisnis | FSD |
| `REQ-AUTH-nnn` | Requirement autentikasi, otorisasi, keamanan | FSD |
| `WF-nn` | Alur lintas menu | FSD bagian 3 |
| `OQ-nn` | Pertanyaan terbuka atau gap | FSD bagian akhir |
| `TC-<kode>-nnn` | Test case usulan | RTM (`project-sqa`) |
| `UAT-<kode>-nnn` | Test case penerimaan oleh pengguna bisnis | RTM (`project-sqa`) |

Cara memilih keluarga ada di **keluarga-id.md**. Nomor tiga digit, berurutan per keluarga, mulai 001, satu
deret untuk seluruh proyek. Modul tidak ada di ID; ia ada di hierarki FSD. Tidak ada ID di luar tabel ini.

## Aturan ID

- Tidak dipakai ulang, tidak diberi nomor ulang, tidak ada lubang yang "dirapikan".
- Requirement gugur: baris tetap ada, kolom Requirement diawali `[Dihapus <tanggal>]` dan alasannya. Test case yang menaut ke ID ini menjadi yatim dan harus ditangani lewat `project-sqa sync`.
- Makna berubah: tandai ID lama `[Diganti oleh REQ-xx-nnn]`, buat ID baru. Test lama dinilai ulang, bukan dianggap masih berlaku.
- Pindah keluarga (mis. VAL jadi BR karena salah pilih) termasuk makna berubah: ID lama diganti, bukan diubah awalannya di tempat.
- Penjelasan atau typo tanpa ubah makna: ubah di tempat.
- OQ yang sudah diputuskan: tulis keputusannya di PRD 9.2, ubah requirement terkait, jangan hapus barisnya.
- Proyek yang sudah punya ID bermodul (mis. `REQ-KD-001` di Peternakan): ID yang sudah terbit tidak diubah. Requirement baru memakai empat keluarga.

## Rantai keterlacakan

```
Brief (fitur) -> PRD (fitur per modul, aturan produk, metrik)
              -> FSD (menu, REQ-<keluarga>-nnn, WF-nn, OQ-nn)
              -> Desain (layar per menu)  -> Kode (route, permission, validasi)
              -> RTM (Requirements Inventory, Workflow Coverage, Open Questions & Gaps)
              -> Test case (TC-/UAT-) -> Hasil -> Sign-off UAT
```

Tiap kotak merujuk ID yang sama. Dokumen hilir tidak membuat requirement baru: kalau test atau desain
menemukan perilaku yang belum ada di FSD, itu `revisi` FSD atau OQ baru.

## Pemetaan ke RTM

| Di FSD | Jadi di RTM |
|---|---|
| Bab modul | Modul |
| Judul grup di sidebar | Menu Group (`-` bila tanpa grup) |
| Bagian menu (x.y) | Menu |
| Kolom Fitur | Fitur |
| Kolom Requirement | Requirement Description |
| Kolom Prioritas | Priority |
| Keluarga pada ID (FUNC, VAL, BR, AUTH) | Requirement Type (Functional, Data Validation, Business Rule, Authorization) |
| Baris WF-nn | Tab Workflow Coverage |
| Baris OQ-nn | Tab Open Questions & Gaps |
| Metrik dan aturan produk PRD | Bahan test case level Acceptance (UAT) |

Kolom Clarity, usulan skenario, teknik, dan level diisi saat membangun RTM (`project-sqa`), bukan di FSD.
Requirement yang masih bergantung OQ akan berstatus Needs Clarification di RTM.
