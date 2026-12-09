# Pola Komponen

Daftar komponen dan aturan lengkap (khusus Laravel for Rust + Inertia React): design-system-selaras.md. Ringkasan pola umum:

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

## Navigasi
- Web admin: sidebar di desktop (utama); drawer di layar sempit
- Maksimal 5 menu utama
