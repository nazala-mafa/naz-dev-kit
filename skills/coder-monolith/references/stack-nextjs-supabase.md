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
- `supabase migration new <nama>` menghasilkan berkas di `supabase/migrations/`; terapkan dengan `supabase migration up` (tidak menghapus data). `supabase db reset` menghapus semua data lokal: hanya bila database tidak sedang dipakai, atau sudah disetujui.
- Skema, grant, policy, bucket, dan policy Storage masuk migrasi, bukan diketik di dashboard. Proyek yang sudah diubah lewat dashboard: tarik dulu dengan `supabase db pull`.
- `supabase db push` ke proyek hosted dan perintah `--linked` hanya setelah disetujui.
- Perbarui tipe: `supabase gen types typescript --local > <berkas tipe proyek>`.
- Tulisan ke beberapa tabel yang harus atomik dibuat sebagai function Postgres (`rpc`); beberapa panggilan `supabase-js` bukan satu transaksi.

## Validasi dan pesan galat

Tampilan form (letak pesan, tombol saat proses, toast) mengikuti skill `ui-ux` (`references/komponen.md`); di sini hanya penerapannya.

### Lapisan
- Satu skema (mis. Zod, bila proyek memakainya) per form, di modul yang bisa diimpor client dan server (bukan modul `server-only`). Client memakainya untuk umpan balik cepat; tiap Server Action dan Route Handler **mengulanginya**. Tipe TypeScript dan atribut form bukan validasi.
- Aturan yang tidak boleh dilanggar juga dipasang di database (`not null`, `check`, `unique`, foreign key, RLS), karena Data API bisa dipanggil tanpa lewat Next.js.
- Skema mendaftar field yang diterima (allowlist); jangan meneruskan `FormData` atau body mentah ke `insert`/`update`. `user_id` dan peran diambil dari sesi, bukan input.
- Batas tipe dan ukuran berkas ada di skema (client dan server) **dan** di bucket (lihat Storage).
- Pesan ditulis dalam bahasa antarmuka proyek (bawaan: Indonesia), spesifik per aturan. Pesan asli Postgres atau Storage dicatat di log server, tidak ditampilkan.

### Skema dan angka
`Number('')` menghasilkan `0`, jadi `z.coerce.number()` langsung pada input form meloloskan isian kosong. Periksa teksnya dulu, baru konversi.

```ts
// lib/schemas/product.ts
import { z } from 'zod' // Zod 4

const price = z
  .string()
  .trim()
  .min(1, { error: 'Harga belum diisi', abort: true })
  // tanpa pemisah ribuan: "1.500" ditolak agar tidak terbaca 1,5
  .regex(/^-?\d+([.,]\d{1,2})?$/, { error: 'Harga harus angka tanpa pemisah ribuan' })
  .transform((v) => Number(v.replace(',', '.')))
  .pipe(z.number().min(0, { error: 'Harga tidak boleh negatif' }))

export const productSchema = z.object({
  sku: z.string().trim().min(1, { error: 'SKU belum diisi' }),
  price,
  photo: z
    .file({ error: 'Foto belum dipilih' })
    .min(1, { error: 'Foto belum dipilih', abort: true })
    .max(500 * 1024, { error: 'Foto maksimal 500 KB' })
    .mime(['image/jpeg', 'image/png'], { error: 'Foto harus JPG atau PNG' }),
})

export type FormState = {
  fieldErrors?: Partial<Record<keyof z.input<typeof productSchema>, string[]>>
  message?: string // hanya galat yang tidak milik satu field
  redirectTo?: string // diisi hanya bila berhasil
}
```

### Server Action
- **Setiap** panggilan Supabase (query, `rpc`, Auth, Storage) diperiksa `error`-nya; `supabase-js` mengembalikannya, bukan melempar. Bila gagal, jangan mengembalikan `redirectTo` atau pesan berhasil.
- `update`/`delete` yang tersaring RLS tidak menghasilkan error: tambahkan `.select()` dan anggap 0 baris sebagai gagal.
- Galat milik satu field dipetakan ke field itu: unique violation (`23505`), check violation (`23514`), gagal unggah. Kenali lewat `code` dan nama constraint, bukan seluruh teks pesan.
- Sukses yang pindah halaman: `revalidatePath` untuk halaman tujuan, lalu kembalikan `redirectTo`; form menampilkan toast lalu `router.push`. `redirect()` di action langsung pindah halaman, sehingga form tidak menerima hasil untuk ditampilkan.

