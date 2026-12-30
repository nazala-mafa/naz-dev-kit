# Format keluaran Ask

Dua berkas di proyek. Yang pertama dibaca mesin (dan nanti form di situs lokal), yang kedua dibaca manusia.

## `docs/ask/jawaban.json`

Satu-satunya berkas yang boleh ditulis form. Skill juga menulisnya saat jawaban datang lewat chat.

```json
{
  "versi": 1,
  "proyek": "<nama aplikasi>",
  "jawaban": {
    "FND-09": {"nilai": "Multi-tenant (organisasi, cabang, atau tim terpisah)", "status": "dijawab", "tanggal": "2026-12-20", "catatan": ""},
    "FND-15": {"nilai": "Indonesia saja", "status": "default", "tanggal": "2026-12-20", "catatan": ""},
    "FND-25": {"nilai": null, "status": "ditunda", "tanggal": "2026-12-20", "catatan": "OQ-01"},
    "FND-14": {"nilai": {"basis_data": {"Dev": "MySQL / MariaDB", "Test": "SQLite (memori)", "Produksi": "MySQL / MariaDB"}}, "status": "default", "tanggal": "2026-12-20", "catatan": ""}
  },
  "terkunci": null,
  "terkunci_bisnis": null
}
```

| Status | Arti |
|---|---|
| `dijawab` | Pengguna menjawab secara eksplisit |
| `default` | Pengguna menerima default yang ditampilkan. Hanya boleh untuk pertanyaan non-inti |
| `ditunda` | Belum diputuskan. Jadi OQ di PRD/FSD, bukan ditebak |

Nilai mengikuti tipe pertanyaan: teks (string), pilih dan ya-tidak (satu opsi), multi (daftar opsi), matriks (objek `baris → kolom → opsi`). Status `default` memakai default dari `pertanyaan.json` dan hanya sah untuk pertanyaan non-inti yang punya default. Pertanyaan berkunci `ikut` memakai default `varian` yang cocok.

`terkunci` diisi tanggal saat Gerbang 0 lulus (ranah non-bisnis). `terkunci_bisnis` diisi saat mode `bisnis` selesai dan disetujui. Pertanyaan di ranah yang sudah terkunci hanya berubah lewat `revisi`; ranah bisnis tetap bisa diisi setelah `terkunci` terisi.

## `docs/fondasi.md`

Ditulis hanya oleh skill, dari `jawaban.json`. Itu artefak serah terima: skill lain membaca berkas ini, bukan riwayat chat.

```markdown
# Fondasi Proyek: <nama>

Versi 1.0, <tanggal>. Status: draf untuk ditinjau | disetujui (terkunci <tanggal>).

## Ringkasan
<Tiga kalimat: aplikasi apa, untuk siapa, bentuk besarnya (surface, tenancy, stack).>

## Keputusan non-bisnis
| ID | Keputusan | Jawaban | Status | Dibaca oleh |
|---|---|---|---|---|
| FND-09 | Tenancy | Multi-tenant | dijawab | project-scoping, coder-monolith, project-sqa |

(satu baris per pertanyaan yang berlaku, urut ID; pertanyaan bersyarat yang tidak berlaku tidak ditulis)

## Lingkungan
Dari FND-14. Checklist default untuk `coder-monolith` (konfigurasi `.env` per lingkungan), `project-sqa` (lingkungan test), dan `project-execution` (checklist rilis).
| Layanan | Dev | Test | Produksi |
|---|---|---|---|
| Basis data | MySQL / MariaDB | SQLite (memori) | MySQL / MariaDB |

## Alat test
Diperiksa di repo saat `kunci`.
| Level | Alat | Keterangan |
|---|---|---|
| Unit / Feature | belum ada | OQ-nn, usulan: Vitest |
| System / E2E | belum ada | OQ-nn, usulan: Playwright |

## Keputusan bisnis
Sama formatnya dengan di atas, untuk pertanyaan ranah `bisnis` (termasuk semua keputusan soal data: aturan hapus, data kritis, audit, impor-ekspor). Sebelum mode `bisnis` jalan, isinya satu baris: "belum ditanyakan, diisi saat brief".

## Keputusan yang bergantung pada keputusan lain
<Mis. FND-10 dan FND-11 hanya berlaku karena FND-09 multi-tenant.>

## Pertanyaan terbuka
| OQ | Dari | Pertanyaan | Usulan |
|---|---|---|---|

## Dampak ke tahap berikutnya
<Per skill: apa yang berubah karena jawaban ini, mis. "FSD 2.1 memuat tabel surface; test isolasi tenant masuk RTM".>

## Riwayat revisi
| Versi | Tanggal | Perubahan | Alasan | Dampak |
|---|---|---|---|---|
```

## Revisi setelah terkunci

Keputusan fondasi mempengaruhi semua tahap, jadi mengubahnya bukan edit biasa.
1. Catat di Riwayat revisi: ID, nilai lama dan baru, alasan, tanggal.
2. Tulis daftar dampak: dokumen yang harus direvisi (`project-scoping revisi`), layar yang didesain ulang (`ui-ux`), migrasi atau route (`coder-monolith`), baris RTM dan test yang usang (`project-sqa sync`).
3. Naikkan versi `fondasi.md` dan buka lagi gerbang fase yang terdampak di `docs/status.md`.
4. Persetujuan ada pada pengguna sebelum perubahan diterapkan.
