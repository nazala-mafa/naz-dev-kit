---
name: ui-ux
description: Merancang UI/UX aplikasi admin sesuai selera visual dan stack yang dipilih proyek. Gunakan saat diminta mendesain layar, alur pengguna, komponen, mockup, design system, atau memperbaiki tampilan aplikasi.
---

> Skill oleh Naz · naz-dev-kit v0.28.0

# UI/UX

## Sebelum mendesain, baca:
- **references/ui-design-system-selaras.md**: wajib untuk proyek Inertia + React + TypeScript, apa pun bahasa backend-nya. Standar desain sistem (token, komponen, pola halaman); file itu sumber kebenaran. Susun layar dari komponen yang sudah ada, jangan merakit ulang. Next.js: baca bersama stack-nextjs.md, yang menetapkan bagian mana yang berlaku. Frontend lain: jalur "Design system untuk frontend lain" di stack.md.
- **references/stack.md**: wajib. Indeks stack; pakai stack yang dipilih proyek (`docs/fondasi.md`, FND-13). Desain harus bisa dibangun dengan kemampuan yang tercantum di sana.
- **references/format-desain-sistem.md**: wajib. Konvensi variabel palet, profil gaya per proyek, dan personalisasi tampilan oleh pengguna.
- **references/selera-visual.md**: warna, tipografi, gaya yang disukai dan dihindari.
- **references/gali-selera.md**: saat Selaras tidak cukup atau pengguna sulit menjelaskan gaya yang diinginkan.
- **references/surface.md**: saat aplikasi punya lebih dari satu surface (publik, frontend, panel tenant, panel platform; FND-08). Satu surface: lewati.
- **references/komponen.md**: saat membuat tombol, form, tabel, card, navigasi.
- **references/contoh-bagus.md**: saat butuh arah gaya atau pembanding.

## Alur kerja

0. **Tentukan profil gaya**: Selaras (bawaan) atau profil baru (`docs/selera-visual.md` proyek bila ada; belum ada, gali lewat gali-selera.md); tulis ke file token (variabel palet) sebelum menyentuh komponen.
1. **Pahami pengguna & tugas utama.** Tuliskan 1 kalimat: siapa pengguna dan apa yang paling sering mereka lakukan.
2. **Alur layar dulu, visual belakangan.** Buat daftar layar dan perpindahannya sebelum menyentuh warna.
3. **Desktop-first untuk aplikasi admin** (tabel lebar, form dua panel); pastikan tetap terpakai di layar sempit. Mobile-first hanya untuk aplikasi yang memang dipakai di ponsel (mis. halaman publik, aplikasi pelanggan).
4. **Lengkapi semua state**: kosong, loading, error, sukses.
5. **Pakai komponen standar.** Tabel, select, judul halaman, form, toast, dan hover mengikuti design system proyek (ui-design-system-selaras.md, ditambah stack-nextjs.md untuk Next.js, atau `docs/desain-sistem.md` untuk frontend lain). Elemen baru berarti komponen baru plus contohnya di halaman Desain Sistem.
6. **Output** berupa kode yang langsung bisa dipakai di stack proyek (lihat file stack proyek), bukan sekadar deskripsi.

## Prinsip

- Sederhana dan jelas lebih penting daripada keren. Kurangi elemen, bukan tambah.
- Satu aksi utama per layar, tonjolkan dengan jelas.
- Teks antarmuka dalam bahasa Indonesia yang natural dan singkat.
- Kalau sebuah ide desain di luar kemampuan di file stack proyek, sebutkan dan tawarkan alternatif yang lebih sederhana.
