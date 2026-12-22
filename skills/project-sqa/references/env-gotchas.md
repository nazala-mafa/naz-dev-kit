# Jebakan lingkungan test

Berkas ini memuat jebakan yang umum. Yang khusus proyek (setup, versi terkunci, helper, batas server test,
daftar yang belum dicakup) dibaca dari `CLAUDE.md`/`AGENTS.md` dan dokumentasi test proyek. Jebakan baru yang
ditemukan diusulkan untuk dicatat di sana, bukan di berkas ini.

## Sebelum menulis test browser

| Periksa | Contoh |
|---|---|
| Cara menyiapkan dan menjalankan test, dari proyek | Install dependency, browser test, build aset |
| Versi tool yang dikunci tidak dinaikkan tanpa diuji | Versi driver browser |
| Database test dan cara data disiapkan; tiap test membuat datanya sendiri | Helper atau factory proyek |
| Ketergantungan jaringan | Aset dari CDN membuat test gagal saat offline |
| Batasan server test | Batas ukuran body, form `multipart` tidak terbaca |
| Elemen yang hanya muncul di lingkungan tertentu | Menu tidak dirender saat test, jadi navigasi memakai URL |

## Menulis test browser

- Tunggu aplikasi siap (JavaScript sudah jalan) sebelum mengklik; jangan memakai `sleep` tetap.
- Pilih elemen lewat atribut yang stabil (`name`, label, `data-testid`), bukan urutan atau kelas CSS.
- Batas yang tidak bisa ditembus server test diuji di level lebih rendah, mis. batas ukuran unggah.

## Batasan lingkungan

- Database test bisa berperilaku beda dari produksi, mis. pembagian bilangan bulat di SQLite.
- Hasil yang tidak bisa diverifikasi di lingkungan test dicatat sebagai batasan di Notes, jangan ditandai lulus; verifikasi di database produksi-setara atau manual.

## Saat test gagal

1. Baca screenshot dan pesan galat dulu; jangan langsung menambah `sleep`.
2. Bedakan flaky (jaringan, aplikasi belum siap) dari gagal sungguhan dengan menjalankan ulang satu test.
3. Jangan mengubah assertion supaya lulus sebelum `triage` mengklasifikasikan penyebabnya.
