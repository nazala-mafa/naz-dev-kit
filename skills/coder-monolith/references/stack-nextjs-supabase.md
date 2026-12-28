# Stack: Next.js + Supabase

Dibaca bersama konvensi.md. Diperiksa terhadap dokumentasi resmi pada 2026-12-29 (Next.js 16, `@supabase/ssr`). API keduanya sering berubah: cek versi di `package.json` dan baca dokumentasi versi itu, jangan mengandalkan ingatan. `AGENTS.md`/`CLAUDE.md` proyek adalah acuan utama.

## Struktur App Router
- `app/` (atau `src/app/`): `page.tsx`, `layout.tsx`, `route.ts`. Route group `(nama)` untuk memisahkan surface; folder `_nama` tidak menjadi route.
- Default Server Component. `'use client'` hanya untuk bagian yang butuh state, event, atau API browser.
- Akses data di lapisan khusus server (mis. `lib/data/`) yang memakai `import 'server-only'`, memeriksa hak akses, dan mengembalikan hanya kolom yang dibutuhkan.
- Tulis data lewat Server Action (`'use server'`) yang tipis; Route Handler untuk webhook dan API pihak luar.
- Server Action bisa dipanggil langsung lewat POST: **tiap action** memeriksa login, hak akses, dan kepemilikan sendiri. Menyembunyikan tombol atau penjagaan di halaman tidak cukup.
- Sejak Next.js 16 `middleware.ts` bernama `proxy.ts` (fungsi `proxy`), di akar proyek atau di `src/`. Versi 15 ke bawah tetap `middleware.ts`.

## Client Supabase
Paket `@supabase/supabase-js` dan `@supabase/ssr`.

| Berkas | Isi | Dipakai di |
|---|---|---|
| `lib/supabase/client.ts` | `createBrowserClient` | Client Component |
| `lib/supabase/server.ts` | `createServerClient` + `await cookies()`, client baru tiap request | Server Component, Server Action, Route Handler |
| `lib/supabase/proxy.ts` | `updateSession`, dipanggil dari `proxy.ts` | menyegarkan sesi |

- Salin isi adaptor cookie (`getAll`/`setAll`) dari panduan "Creating a client" (SSR) di dokumentasi Supabase, jangan ditulis dari ingatan. `proxy` mengembalikan response yang dibuat `setAll`.
- Di server, periksa identitas dengan `supabase.auth.getClaims()`. Jangan memakai `getSession()` untuk keputusan akses. Pakai `getUser()` bila butuh data user terkini dari server Auth (mis. sebelum aksi berisiko).
- Halaman yang bergantung pada user tidak boleh di-cache atau dirender statis untuk semua orang.

## Kunci publishable vs secret
| Kunci | Env | Sifat |
|---|---|---|
| Publishable (`sb_publishable_…`) | `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY` | Boleh di browser; dibatasi grant dan RLS |
| Secret (`sb_secret_…`) | `SUPABASE_SECRET_KEY`, tanpa `NEXT_PUBLIC_` | Melewati RLS; hanya di server |

- Secret key hanya untuk tugas admin yang memang harus melewati RLS, di modul `server-only`, setelah hak akses pemanggil diperiksa. Buat lewat `createClient` dari `supabase-js`, bukan client SSR: bila request membawa token user, yang berlaku tetap RLS user itu.
- Proyek lama memakai `anon` dan `service_role`: perlakukan sama seperti publishable dan secret. Ganti kunci hanya bila diminta.
- `.env*` berisi nilai asli tidak di-commit; sediakan `.env.example`.

## RLS tabel
Data API bisa dipanggil langsung dari browser dengan kunci publishable, jadi **otorisasi data ada di database**; pemeriksaan di Next.js hanya lapisan tambahan.

Tiap tabel baru di schema yang terekspos, dalam migrasi yang sama:

```sql
alter table public.products enable row level security;
revoke all on table public.products from anon, authenticated;
grant select on table public.products to anon, authenticated;
grant insert, update, delete on table public.products to authenticated;

create policy "products_select" on public.products
  for select to anon, authenticated using (true);
create policy "products_insert_admin" on public.products
  for insert to authenticated
  with check ((select auth.jwt() -> 'app_metadata' ->> 'role') = 'admin');
-- update: using + with check yang sama; delete: using
```

