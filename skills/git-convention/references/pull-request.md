# Pull request
Keluaran utama: **judul dan deskripsi PR**. Push dan pembuatan PR (`gh pr create`) hanya bila
diminta.

## Langkah

1. Baca seluruh riwayat branch terhadap branch dasar (`git log` dan `git diff <dasar>...HEAD`), bukan hanya commit terakhir.
2. Tentukan target branch dari instruksi pengguna atau konvensi repo. Tidak jelas: tanya.
3. Judul sama gayanya dengan judul commit (berkas commit-title.md), merangkum seluruh branch.
4. Isi deskripsi sesuai template. Jalankan test yang relevan sebelum menulis bagian "Cara menguji".

## Aturan

- Hasil uji ditulis apa adanya, termasuk yang gagal atau dilewati. Jangan menulis "sudah dites" tanpa perintah dan hasilnya.
- Sebut yang **belum** dikerjakan dan risikonya (migrasi, dampak data), jangan hanya yang selesai.
- Sebut ID terkait (REQ, OQ, WF, issue) supaya terlacak ke RTM dan FSD.
- Proyek ber-RTM: tambahkan versi kedua berisi OQ/TC yang ditutup dan yang masih parsial.
- Perubahan terlihat pengguna: tambahkan satu paragraf ringkas gaya changelog.
- Akhiri deskripsi dengan baris atribusi yang ditentukan harness, bila ada.
- PR yang memuat perubahan tidak berkaitan: sarankan dipecah.
- Checklist opsional dan secara bawaan tidak ditulis di deskripsi PR. Pakai hanya bila pengguna memintanya atau `docs/konvensi-proyek.md` memutuskannya. Template PR repo yang sudah memuat checklist adalah pola proyek: bila belum diputuskan, konfirmasi dulu lalu catat.
- Checklist yang dipakai diletakkan di bawah judul `## Checklist`; kotaknya dicentang hanya untuk hal yang benar-benar sudah diperiksa.

## Setelah PR di-merge

Langsung hapus branch asal PR, tanpa perlu diminta lagi:

1. Pastikan PR benar-benar `MERGED` (`gh pr view <nomor> --json state,headRefName`). PR yang ditutup tanpa merge: jangan hapus.
2. Pindah ke branch dasar dan perbarui (`git switch <dasar> && git pull --ff-only`).
3. Hapus di remote (`git push origin --delete <branch>`), kecuali host sudah menghapusnya, lalu di lokal (`git branch -d <branch>`) dan `git fetch --prune`.

Jangan hapus:
- Branch default dan branch berumur panjang (`master`, `main`, `dev`, `develop`, `staging`, `production`, `release/*`), walaupun menjadi asal PR.
- Branch yang masih menjadi dasar PR lain yang terbuka, atau dipakai worktree.
- Branch yang punya commit di luar PR. `git branch -d` menolak: laporkan, jangan ganti `-D`. Kecuali squash atau rebase merge dan ujung branch sama dengan head PR yang di-merge.

---

```
Judul: tipe(scope): rangkuman seluruh branch

## Ringkasan
<apa yang berubah, dua sampai tiga kalimat>

## Alasan
<masalah atau requirement yang dijawab; ID: REQ-..., OQ-..., #issue>

## Perubahan
- <kelompok perubahan utama, bukan daftar berkas>

## Cara menguji
<perintah atau langkah>
Hasil: <apa adanya, termasuk yang gagal atau dilewati>

## Risiko dan yang belum
<migrasi, dampak data, hal di luar cakupan>

<baris atribusi dari harness, bila ada>
```

## Tambahan untuk proyek ber-RTM

```
## RTM / OQ
- Ditutup: OQ-27 (Covered), TC-PRD-024 (Pass)
- Parsial: TC-PRD-012, yang belum diuji: <bagian>
- Belum: <requirement yang menunggu keputusan>
```

## Tambahan untuk perubahan terlihat pengguna

```
## Catatan rilis
<satu paragraf, bahasa pengguna, tanpa istilah kode>
```
