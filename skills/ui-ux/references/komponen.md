# Pola Komponen

Daftar komponen dan aturan lengkap (untuk Inertia React TypeScript): ui-design-system-selaras.md; Next.js lewat stack-nextjs.md. Ringkasan pola umum:

## Tombol
- Primer: `btn-primary`, satu per layar, untuk aksi utama
- Sekunder: `control` (berbingkai) untuk aksi pendamping
- Destruktif: merah, selalu lewat `ConfirmDialog`

## Form
- Label di atas input, bukan placeholder sebagai label
- Pesan error di bawah field, spesifik ("Email belum diisi")
- Tombol simpan nonaktif + indikator saat proses; aksi form di `FormActions` (aside), akhiri dengan toast

## Tabel / daftar
- Selalu `DataTable` (cari, urut, pemilih kolom, ekspor, paginasi server)
- State kosong dengan ajakan aksi ("Belum ada data. Tambah sekarang")

## Interaktivitas
- Semua elemen yang bisa diklik (tombol, link, baris yang bisa diklik, tab, menu, ikon aksi) memakai `cursor: pointer`; diatur sekali di `@layer base`, bukan per komponen.
- Nonaktif: `cursor: not-allowed`, tanpa hover.
- Tidak ada ukuran, jarak, atau warna tetap di komponen; semuanya lewat token (lihat format-desain-sistem.md) agar Personalisasi tampilan berlaku ke semua komponen.

## Navigasi
- Web admin: sidebar di desktop (utama); drawer di layar sempit
- Maksimal 5 menu utama