```ts
// app/products/actions.ts
'use server'
import { revalidatePath } from 'next/cache'
import { z } from 'zod'
import { productSchema, type FormState } from '@/lib/schemas/product'
import { createClient } from '@/lib/supabase/server'

export async function createProduct(formData: FormData): Promise<FormState> {
  const supabase = await createClient()
  const { data: auth, error: authError } = await supabase.auth.getClaims()
  if (authError || auth?.claims.app_metadata?.role !== 'admin') {
    return { message: 'Anda tidak berhak menambah produk' }
  }

  const parsed = productSchema.safeParse(Object.fromEntries(formData))
  if (!parsed.success) return { fieldErrors: z.flattenError(parsed.error).fieldErrors }
  const { sku, price, photo } = parsed.data

  const bucket = supabase.storage.from('products')
  const path = crypto.randomUUID()
  const upload = await bucket.upload(path, photo, { contentType: photo.type })
  if (upload.error) {
    console.error(upload.error)
    return { fieldErrors: { photo: ['Foto gagal diunggah, coba lagi'] } }
  }

  const { error } = await supabase.from('products').insert({ sku, price, photo_path: path })
  if (error) {
    console.error(error)
    const cleanup = await bucket.remove([path]) // butuh policy delete (dan select)
    if (cleanup.error) console.error(cleanup.error)
    if (error.code === '23505' && error.message.includes('products_sku_key')) {
      return { fieldErrors: { sku: ['SKU sudah dipakai'] } }
    }
    return { message: 'Produk gagal disimpan, coba lagi' }
  }
  revalidatePath('/products')
  return { redirectTo: '/products' }
}
```

### Form
- Tiap input punya pesannya sendiri, `aria-invalid`, dan `aria-describedby` yang menunjuk pesan itu. Pesan hilang begitu isian field itu diubah.
- Hanya `message` (galat umum) yang tampil di atas form atau sebagai toast.
- Toast sukses butuh satu `<Toaster />` di layout akar. Contoh memakai `sonner`; proyek shadcn berbasis Base UI memakai `toast` bawaannya (`toast.add`), lihat stack-nextjs.md milik skill `ui-ux`.
- React mereset field tak terkontrol setelah `<form action={...}>` selesai, termasuk saat action mengembalikan galat. Kirim lewat `onSubmit` + `startTransition` (atau kembalikan nilai isian sebagai `defaultValue`; input berkas tetap kosong).

```tsx
// app/products/product-form.tsx
'use client'
import { useState, useTransition } from 'react'
import { useRouter } from 'next/navigation'
import { toast } from 'sonner'
import { z } from 'zod'
import { productSchema, type FormState } from '@/lib/schemas/product'
import { createProduct } from './actions'

const fields = [
  { name: 'sku', label: 'SKU' },
  { name: 'price', label: 'Harga', inputMode: 'decimal' },
  { name: 'photo', label: 'Foto', type: 'file', accept: 'image/jpeg,image/png' },
] as const

export function ProductForm() {
  const [state, setState] = useState<FormState>({})
  const [pending, startTransition] = useTransition()
  const router = useRouter()

  function submit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault()
    const formData = new FormData(e.currentTarget)
    const parsed = productSchema.safeParse(Object.fromEntries(formData))
    if (!parsed.success) {
      setState({ fieldErrors: z.flattenError(parsed.error).fieldErrors })
      return
    }
    setState({})
    startTransition(async () => {
      const result = await createProduct(formData)
      const { redirectTo } = result
      // setelah await, pembaruan dibungkus lagi; tombol tetap nonaktif sampai halaman tujuan tampil
      startTransition(() => {
        if (!redirectTo) return setState(result)
        toast.success('Produk disimpan')
        router.push(redirectTo)
      })
    })
  }

  return (
    <form onSubmit={submit} noValidate>
      {state.message && <p role="alert">{state.message}</p>}
      {fields.map(({ name, label, ...input }) => {
        const error = state.fieldErrors?.[name]?.[0]
        return (
          <div key={name}>
            <label htmlFor={name}>{label}</label>
            <input
              {...input}
              id={name}
              name={name}
              aria-invalid={!!error}
              aria-describedby={error ? `${name}-error` : undefined}
              onChange={() =>
                setState((s) => ({ ...s, fieldErrors: { ...s.fieldErrors, [name]: undefined } }))
              }
            />
            {error && <p id={`${name}-error`}>{error}</p>}
          </div>
        )
      })}
      <button disabled={pending}>{pending ? 'Menyimpan…' : 'Simpan'}</button>
    </form>
  )
}
```

- Gagal unggah dari browser (berkas besar) diperlakukan sama: periksa `error`, tampilkan di field berkas, jangan lanjut menyimpan.
- Kode galat Storage berbeda antar versi: bila perlu dibedakan (mis. berkas sudah ada), periksa bentuk `error` pada versi terpasang.

## Test tolak-tulis
Tiap tabel dan bucket punya bukti bahwa yang tidak berhak ditolak, **tanpa lewat UI**:
- Lewat Data API: client `supabase-js` dengan kunci publishable ke Supabase lokal, sebagai tanpa login dan sebagai user biasa: `insert`, `update`, `delete`, unggah. Bila pendaftaran ditutup, `signUp` juga harus gagal.
- Atau di database: berkas di `supabase/tests/`, dibuat dengan `supabase test new`, dijalankan dengan `supabase test db`.
- `insert` yang ditolak menghasilkan error (`42501`). `update`/`delete` yang tersaring policy **tidak error**, hanya 0 baris: pakai `.select()` atau `returning`, lalu buktikan data asli tidak berubah.
- Pasangkan dengan test yang berhak berhasil. Jangan menguji penolakan dengan secret key.

