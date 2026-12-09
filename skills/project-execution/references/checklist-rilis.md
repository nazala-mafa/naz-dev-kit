# Checklist QA & Rilis

## Fungsional
- [ ] Semua fitur di brief sudah ada dan bisa dicoba
- [ ] Validasi form: input kosong, format salah, batas panjang
- [ ] Pesan error jelas dan berbahasa Indonesia

## Tampilan
- [ ] Dicek di mobile (360px), tablet, dan desktop
- [ ] State kosong, loading, dan error sudah didesain

## Keamanan
- [ ] `.env` tidak ikut ter-commit
- [ ] `APP_DEBUG=false` di produksi
- [ ] Route sensitif dilindungi auth/middleware

## Rilis
- [ ] Migrasi dijalankan di server
- [ ] Backup database sebelum deploy
- [ ] Akun admin awal dan panduan singkat untuk klien

<!-- TODO Naz: tambahkan item dari pengalaman proyek sebelumnya -->
