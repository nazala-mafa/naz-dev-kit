# Selera Visual (profil Selaras)

File ini mendeskripsikan profil gaya **Selaras** (lihat format-desain-sistem.md). Nilai konkret (untuk Inertia React TypeScript) ada di ui-design-system-selaras.md; file ini merangkum arahnya.

## Kesan yang dicari
Bersih, tenang, fungsional. Teal sebagai warna merek, banyak ruang putih, bingkai halus.

## Warna
- Primer: teal-700 #0F766E (hover teal-800 #115E59)
- Sekunder/aksen: amber-500 #F59E0B, hanya satu sorotan per layar
- Netral: teks gray-900, redam gray-500, garis #eceff1, latar gray-50
- Status: bahaya red-600 #DC2626; sukses/peringatan lewat toast, tanpa warna tambahan

## Tipografi
- Font judul dan isi: Instrument Sans
- Ukuran dasar: text-sm untuk isi aplikasi; label memakai Title Case, kalimat hanya kapital di awal (rinciannya di ui-design-system-selaras.md)

## Disukai
- Hover seragam teal-50, fokus cincin teal tipis, mode gelap yang konsisten
- Layar dua panel untuk form, tabel lebar penuh dengan pencarian dan ekspor

## Dihindari
- Warna atau pola hover baru di luar token, `bg-white` langsung, `hover:bg-gray-*`
- Elemen bawaan browser (select, input password), banner flash ad-hoc

## Animasi
Halus dan seperlunya: transisi warna 120ms, tanpa animasi berlebihan.
