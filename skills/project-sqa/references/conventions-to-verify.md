# Konvensi yang ikut diuji

Berkas ini menentukan **apa** yang diperiksa. **Nilainya** (format, komponen, nama permission, peran) dibaca
dari proyek, berurutan: `docs/konvensi-proyek.md`, `CLAUDE.md`/`AGENTS.md`, `docs/fondasi.md`, lalu pola di
fitur serupa. Kalau dua sumber bertentangan, yang lebih dulu di urutan ini menang. Nilai yang tidak
ditemukan ditanyakan, jangan dikarang.

Saat menulis test untuk sebuah layar, pilih butir yang relevan dan tambahkan sebagai assertion. Butir yang
fiturnya tidak ada di proyek dilewati. Konvensi yang dilanggar adalah temuan: catat sebagai gap, jangan
diluluskan. Kolom Contoh hanya ilustrasi, bukan nilai bawaan.

## Angka dan format

| Periksa | Contoh |
|---|---|
| Angka, uang, satuan, dan tanggal tampil sesuai format proyek, sama di semua layar dan ekspor | `1.250,50`; `Rp 15.000`; `23/12/2026` |

## Halaman daftar

| Periksa | Contoh |
|---|---|
| Perataan kolom sesuai konvensi | Teks rata kiri, angka rata kanan |
| Filter benar, termasuk batas rentang tanggal | Data di tanggal awal dan akhir ikut tampil |
| Paginasi, jumlah per halaman, dan nomor urut benar | Ganti jumlah per halaman kembali ke halaman 1; halaman 2 tidak mulai dari nomor 1 |
| Ekspor membawa filter aktif | Hasil pencarian "andi" diekspor hanya berisi baris itu |

## Form dan UI

| Periksa | Contoh |
|---|---|
| Tiap input punya label yang terlihat | Placeholder bukan pengganti label |
| Layar tetap bisa dipakai di lebar mobile | Di 360px input memenuhi lebar, tombol terjangkau |
| Komponen dan tata letak mengikuti pola proyek | Posisi filter, gaya tombol, penggunaan ikon |

## Akses dan data

| Periksa | Contoh |
|---|---|
| URL atau endpoint langsung tanpa izin ditolak, untuk baca dan tulis | Staf membuka alamat menu admin: 403 atau redirect |
| Bila basis data bisa diakses dari browser (mis. Supabase): tulis langsung lewat data API oleh yang tidak berhak ditolak, dan data tidak berubah | `insert`, `update`, `delete`, unggah dengan kunci publishable, tanpa login dan sebagai user biasa; cara di `coder-monolith/references/stack-nextjs-supabase.md` ("Test tolak-tulis") |
| Bila pendaftaran ditutup: daftar langsung lewat API auth ditolak | `signUp` gagal |
| Nama dan pendaftaran permission mengikuti pola proyek | Permission baru ada di seeder |
| Bila multi-tenant: tenant A tidak bisa melihat atau mengubah data tenant B | Daftar, detail, ubah, hapus, ekspor |
| Bila multi-tenant: ID tenant atau relasi milik tenant lain yang dikirim lewat input ditolak; job, cache, dan berkas ikut terpisah | `coder-monolith/references/tenancy.md` |
| Bila lebih dari satu surface (baris "Surface:" di FSD): pengguna surface lain ditolak | Admin tenant membuka alamat panel platform |
| Jalur khusus admin hanya untuk peran yang berhak | Pengguna biasa ditolak di area admin |

## Pesan dan galat

| Periksa | Contoh |
|---|---|
| Pesan sukses dan gagal sesuai bahasa dan gaya proyek | "Data berhasil disimpan." |
| Galat validasi tampil ke pengguna; pesan exception mentah tidak bocor | Tidak ada teks SQL atau stack trace di layar |
| Aksi yang melanggar aturan bisnis ditolak dengan pesan jelas | Stok atau saldo menjadi minus |
| Data yang masih dipakai tidak bisa dihapus, pesannya menjelaskan alasan | Kategori yang masih punya produk |

## API

Hanya bila proyek punya API untuk klien lain (mobile, integrasi).

| Periksa | Contoh |
|---|---|
| Kontrak respons sesuai dokumentasi API, dan dokumentasinya ikut berubah saat endpoint berubah | Berkas OpenAPI |

## Sinkron struktur data

Hanya bila data punya impor/ekspor.

| Periksa | Contoh |
|---|---|
| Perubahan tabel atau kolom tercermin di templat, seeder, importer, dan exporter | Import, export, import, export menghasilkan data sama |
