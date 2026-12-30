# Format Desain Sistem (token, profil gaya, personalisasi)

Satu format token yang bisa mewakili banyak gaya UI/UX. Berlaku untuk semua stack; nilai konkret ada di ui-design-system-selaras.md (Next.js: dipetakan lewat stack-nextjs.md).

## Aturan dasar
- Warna selalu dari palet, tersimpan sebagai variabel CSS terstruktur, didefinisikan sekali di `@layer base` (satu file token). Tanpa hex di komponen.
- Komponen hanya membaca token (lapis 2 dan non-warna). Tidak ada warna, ukuran, jarak, atau font tetap di komponen.

## Konvensi penamaan variabel
Tiga lapis; hanya lapis 2 yang dipakai komponen.

1. **Palet mentah**: `--palette-{hue}-{step}`, step 50-950. Contoh `--palette-teal-700`, `--palette-gray-50`.
2. **Semantik**: `--color-{peran}[-{varian}]`. Peran: `primary`, `primary-hover`, `primary-tint`, `accent`, `accent-ink`, `surface`, `surface-muted`, `line`, `text`, `text-muted`, `danger`, `danger-tint`.
3. **Komponen (opsional)**: `--{komponen}-{properti}`. Contoh `--btn-bg`, `--input-ring`.

Non-warna: `--font-{sans|mono}`, `--text-base`, `--radius-{sm|md|lg}`, `--shadow-{sm|md}`, `--space-unit`, `--dur-{fast|base}`.

Mode gelap hanya memetakan ulang lapis 2 di `.dark`; palet mentah tidak disentuh.

## Profil gaya per proyek
Satu format untuk banyak gaya. Tiap proyek memilih satu profil, atau membuat profil baru dari templat yang sama:

`nama` · palet (hue + step) · peran semantik → palet · font · radius · bayangan · kepadatan (rapat/normal/lega) · gerak · ikon.

Profil bawaan: **Selaras** (lihat selera-visual.md dan ui-design-system-selaras.md). Profil ditulis ke file token sebelum menyentuh komponen.

## Dapat dikonfigurasi pengguna
Karena komponen hanya membaca token, pengguna bisa mengubah tampilan lewat Pengaturan > Tampilan.

Yang bisa diatur (token yang ditimpa):
- **Font**: `--font-sans`, pilihan dari daftar font yang sudah ditentukan.
- **Palet**: `--palette-primary-*`, pilih preset atau satu warna dasar lalu langkah 50-950 dibuat otomatis; peran semantik tetap.
- **Ukuran**: `--text-base`, `--radius-*`, skala kecil / normal / besar.
- **Jarak**: `--space-unit`, kepadatan rapat / normal / lega (pengali jarak).
- **Mode**: terang / gelap / ikuti sistem.

Aturan penerapan:
- Preferensi dimuat dari server dan ditulis sebagai `<style>` variabel di `<head>` (shared props) agar tidak berkedip saat halaman dimuat.
- Penjaga kontras teks/latar (WCAG AA); tolak atau koreksi kombinasi yang tidak lolos.
- Pratinjau langsung, dan selalu ada tombol "Kembalikan ke bawaan".
