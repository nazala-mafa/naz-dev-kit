# Alur Git dan pencatatan OQ

Skill hanya melakukan langkah Git bila pengguna memintanya. Aturan umum branch, commit, dan PR ada di skill `git-convention`; di bawah ini hanya yang khusus RTM dan OQ.

## Branch dan commit

- Satu branch baru per paket pekerjaan (mis. `test/rtm-tc-feature`, `fix/rtm-open-questions`). Jangan bekerja di `master`.
- **Satu item, satu commit**: satu OQ atau satu test case per commit, supaya bisa ditinjau dan dibatalkan sendiri.
- Format pesan, Bahasa Indonesia, huruf kecil setelah tipe:
  - `fix(OQ-27): validasi ukuran dan tipe berkas unggahan`
  - `test(RTM): test Feature untuk test case level Unit / Feature dan API`
  - `test(e2e): lengkapi assertion RTM yang masih parsial`
  - `docs: sinkronkan pemetaan RTM dengan test terbaru`
  - `chore: ...` untuk pembersihan (mis. hapus kode yang tidak terpakai).
- Perbaikan bug yang ditemukan test dan test-nya boleh satu commit bila saling bergantung; sebutkan OQ-nya.
- Akhiri pesan commit dengan baris atribusi yang ditentukan harness, bila ada.

## Pull request

- Target branch sesuai instruksi pengguna atau konvensi repo. Tidak jelas: tanya.
- Siapkan **dua versi ringkasan**:
  1. Versi RTM/OQ: daftar OQ atau TC yang ditutup, status, dan yang masih parsial.
  2. Versi changelog singkat: perubahan yang terlihat pengguna.
- Sebelum PR: jalankan test yang relevan dan laporkan hasilnya apa adanya, termasuk yang gagal atau dilewati.

## Template OQ (baris baru di Open Questions & Gaps)

| Kolom | Isi |
|-------|-----|
| ID | OQ-nn berikutnya (cek ID terakhir, jangan pakai ulang) |
| Kategori | Bug (terlihat di kode), Bug (hasil uji), Dugaan keamanan, Requirement tidak jelas, Celah cakupan |
| Pertanyaan / Gap | Apa yang terjadi vs apa yang diharapkan RTM, dengan ID requirement dan test case |
| Tindak lanjut | Usulan perbaikan atau pertanyaan untuk pengguna |
| Prioritas | Critical (stok, saldo, transaksi, keamanan), High, Medium, Low |
| catatan sementara | Keputusan pengguna, bila sudah ada |
| Status perbaikan | Kosong sampai diperbaiki. Lalu: `Sudah diperbaiki, menunggu verifikasi (dd/mm/yyyy, commit <sha>). <ringkasan>. Belum dicakup: <sisa>.` |

Bukti: sertakan langkah reproduksi singkat atau nama test yang gagal.

## Setelah OQ diputuskan

- Keputusan pengguna yang mengubah requirement: ubah requirement, lalu sesuaikan atau hapus test case terkait, lalu `report`. Catat di Notes bahwa requirement disesuaikan (mis. "requirement sudah disesuaikan").
- Fitur dihapus: hapus test dan test case yang tidak berlaku, dan bersihkan daftar putih atau referensi yang ikut usang.
- Perbaikan terverifikasi: biarkan Status perbaikan sebagai "menunggu verifikasi" sampai pengguna memverifikasi.
