# Diagram alur fase

Ringkasan visual urutan fase, gerbang, dan jalur perubahan. Aturan tiap gerbang ada di SKILL.md; gerbang Fase 4 diperinci di `gerbang-fase-4.md`.

```mermaid
flowchart TD
    A([Permintaan proyek]) --> F0

    subgraph PR["Perancangan"]
    direction TB

    subgraph F0["Fase 0 · Ask — project-ask"]
        direction TB
        K1["Pertanyaan inti + default<br/>docs/ask/jawaban.json"] --> K2["docs/fondasi.md"]
    end

    F0 --> G0{{"Gerbang 0<br/>Pertanyaan inti non-bisnis terjawab,<br/>fondasi disetujui dan terkunci"}}
    G0 -->|belum| F0
    G0 -->|lulus| F1

    subgraph F1["Fase 1 · Scoping — project-scoping"]
        direction TB
        B1[Brief + estimasi] --> B2[PRD] --> B3["FSD<br/>REQ-FUNC/VAL/BR/AUTH, WF, OQ"]
    end

    F1 --> G1{{"Gerbang 1<br/>Brief, PRD, FSD disetujui"}}
    G1 -->|belum| F1
    G1 -->|lulus| INIT["project-sqa init<br/>RTM + test case usulan dari FSD"]
    G1 -->|lulus| F2

    subgraph F2["Fase 2 · UI/UX — ui-ux"]
        direction TB
        U1[Alur layar] --> U2[Mockup + komponen]
    end

    F2 --> G2{{"Gerbang 2<br/>Layar utama disetujui"}}
    G2 -->|belum| F2
    end

    G2 -->|lulus| F3

    subgraph PB["Pembangunan"]
    direction TB

    subgraph F3["Fase 3 · Implementasi — laravel-backend + ui-ux"]
        direction TB
        I1["Bangun satu fitur<br/>backend + halaman"] --> I2["project-sqa write + run<br/>test per fitur"]
        I2 --> I3["project-sqa report<br/>isi RTM"]
        I3 -->|fitur berikutnya| I1
    end

    INIT -.->|RTM jadi acuan test| F3
    F3 --> G3{{"Gerbang 3<br/>Semua requirement Critical dan High<br/>sudah diimplementasi"}}
    G3 -->|belum| F3
    G3 -->|lulus| F4

    subgraph F4["Fase 4 · QA & rilis — project-sqa"]
        direction TB
        Q1["sync<br/>selisih RTM vs test"] --> Q2["run<br/>regresi penuh + test alur WF"]
        Q2 --> Q3["triage<br/>bug, test salah, requirement usang"]
        Q3 -->|bug| Q4["fix(OQ-xx)"]
        Q4 --> Q2
        Q3 -->|lolos| Q5["uat<br/>sign-off pengguna bisnis"]
        Q5 --> Q6[Checklist rilis]
        Q6 --> Q7["report<br/>tabel gerbang 11 kriteria"]
    end

    F4 --> G4{{"Gerbang 4<br/>11 kriteria lulus"}}
    G4 -->|belum| F4
    G4 -->|lulus| R([Rilis])

    end

    Q3 -->|requirement berubah atau improvement| REV["project-scoping revisi<br/>ID diganti, gerbang terdampak dibuka lagi"]
    REV --> G1
    G4 -->|waiver hanya oleh pengguna,<br/>tidak untuk Critical| R
```

## Siklus per item di Fase 3

Satu item = satu requirement FSD, atau satu fitur kecil. Kerjakan satu item sampai selesai sebelum mengambil berikutnya. "Otomatis" berarti langkah yang hasilnya ditentukan perintah (test, lint, merge), bukan penilaian agen.

```mermaid
flowchart TD
    R["ready · pengguna"] -->|kriteria terima jelas| P["plan · agen"]
    P -->|rencana| C["code · agen, di branch atau worktree"]
    C -->|commit| V["verify · otomatis: test + lint"]
    V -->|lulus| RV["review · agen dengan konteks bersih"]
    RV -->|tanpa temuan blokir| AC["accept · pengguna"]
    AC -->|disetujui| D["done · merge + RTM diperbarui"]

    V -.->|gagal, maks. 3×| C
    RV -.->|temuan blokir, maks. 3×| C
    V -.->|3× gagal| B["blocked · pengguna diberi tahu"]
    RV -.->|3× gagal| B
    C -.->|requirement ambigu| B
    B -.->|requirement diperjelas| R
```

Agen tidak mengubah requirement sendiri. Reviewer memeriksa bahwa test memang menguji kriteria terima. Versi ringkas: ready → code → verify → accept → done.

## Cara membaca

- Perancangan (Fase 0-2) menentukan apa yang dibangun; Pembangunan (Fase 3-4) membuatnya jalan, teruji, dan rilis.
- Fase 0 (Ask) memutuskan fondasi non-bisnis (stack, lingkungan, login, hosting, uji); pertanyaan bisnis dan data ditanyakan di awal brief lewat `project-ask bisnis`. Mengubah fondasi yang sudah terkunci lewat `project-ask revisi`, dengan daftar dampak ke gerbang yang terbuka lagi.
- Garis putus-putus: `init` dijalankan setelah FSD disetujui, bersamaan dengan Fase 2; RTM-nya dipakai di Fase 3.
- Bug ditangani di dalam Fase 4. Perubahan requirement, improvement, dan fitur baru keluar lewat `revisi`, lalu melewati gerbang lagi.