- Grant dan policy dua pemeriksaan terpisah. Default grant berbeda antar proyek (Supabase sedang mengubahnya), jadi tulis eksplisit. Bila client secret key memakai tabel itu, pastikan `service_role` punya grant.
- `to authenticated using (true)` atau `with check (true)` untuk tulis berarti **siapa pun yang bisa mendaftar bisa menulis**.
- Peran disimpan di `app_metadata` atau tabel yang tidak bisa ditulis user. **Jangan `user_metadata`**: bisa diubah user sendiri. Perubahan `app_metadata` baru terbaca setelah token diperbarui.
- `update` butuh policy `select` juga. Indeks kolom yang dipakai policy.
- View melewati RLS secara default: pakai `with (security_invoker = true)` atau cabut grant-nya. Function `security definer` memeriksa hak akses sendiri, `set search_path = ''`, dan `execute` dicabut dari yang tidak perlu.

## Storage
- Tanpa policy di `storage.objects`, operasi berkas dengan sesi user ditolak. Tulis policy per operasi, batasi `bucket_id` dan pemilik atau peran. `upsert: true` butuh `insert`, `select`, dan `update`.
- Bucket publik: berkas bisa diunduh siapa pun yang tahu path-nya, apa pun policy-nya. Berkas pribadi di bucket privat, dibagikan lewat signed URL.
- Set batas ukuran dan tipe MIME di bucket, bukan hanya di form.
- Unggah lewat Server Action dibatasi 1 MB secara default (`experimental.serverActions.bodySizeLimit`). Untuk berkas besar, unggah langsung dari browser.

## Pendaftaran akun
- Tanyakan dan catat: pendaftaran **terbuka atau ditutup**, dan siapa boleh menulis. Menghapus halaman daftar tidak menutup pendaftaran karena `signUp` bisa dipanggil langsung.
- Ditutup: matikan "Allow new users to sign up" di setelan Auth proyek, dan anonymous sign-ins (user anonim memakai role `authenticated`). Lokal: `enable_signup` dan `enable_anonymous_sign_ins` di bagian `[auth]` `supabase/config.toml`; berkas ini tidak otomatis mengubah proyek hosted.
- Terbuka: konfirmasi email aktif, dan policy tidak menganggap "sudah login" sama dengan berhak.
- Setelan dashboard yang diubah dicatat di dokumen proyek karena tidak ikut migrasi.

## Migrasi SQL
- `supabase migration new <nama>` menghasilkan berkas di `supabase/migrations/`; uji dengan `supabase db reset` (menghapus data **lokal**).
- Skema, grant, policy, bucket, dan policy Storage masuk migrasi, bukan diketik di dashboard. Proyek yang sudah diubah lewat dashboard: tarik dulu dengan `supabase db pull`.
- `supabase db push` ke proyek hosted dan perintah `--linked` hanya setelah disetujui.
- Perbarui tipe: `supabase gen types typescript --local > <berkas tipe proyek>`.
- Tulisan ke beberapa tabel yang harus atomik dibuat sebagai function Postgres (`rpc`); beberapa panggilan `supabase-js` bukan satu transaksi.

## Validasi
- Validasi di server dengan skema (mis. Zod `safeParse`, bila proyek memakainya) di tiap Server Action dan Route Handler. Tipe TypeScript dan atribut form bukan validasi.
- Skema mendaftar field yang diterima (allowlist); jangan meneruskan `FormData` atau body mentah ke `insert`/`update`. `user_id` dan peran diambil dari sesi, bukan input.
- Aturan yang tidak boleh dilanggar juga dipasang sebagai constraint database (`not null`, `check`, `unique`, foreign key), karena Data API bisa dipanggil tanpa lewat Next.js.

## Test tolak-tulis
Tiap tabel dan bucket punya bukti bahwa yang tidak berhak ditolak, **tanpa lewat UI**:
- Lewat Data API: client `supabase-js` dengan kunci publishable ke Supabase lokal, sebagai tanpa login dan sebagai user biasa: `insert`, `update`, `delete`, unggah. Bila pendaftaran ditutup, `signUp` juga harus gagal.
- Atau di database: berkas di `supabase/tests/`, dibuat dengan `supabase test new`, dijalankan dengan `supabase test db`.
- `insert` yang ditolak menghasilkan error (`42501`). `update`/`delete` yang tersaring policy **tidak error**, hanya 0 baris: pakai `.select()` atau `returning`, lalu buktikan data asli tidak berubah.
- Pasangkan dengan test yang berhak berhasil. Jangan menguji penolakan dengan secret key.

## Cek sebelum selesai
Pakai script di `package.json` bila ada.
1. `supabase db reset` (bila ada migrasi baru)
2. Typecheck: `npx next typegen && npx tsc --noEmit`
3. Lint: `npx eslint .` (`next lint` sudah dihapus di Next.js 16)
4. Test: runner proyek dan `supabase test db` bila ada. Vitest belum mendukung Server Component `async`; itu diuji lewat E2E.
5. `npm run build`

Alat yang tidak terpasang dilewati dan disebut saat melapor. Memasang alat test butuh persetujuan.
