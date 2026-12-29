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

    subgraph F3["Fase 3 · Implementasi — coder-monolith + ui-ux"]
        direction TB
        I1["Siapkan satu fitur<br/>ID requirement + OQ"] --> I2["Rencana disetujui<br/>data, hak akses, test, branch"]
        I2 --> I3["Code<br/>backend + halaman"]
        I3 --> I4["Test<br/>project-sqa write + run"]
        I4 --> I5["Preview<br/>alur utama, kasus gagal, 360px"]
        I4 -->|gagal| I6["Debug: project-sqa triage"]
        I5 -->|gagal| I6
        I6 -->|maks. 3 kali| I3
        I6 -->|masih gagal| IB["Blocked<br/>lapor ke pengguna"]
        I5 -->|lolos| I7["Cek sebelum selesai<br/>project-sqa report"]
        I7 --> I8{"Pengguna menerima?"}
        I8 -->|belum| I3
        I8 -->|ya, fitur berikutnya| I1
    end

    INIT -.->|RTM jadi acuan test| F3
    F3 --> G3{{"Gerbang 3<br/>Semua requirement Critical dan High<br/>sudah diimplementasi<br/>dan test fiturnya lulus"}}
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

## Cara membaca

- Perancangan (Fase 0-2) menentukan apa yang dibangun; Pembangunan (Fase 3-4) membuatnya jalan, teruji, dan rilis.
- Fase 0 (Ask) memutuskan fondasi non-bisnis (stack, lingkungan, login, hosting, uji); pertanyaan bisnis dan data ditanyakan di awal brief lewat `project-ask bisnis`. Mengubah fondasi yang sudah terkunci lewat `project-ask revisi`, dengan daftar dampak ke gerbang yang terbuka lagi.
- Garis putus-putus: `init` dijalankan setelah FSD disetujui, bersamaan dengan Fase 2; RTM-nya dipakai di Fase 3.
- Fase 3 berputar per fitur; batas ulang dan syarat selesai ada di `putaran-fitur.md`.
- Bug ditangani di dalam fase tempat ditemukannya (Fase 3 per fitur, Fase 4 regresi). Perubahan requirement, improvement, dan fitur baru keluar lewat `revisi`, lalu melewati gerbang lagi.