## Cek sebelum selesai
Pakai script di `package.json` bila ada.
1. Bila ada migrasi baru: `supabase migration up`. Uji dari nol dengan `supabase db reset` **menghapus semua data lokal**; jalankan hanya bila database tidak sedang dipakai atau sudah disetujui, selain itu sebut sebagai belum dicek.
2. Typecheck: `npx next typegen && npx tsc --noEmit`
3. Lint: `npx eslint .` (`next lint` sudah dihapus di Next.js 16)
4. Test: runner proyek dan `supabase test db` bila ada. Vitest belum mendukung Server Component `async`; itu diuji lewat E2E.
5. `npm run build`

Alat yang tidak terpasang dilewati dan disebut saat melapor. Memasang alat test butuh persetujuan.

## Tenancy
Hanya bila multi-tenant; dibaca bersama tenancy.md. **Belum diuji di proyek nyata.** Diperiksa terhadap dokumentasi Supabase (RLS, Storage) dan Next.js (`use cache`) pada 2026-12-30. SQL tabel di bawah dijalankan pada image Postgres 17 Supabase lokal dengan dua organisasi; Storage, Server Action, dan cache belum dicoba.

Contoh peran berbasis `app_metadata` di "RLS tabel" berlaku untuk seluruh aplikasi. Peran di dalam tenant disimpan di tabel keanggotaan, yang tidak bisa ditulis user:

```sql
create table public.organizations (
  id uuid primary key default gen_random_uuid(),
  name text not null
);
create table public.organization_members (
  organization_id uuid not null references public.organizations (id) on delete cascade,
  user_id uuid not null references auth.users (id) on delete cascade,
  role text not null check (role in ('admin', 'member')),
  primary key (organization_id, user_id)
);
create index on public.organization_members (user_id);

alter table public.organizations enable row level security;
alter table public.organization_members enable row level security;
revoke all on table public.organizations, public.organization_members from anon, authenticated;
grant select on table public.organizations, public.organization_members to authenticated;

-- fungsi di schema yang tidak terekspos: membaca keanggotaan tanpa rekursi policy
create schema if not exists private;
create function private.my_organization_ids() returns setof uuid
language sql security definer set search_path = '' stable as $$
  select organization_id from public.organization_members
  where user_id = (select auth.uid())
$$;
revoke execute on function private.my_organization_ids() from public;
grant usage on schema private to authenticated;
grant execute on function private.my_organization_ids() to authenticated;

create policy "organizations_select" on public.organizations
  for select to authenticated
  using (id in (select private.my_organization_ids()));
create policy "members_select_own" on public.organization_members
  for select to authenticated
  using (user_id = (select auth.uid()));

-- tabel milik tenant
create table public.projects (
  id uuid primary key default gen_random_uuid(),
  organization_id uuid not null references public.organizations (id),
  name text not null,
  unique (organization_id, name),
  unique (organization_id, id)
);
alter table public.projects enable row level security;
revoke all on table public.projects from anon, authenticated;
grant select, delete on table public.projects to authenticated;
grant insert (organization_id, name) on table public.projects to authenticated;
grant update (name) on table public.projects to authenticated; -- organization_id tidak bisa dipindah

create policy "projects_select" on public.projects
  for select to authenticated
  using (organization_id in (select private.my_organization_ids()));
create policy "projects_insert" on public.projects
  for insert to authenticated
  with check (organization_id in (select private.my_organization_ids()));
create policy "projects_update" on public.projects
  for update to authenticated
  using (organization_id in (select private.my_organization_ids()))
  with check (organization_id in (select private.my_organization_ids()));
create policy "projects_delete" on public.projects
  for delete to authenticated
  using (organization_id in (select private.my_organization_ids()));
```

- Aksi khusus admin tenant: fungsi serupa yang menyaring `role = 'admin'`.
- Tabel anak memuat `organization_id` dan foreign key gabungan, mis. `foreign key (organization_id, project_id) references public.projects (organization_id, id)`. Foreign key biasa menerima baris milik tenant lain.
- Undangan dan perubahan anggota dilakukan lewat Server Action dengan secret key setelah memastikan pemanggil admin tenant itu.
- Tenant aktif (cookie atau segmen URL) hanya menyaring tampilan bagi anggota beberapa tenant: query tetap menambah `.eq('organization_id', activeId)`. RLS yang membatasi haknya.
- Secret key melewati RLS: tiap query-nya menyaring `organization_id` sendiri.
- Storage: bucket privat, path diawali ID tenant, policy per operasi, mis. `bucket_id = 'documents' and (storage.foldername(name))[1] in (select id::text from private.my_organization_ids() as id)`.
- View `security_invoker = true`; fungsi `security definer` memeriksa keanggotaan sendiri.
- `use cache`: ID tenant menjadi argumen fungsi sehingga masuk kunci cache, dan keanggotaan diperiksa sebelum fungsi itu dipanggil.
- Test: kasus di tenancy.md lewat Data API atau `supabase/tests/`, dengan dua organisasi.
