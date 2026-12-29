# Checklist QA & Rilis

## Fungsional
- [ ] Semua fitur di brief sudah ada dan bisa dicoba
- [ ] Validasi form: input kosong, format salah, batas panjang
- [ ] Pesan error jelas dan berbahasa Indonesia
- [ ] Simpan, hapus, dan unggah yang sengaja dibuat gagal menampilkan galat ke pengguna, bukan pesan berhasil
- [ ] Hapus data dicoba: hasilnya (arsip, batal, atau hapus permanen) sesuai aturan yang diputuskan di `docs/fondasi.md` atau FSD

## Tampilan
- [ ] Dicek di mobile (360px), tablet, dan desktop
- [ ] State kosong, loading, dan error sudah didesain

## Keamanan
- [ ] `.env` tidak ikut ter-commit
- [ ] `APP_DEBUG=false` di produksi
- [ ] Route sensitif dilindungi auth/middleware
- [ ] Bila pendaftaran akun tidak dimaksudkan terbuka: percobaan daftar langsung ke endpoint atau API auth ditolak, tidak hanya tombol daftarnya disembunyikan
- [ ] Hak tulis database dan storage dibatasi per peran, dibuktikan dengan percobaan tulis oleh pihak yang tidak berhak (tanpa login dan peran lain) langsung ke API atau server yang ditolak; pengalihan halaman di browser bukan bukti
- [ ] Kunci rahasia tidak tertulis di repo (termasuk riwayat commit) dan tidak sampai ke sisi klien (bundle JavaScript, HTML, variabel env publik)
- [ ] Form login dan form lain tidak terisi otomatis dengan data contoh atau kredensial bawaan; akun bawaan dari seeder dihapus atau kata sandinya diganti
- [ ] Port layanan lokal (database, panel admin, server dev) tidak terjangkau dari jaringan yang tidak tepercaya

## Rilis
- [ ] Variabel env produksi lengkap dan bernilai produksi; build produksi diuji, bukan hanya mode pengembangan
- [ ] Gambar, termasuk hasil unggahan, tampil di lingkungan produksi (konfigurasi domain, path, dan storage)
- [ ] Migrasi dijalankan di server
- [ ] Backup database sebelum deploy
- [ ] Akun admin awal dan panduan singkat untuk klien
