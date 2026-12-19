# Empat keluarga ID requirement

Setiap requirement memakai tepat satu keluarga: `REQ-FUNC`, `REQ-VAL`, `REQ-BR`, atau `REQ-AUTH`.
Keluarga menentukan Requirement Type di RTM, jadi salah pilih berarti salah jenis uji.

| Keluarga | Requirement Type (RTM) | Menjawab |
|---|---|---|
| `FUNC` | Functional | Apa yang bisa dilakukan atau dilihat pengguna |
| `VAL` | Data Validation | Apakah isian ini sendiri layak diterima |
| `BR` | Business Rule | Apakah tindakan ini boleh atau benar, mengingat keadaan data saat ini |
| `AUTH` | Authorization | Siapa yang boleh, dan apakah dia benar dia |

Nomor tiga digit per keluarga, mulai 001, berlaku untuk seluruh proyek (bukan per modul). Modul, menu, dan
fitur tidak ada di ID; semuanya ada di hierarki FSD dan kolom RTM.

## Batas VAL dan BR

Ini pembeda yang paling sering salah. Tanyakan berurutan dan berhenti di jawaban "ya" pertama.

1. **Putusannya memakai saldo, status, riwayat, urutan waktu, atau data transaksi lain yang sudah tersimpan?** Ya: **BR**.
2. **Putusannya hanya memakai isi form itu sendiri, konfigurasi atau master yang statis (batas, kapasitas, daftar pilihan), atau pengecekan unik/ada?** Ya: **VAL**.

Uji pengganti: kirim isian yang sama persis. Kalau hasilnya bisa lulus hari ini dan gagal besok karena
*transaksi lain* berubah, itu **BR**. Kalau hasilnya hanya berubah bila isiannya atau master-nya diubah, itu **VAL**.

| | VAL | BR |
|---|---|---|
| Pembanding | Field lain di form yang sama, nilai tetap, master statis | Nilai tersimpan: saldo, batch, populasi terakhir, tanggal terakhir |
| Pesan gagal | Menempel di field, bisa diperbaiki dengan mengoreksi isian | Menolak tindakan, perbaikannya ada di data lain |
| Contoh | Wajib diisi, maksimal 100 karakter, jumlah minimal 1, total persentase 100, berkas maksimal 2 MB, sakit + mati tidak melebihi ayam datang (satu form) | Keluar tidak melebihi stok, hapus ditolak bila sudah dipakai, tanggal tidak boleh lebih lama dari catatan terakhir, mixing ditolak bila bahan kurang |

Kasus perbatasan, sudah diputuskan:

| Kasus | Keluarga | Alasan |
|---|---|---|
| Keunikan nilai atau kombinasi kunci ("nama unik", "satu data per kandang per tanggal") | VAL | Pengecekan unik masuk Q2; pesannya menempel di field |
| Nilai melebihi stok atau saldo | BR | Pembandingnya saldo tersimpan |
| Nilai melebihi kapasitas tetap di master (mis. kapasitas kandang) | VAL | Master statis |
| Nilai melebihi total transaksi sebelumnya (mis. hasil grading vs jumlah batch) | BR | Pembandingnya data transaksi |
| Tanggal sebelum tanggal field lain di form yang sama | VAL | Satu form |
| Tanggal sebelum tanggal catatan tersimpan | BR | Pembandingnya riwayat |
| Hapus atau ubah ditolak karena sudah dipakai atau punya turunan | BR | Bergantung relasi dan status |
| Persentase total harus 100 | VAL | Isian saja |
| Hitungan domain (rata-rata bergerak, FIFO, uniformity, HPP) | BR | Rumus dan efek ke data lain |
| Hasil sederhana di jalur normal (total = jumlah baris) | FUNC | Bukan aturan, hanya perilaku fitur |

## Batas lain

- **FUNC vs BR.** FUNC menyatakan kemampuan di jalur normal ("dapat menambah, mengubah, menghapus, mencari"). BR menyatakan kondisi yang membatasi atau mengubah hasilnya. Kalimat "dapat X, kecuali Y" dipecah: X = FUNC, Y = BR.
- **FUNC vs VAL.** Validasi yang punya pesan error atau skenario uji sendiri ditulis sebagai VAL terpisah. Jangan dilipat ke requirement CRUD ("nama wajib, maksimal 100, unik" berarti satu FUNC + satu VAL).
- **AUTH.** Putusannya pada identitas, peran, permission, kepemilikan data (isolasi antar peternakan atau tenant), kredensial, token, atau pembatasan percobaan login. Bukan AUTH: aturan yang hanya kebetulan menyebut user ("hanya tanggal terakhir yang dapat diubah" = BR).
- **Efek antar menu atau modul** ("simpan populasi otomatis membuat data afkir", "tidak otomatis menambah stok") adalah **BR**. Tulis menu terkait di kalimatnya dan, bila alurnya melewati banyak menu, buat WF-nn. Tidak ada keluarga Integrasi.
- **Campuran.** Satu kalimat dengan dua keluarga dipecah jadi dua requirement. Kalau benar-benar tidak terpisah, pakai keluarga klausa yang gagalnya paling berisiko dan jangan sembunyikan klausa lain dalam daftar.
- **Prioritas bukan keluarga.** VAL boleh Critical (validasi kapasitas), FUNC boleh Low (halaman terbuka). Prioritas mengikuti akibat kegagalan.

## Contoh dari RTM Peternakan

Contoh klasifikasi ulang memakai aturan di atas. Kolom "Sekarang" adalah Requirement Type di RTM; saya tidak mengubah Sheet.

| Requirement | Sekarang | Seharusnya | Alasan |
|---|---|---|---|
| REQ-VAL-006 Kandang tanpa nama tidak dapat disimpan | Data Validation | VAL | Isian saja |
| REQ-VAL-008 Proporsi pagi + sore harus 100 | Data Validation | VAL | Dua field satu form |
| REQ-KD-014 Sakit + mati tidak melebihi ayam datang; distribusi tidak melebihi kapasitas | Data Validation | VAL | Satu form dan master kapasitas |
| REQ-KD-020 Mati, afkir tidak melebihi ayam sehat sebelumnya | Data Validation | **BR** | Pembandingnya populasi tersimpan |
| REQ-GT-013 Output kemasan melebihi stok ditolak | Data Validation | **BR** | Saldo tersimpan; sama jenisnya dengan REQ-BR-005 |
| REQ-GP-012 Output atau hapus yang membuat stok kemasan minus ditolak | Data Validation | **BR** | Saldo tersimpan |
| REQ-KD-013 Hanya satu pengadaan per kandang per tanggal | Business Rule | **VAL** | Keunikan kunci |
| REQ-KD-021 Tanggal baru tidak boleh ganda atau lebih lama dari catatan terakhir | Business Rule | **Pecah**: "ganda" VAL, "lebih lama" BR | Dua klausa, dua keluarga |
| REQ-KD-025 Pindah ayam hanya untuk user dengan permission dan jumlah total tetap | Business Rule | **Pecah**: permission AUTH, jumlah tetap BR | Dua klausa, dua keluarga |
| REQ-INT-003 Produksi telur tidak menambah stok gudang | Integration | **BR** | Efek antar modul |

Saat RTM lama diselaraskan, tinjau seluruh baris Data Validation dan Business Rule dengan dua pertanyaan di atas. Ini
perubahan requirement, jadi keputusan ada pada Naz.
