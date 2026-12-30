# Cek gap konvensi: proyek vs plugin

Untuk proyek yang sudah punya kode. Dijalankan sebelum menulis kode pertama, hanya pada area yang akan disentuh.

## 1. Cek keputusan lama
Baca `docs/konvensi-proyek.md`. Baris yang sudah ada tidak ditanyakan lagi.

## 2. Baca pola proyek
Sumber, berurutan: `CLAUDE.md`/`AGENTS.md`, lalu konfigurasi (lint, test), migrasi terbaru, dan 2-3 fitur serupa.

## 3. Bandingkan
Bandingkan dengan konvensi.md dan file stack, per butir: penamaan, data (uang, hapus, status, migrasi, scope tenant), alur request (otorisasi, validasi, allowlist, letak logika, transaksi), pesan, cek sebelum selesai.

Yang dihitung gap: proyek melakukan hal yang **berbeda**. Bukan gap: proyek belum punya pola (pakai konvensi plugin). Pola proyek yang tidak konsisten dilaporkan sebagai gap, sebut kedua variannya.

### Otorisasi data yang diakses dari browser
Hanya bila basis data atau penyimpanan bisa diakses langsung dari browser (mis. Supabase). Aturannya di stack-nextjs-supabase.md ("RLS tabel", "Storage", "Pendaftaran akun"). Bandingkan dengan FND-48 dan FND-49 di `docs/fondasi.md`; belum dijawab: tanyakan.

- [ ] Tabel yang akan disentuh: RLS aktif, grant dan policy per operasi sesuai siapa yang boleh menulis. "Sudah login" tidak dianggap berhak bila pendaftaran terbuka.
- [ ] Bucket Storage yang akan disentuh: publik atau privat, policy per operasi, batas ukuran dan tipe.
- [ ] Setelan signup, sekali per proyek: pendaftaran email dan anonymous sign-ins sesuai keputusan. `supabase/config.toml` hanya menunjukkan setelan lokal; setelan proyek hosted yang tidak bisa dibaca dilaporkan "belum diperiksa".

Temuan di sini adalah celah keamanan, bukan sekadar beda gaya: laporkan sebelum menulis fitur, walaupun perbaikannya di luar tugas.

## 4. Ukur dampak migrasi
Sebelum bertanya, hitung per gap seberapa besar mengubah kode lama ke konvensi plugin. Hitung dari repo (cari pemakaiannya), jangan ditebak.

| Ukuran | Kriteria (ambil yang tertinggi) |
|---|---|
| Kecil | ≤ 5 file, tanpa perubahan skema atau data, perilaku tetap |
| Sedang | 6-20 file, atau migrasi skema tanpa konversi data |
| Besar | > 20 file, atau konversi data yang sudah ada, atau kontrak luar berubah (API, ekspor, integrasi) |

Sebut juga: jumlah file, tabel dan data terdampak, ada tidaknya test yang menjaga, risiko, dan apakah bisa bertahap.

## 5. Konfirmasi
Tampilkan sekali dalam satu tabel, lalu tunggu jawaban:

| Butir | Proyek (bukti file) | Plugin | Dampak migrasi | Rekomendasi |
|---|---|---|---|---|

Pilihan per butir:
1. **Proyek**: pola proyek dipertahankan, kode baru mengikutinya.
2. **Plugin, kode baru saja**: kode lama tetap. Akibatnya ada dua pola dalam satu codebase.
3. **Plugin, migrasi**: kode baru mengikuti plugin, kode lama diubah.

Rekomendasi bawaan: **proyek**. Usulkan migrasi bila pola proyek berisiko (mis. float untuk uang, data tenant tanpa scope) atau dampaknya kecil. Sebutkan alasannya.

## 6. Catat
Tulis ke `docs/konvensi-proyek.md` di proyek:

```markdown
# Konvensi proyek
Acuan kode di proyek ini. Mengalahkan konvensi naz-dev-kit.

| Butir | Pilihan | Aturan untuk kode baru | Kode lama | Tanggal |
|---|---|---|---|---|
| Uang | proyek | integer rupiah (`unsignedBigInteger`) | tetap | 2026-12-22 |
```

Kolom "Pilihan": `proyek` atau `plugin`. Kolom "Kode lama": `tetap`, `migrasi: belum`, atau `migrasi: selesai`. Tidak ada gap: tidak perlu membuat file.

## 7. Migrasi (bila dipilih)
Kerjakan sebagai tugas terpisah dari fitur: branch sendiri, rencana bertahap, test sebelum dan sesudah. Ukuran sedang atau besar: tunjukkan rencananya dan tunggu persetujuan. Konversi data: cadangkan dulu dan uji pada salinan.
