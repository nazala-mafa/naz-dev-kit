# Template RTM: dari tabel requirement FSD ke RTM

Format RTM milik skill `project-sqa`: tab, kolom, nilai, dan siapa yang boleh menulis ditetapkan di
`project-sqa/references/rtm-schema.md`. Berkas ini **bukan format kedua**; isinya hanya apa yang dipasok FSD
ke format itu. Kalau berbeda, rtm-schema.md yang berlaku.

RTM dibangun oleh `project-sqa` mode `init` (`project-sqa/references/rtm-init.md`) setelah FSD disetujui,
bukan oleh `project-scoping`. Di scoping, berkas ini dipakai untuk memastikan tabel FSD bisa dipindahkan ke
RTM tanpa ditafsirkan ulang.

## Pemetaan ke RTM

| Di FSD | Jadi di RTM |
|---|---|
| Kolom ID | Requirement ID (tab Requirements Inventory) |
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

Kolom Requirements Inventory yang tidak ada di tabel ini tidak berasal dari FSD. Cara mengisinya (Clarity,
usulan skenario, teknik, level) ada di rtm-init.md; kolom otomatis dihitung rumus Sheet.

## Contoh

Baris di FSD, bab "Gudang", menu "Stok Barang" tanpa grup sidebar:

| ID | Fitur | Requirement | Prioritas |
|---|---|---|---|
| REQ-VAL-010 | Satu data per tanggal | Stok untuk rak dan tanggal yang sama ditolak dengan pesan di field tanggal. | High |

Di Requirements Inventory menjadi:

| Requirement ID | Modul | Menu Group | Menu | Fitur | Requirement Description | Requirement Type | Priority |
|---|---|---|---|---|---|---|---|
| REQ-VAL-010 | Gudang | - | Stok Barang | Satu data per tanggal | Stok untuk rak dan tanggal yang sama ditolak dengan pesan di field tanggal. | Data Validation | High |

Contoh ini hanya memuat kolom yang berasal dari FSD. Susunan kolom lengkap mengikuti header Sheet proyek.
