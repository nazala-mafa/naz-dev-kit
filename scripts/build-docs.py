#!/usr/bin/env python3
"""Bangun dan sajikan dokumentasi naz-dev-kit di localhost.

Sumber tunggal: SKILL.md, references/, commands/, hooks/, CHANGELOG.md, INBOX.md, CLAUDE.md,
dan panduan/*.md. Keluaran ada di site/ (tidak di-commit).

  python3 scripts/build-docs.py                bangun saja
  python3 scripts/build-docs.py --serve        bangun, sajikan di http://127.0.0.1:8000 (bangun ulang otomatis)
  python3 scripts/build-docs.py --serve --port 9000

Proyek dan form Ask (hanya jalan lewat --serve):
  python3 scripts/build-docs.py --tambah-proyek NAMA /jalur/ke/proyek   daftarkan proyek
  python3 scripts/build-docs.py --daftar-proyek                         lihat proyek terdaftar
  python3 scripts/build-docs.py --hapus-proyek NAMA                     lepas proyek dari daftar
Daftar disimpan di ~/.config/naz-dev-kit/proyek.json (di luar repo). Form hanya menulis
docs/ask/jawaban.json di proyek terdaftar; tidak ada berkas lain yang disentuh.
"""
import argparse, datetime, hashlib, html, json, os, re, secrets, sys, tempfile, threading, urllib.parse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

try:
    import markdown
except ImportError:
    sys.exit("Butuh modul 'markdown': pip install markdown")

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
MD_EXT = ["tables", "fenced_code", "sane_lists", "toc"]
PERTANYAAN = ROOT / "skills" / "project-ask" / "references" / "pertanyaan.json"
CONFIG = Path(os.environ.get("XDG_CONFIG_HOME") or (Path.home() / ".config")) / "naz-dev-kit" / "proyek.json"
TOKEN = secrets.token_urlsafe(24)  # satu per proses; ditanam di proyek.html, wajib di setiap POST


# ---------- pengumpulan sumber ----------

def read(p): return p.read_text(encoding="utf-8")

def split_frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).splitlines():
        if ": " in line:
            k, v = line.split(": ", 1)
            fm[k.strip()] = v.strip()
    return fm, text[m.end():]

def first_h1(text, default):
    m = re.search(r"^# (.+)$", text, re.M)
    return m.group(1).strip() if m else default

def collect():
    """Kembalikan daftar halaman: dict(url, title, group, src, md, meta)."""
    pages = []
    def add(url, title, group, src, md, meta=None, sub=None):
        pages.append(dict(url=url, title=title, group=group, src=src, md=md, meta=meta or {}, sub=sub))

    add("index.html", "Beranda", "Mulai", None, None)  # dibuat khusus
    pm = ROOT / "panduan" / "panduan-cepat.md"
    if pm.exists():
        add("panduan-cepat.html", "Panduan cepat", "Mulai", pm, read(pm))

    add("proyek.html", "Daftar proyek", "Proyek", None, None)  # dibuat khusus

    for sk in sorted((ROOT / "skills").glob("*/SKILL.md")):
        name = sk.parent.name
        fm, body = split_frontmatter(read(sk))
        add(f"skill/{name}/index.html", name, f"Skill: {name}", sk, body, meta=fm, sub="SKILL")
        for ref in sorted((sk.parent / "references").glob("*.md")):
            txt = read(ref)
            add(f"skill/{name}/{ref.stem}.html", first_h1(txt, ref.stem), f"Skill: {name}", ref, txt, sub=ref.name)

    for c in sorted((ROOT / "commands").glob("*.md")):
        fm, body = split_frontmatter(read(c))
        add(f"perintah/{c.stem}.html", f"/naz-dev-kit:{c.stem}", "Perintah dan hook", c, body, meta=fm)
    hk = ROOT / "hooks" / "sikap-kerja.md"
    if hk.exists():
        add("hook.html", "Hook sikap kerja", "Perintah dan hook", hk, "# Hook sikap kerja\n\nDisuntikkan ke tiap sesi lewat `hooks/hooks.json` (SessionStart). Isinya:\n\n> " + read(hk).strip())

    for fn, url, title in (("CLAUDE.md", "keputusan.html", "Keputusan pengembangan"),
                           ("INBOX.md", "inbox.html", "Inbox ide"),
                           ("CHANGELOG.md", "changelog.html", "Changelog")):
        p = ROOT / fn
        if p.exists():
            add(url, title, "Proyek kit", p, read(p))
    return pages


# ---------- render ----------

def rel_root(url):
    return "../" * url.count("/")

def link_refs(h, page, by_src, skill_refs):
    """Tautkan tautan .md relatif dan sebutan nama referensi di teks."""
    def fix_href(m):
        href = m.group(1)
        path, _, frag = href.partition("#")
        if re.match(r"^[a-z]+:", path) or not path.endswith(".md") or not page["src"]:
            return m.group(0)
        tgt = (page["src"].parent / path).resolve()
        dest = by_src.get(tgt)
        if not dest:
            return m.group(0)
        return f'href="{rel_root(page["url"])}{dest}{"#" + frag if frag else ""}"'
    h = re.sub(r'href="([^"]+)"', fix_href, h)

    if not page["src"] or not page["url"].startswith("skill/"):
        return h
    skill = page["url"].split("/")[1]
    names = skill_refs.get(skill, {})
    pat = re.compile(r"(?<![\w/.-])(?:references/)?([\w-]+\.md)(?![\w-])")
    out, in_a = [], 0
    for tok in re.split(r"(<[^>]+>)", h):
        if tok.startswith("<"):
            if re.match(r"<a[\s>]", tok): in_a += 1
            elif tok.startswith("</a"): in_a -= 1
            out.append(tok)
        elif in_a or not tok:
            out.append(tok)
        else:
            def sub(m):
                dest = names.get(m.group(1))
                if not dest: return m.group(0)
                return f'<a href="{rel_root(page["url"])}{dest}">{m.group(0)}</a>'
            out.append(pat.sub(sub, tok))
    return "".join(out)

def render_md(md, page, by_src, skill_refs):
    h = markdown.markdown(md, extensions=MD_EXT)
    h = re.sub(r'<pre><code class="language-mermaid">(.*?)</code></pre>', r'<pre class="mermaid">\1</pre>', h, flags=re.S)
    h = h.replace("<table>", '<div class="tbl"><table>').replace("</table>", "</table></div>")
    return link_refs(h, page, by_src, skill_refs)

def plain(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()

def nav_html(pages, current, version):
    root = rel_root(current)
    groups = {}
    for p in pages:
        groups.setdefault(p["group"], []).append(p)
    out = []
    skill_head = False
    for g, items in groups.items():
        if g.startswith("Skill: "):
            if not skill_head:
                out.append("<h4>Skill</h4>")
                skill_head = True
            opened = " open" if any(i["url"] == current for i in items) else ""
            head = items[0]
            cls = ' class="cur"' if head["url"] == current else ""
            out.append(f'<details{opened}><summary>{html.escape(g[7:])}</summary>')
            out.append(f'<a{cls} href="{root}{head["url"]}">SKILL.md</a>')
            for i in items[1:]:
                c = ' class="cur"' if i["url"] == current else ""
                out.append(f'<a{c} href="{root}{i["url"]}">{html.escape(i["sub"].removesuffix(".md"))}</a>')
            out.append("</details>")
        else:
            out.append(f'<h4>{html.escape(g)}</h4>')
            for i in items:
                c = ' class="cur"' if i["url"] == current else ""
                out.append(f'<a{c} href="{root}{i["url"]}">{html.escape(i["title"])}</a>')
    return "\n".join(out)

CSS = """
:root{--bg:#fff;--fg:#1f2937;--mut:#6b7280;--line:#eceff1;--soft:#f9fafb;--pri:#0f766e;--tint:#f0fdfa;--code:#f3f4f6}
@media(prefers-color-scheme:dark){:root{--bg:#0f1417;--fg:#e5e7eb;--mut:#9ca3af;--line:#1f2a30;--soft:#141b1f;--pri:#2dd4bf;--tint:#10201f;--code:#1a2328}}
*{box-sizing:border-box}body{margin:0;font:15px/1.65 system-ui,-apple-system,Segoe UI,sans-serif;background:var(--bg);color:var(--fg);display:flex;min-height:100vh}
aside{width:290px;flex:none;border-right:1px solid var(--line);background:var(--soft);padding:16px;position:sticky;top:0;height:100vh;overflow:auto}
aside .brand{font-weight:700;color:var(--pri);font-size:17px;text-decoration:none;display:block}aside .ver{color:var(--mut);font-size:12px;margin-bottom:10px}
aside h4{margin:16px 0 4px;font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--mut)}
aside a{display:block;padding:3px 8px;border-radius:6px;color:var(--fg);text-decoration:none;font-size:13.5px}aside a:hover{background:var(--tint)}
aside a.cur{background:var(--tint);color:var(--pri);font-weight:600}
aside details{margin:2px 0}aside summary{cursor:pointer;padding:3px 8px;font-size:13.5px;font-weight:600}aside details a{margin-left:10px}
#q{width:100%;padding:7px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--fg);font:inherit;font-size:13.5px}
#res{margin:6px 0}#res a{border:1px solid var(--line);background:var(--bg);margin-bottom:4px}#res small{display:block;color:var(--mut);font-size:12px}
main{flex:1;min-width:0;padding:32px 48px 80px;max-width:980px}
h1{font-size:28px;margin:.2em 0 .6em}h2{margin-top:1.8em;padding-bottom:.25em;border-bottom:1px solid var(--line)}h1,h2,h3{line-height:1.3}
a{color:var(--pri)}code{background:var(--code);padding:1px 5px;border-radius:4px;font-size:.9em}pre{background:var(--code);padding:12px 14px;border-radius:8px;overflow:auto}pre code{background:none;padding:0}
pre.mermaid{background:var(--soft);border:1px solid var(--line);text-align:center}
.tbl{overflow:auto;margin:1em 0}table{border-collapse:collapse;width:100%;font-size:14px}th,td{border:1px solid var(--line);padding:6px 10px;text-align:left;vertical-align:top}th{background:var(--soft)}
blockquote{margin:1em 0;padding:.2em 1em;border-left:3px solid var(--pri);background:var(--tint);color:var(--mut)}
.desc{background:var(--tint);border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:0 0 1.2em}.desc b{color:var(--pri)}
.src{color:var(--mut);font-size:12px;margin-top:-.4em}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px;margin:1em 0}.card{border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:var(--soft);text-decoration:none;color:var(--fg)}.card:hover{border-color:var(--pri)}.card b{color:var(--pri);display:block}.card span{display:block;font-size:13px;color:var(--mut)}
.mut{color:var(--mut)}.msg{font-size:13px;margin:6px 0}.msg.ok{color:var(--pri)}.msg.err{color:#dc2626}
.q{border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:10px 0;background:var(--soft)}.q[hidden]{display:none}
.q h4{margin:0 0 4px;font-size:14.5px}.q small{color:var(--mut)}.q .opt{display:block;padding:2px 0;font-size:14px}
.q textarea,.q input[type=text],.q select{width:100%;padding:6px 9px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--fg);font:inherit;font-size:14px}
.q table select{min-width:150px}.q .row{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px;align-items:center}
.btn{border:1px solid var(--line);background:var(--bg);color:var(--fg);padding:5px 12px;border-radius:8px;font:inherit;font-size:13.5px;cursor:pointer}
.btn:hover{border-color:var(--pri)}.btn.pri{background:var(--pri);border-color:var(--pri);color:#fff}.btn[disabled]{opacity:.5;cursor:default}
.badge{display:inline-block;font-size:11px;padding:1px 7px;border-radius:99px;border:1px solid var(--line);margin-right:4px;color:var(--mut)}
.badge.inti{border-color:var(--pri);color:var(--pri)}.badge.st-dijawab,.badge.st-default{background:var(--tint);color:var(--pri);border-color:var(--pri)}.badge.st-ditunda{color:#b45309;border-color:#b45309}
.path{display:block;font-size:12px;color:var(--mut);word-break:break-all;background:none;padding:0}p>.path{display:inline}
.tabs{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}.tab{display:inline-flex;align-items:center;gap:8px;border:1px solid var(--line);background:var(--bg);color:var(--fg);padding:6px 12px;border-radius:8px;font:inherit;font-size:13.5px;cursor:pointer}.tab:hover{border-color:var(--pri)}.tab.on{background:var(--pri);border-color:var(--pri);color:#fff}.tab .cnt{font-size:11.5px;padding:1px 7px;border-radius:99px;background:var(--line);color:var(--mut)}.tab.done .cnt{background:var(--tint);color:var(--pri)}.tab.on .cnt{background:rgba(255,255,255,.25);color:#fff}.tabpanel[hidden]{display:none}
.bar{height:8px;border-radius:99px;background:var(--line);overflow:hidden;margin:6px 0}.bar i{display:block;height:100%;background:var(--pri)}
.lock{border:1px solid var(--pri);background:var(--tint);border-radius:10px;padding:8px 12px;margin:10px 0}
@media(max-width:800px){body{display:block}aside{position:static;width:auto;height:auto;border:0}main{padding:20px}}
"""

JS = """
const idx=fetch(ROOT+'search.json').then(r=>r.json());
const q=document.getElementById('q'),res=document.getElementById('res');
q.addEventListener('input',async()=>{const t=q.value.trim().toLowerCase().split(/\\s+/).filter(Boolean);res.innerHTML='';if(!t.length)return;
const d=await idx;const hit=d.filter(p=>t.every(w=>p.k.includes(w))).slice(0,10);
for(const p of hit){const i=p.k.indexOf(t[0]);const s=p.x.substr(Math.max(0,i-p.t.length-30),90);
const a=document.createElement('a');a.href=ROOT+p.u;a.innerHTML='<b></b><small></small>';a.firstChild.textContent=p.t;a.lastChild.textContent='…'+s+'…';res.appendChild(a)}
if(!hit.length)res.textContent='Tidak ada hasil.'});
document.addEventListener('keydown',e=>{if(e.key==='/'&&document.activeElement!==q){e.preventDefault();q.focus()}});
"""

def shell(page, body_html, pages, version):
    root = rel_root(page["url"])
    mer = ""
    if 'class="mermaid"' in body_html:
        mer = ('<script type="module">import m from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";'
               'm.initialize({startOnLoad:true,theme:matchMedia("(prefers-color-scheme:dark)").matches?"dark":"default"});</script>')
    return f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(page["title"])} · naz-dev-kit</title><link rel="stylesheet" href="{root}style.css"></head><body>
<aside><a class="brand" href="{root}index.html">naz-dev-kit</a><div class="ver">v{version} · dokumentasi lokal</div>
<input id="q" type="search" placeholder="Cari… (tekan /)" autocomplete="off"><div id="res"></div>
{nav_html(pages, page["url"], version)}</aside>
<main>{body_html}</main>
<script>const ROOT={json.dumps(root)};{JS}</script>{mer}</body></html>"""

def home(pages, version):
    cards = []
    for p in pages:
        if p["url"].startswith("skill/") and p["sub"] == "SKILL":
            d = p["meta"].get("description", "")
            d = d.split(" Gunakan saat")[0]
            cards.append(f'<a class="card" href="{p["url"]}"><b>{html.escape(p["title"])}</b><span>{html.escape(d)}</span></a>')
    n_ref = sum(1 for p in pages if p["url"].startswith("skill/") and p["sub"] != "SKILL")
    return f"""<h1>naz-dev-kit</h1>
<p>Plugin Claude Code berisi skill untuk mengeksekusi proyek aplikasi, dari brief sampai rilis. Versi <b>{version}</b>: {len(cards)} skill, {n_ref} berkas referensi.</p>
<p>Baru di sini? Mulai dari <a href="panduan-cepat.html">Panduan cepat</a>. Urutan fase ada di <a href="skill/project-execution/alur-fase.html">Alur fase</a>.</p>
<h2>Skill</h2><div class="cards">{''.join(cards)}</div>
<h2>Proyek</h2><div class="cards">
<a class="card" href="proyek.html"><b>Daftar proyek</b><span>Isi pertanyaan Ask dan pantau kemajuan per proyek (butuh --serve)</span></a></div>
<h2>Perintah</h2><div class="cards">
<a class="card" href="perintah/mulai-proyek.html"><b>/naz-dev-kit:mulai-proyek</b><span>Mulai proyek baru dengan alur lengkap</span></a>
<a class="card" href="perintah/catat.html"><b>/naz-dev-kit:catat</b><span>Catat ide perbaikan ke INBOX</span></a>
<a class="card" href="perintah/improve.html"><b>/naz-dev-kit:improve</b><span>Olah INBOX menjadi perbaikan skill</span></a></div>"""


def build():
    pages = collect()
    version = json.loads(read(ROOT / ".claude-plugin/plugin.json"))["version"]
    by_src = {p["src"].resolve(): p["url"] for p in pages if p["src"]}
    skill_refs = {}
    for p in pages:
        if p["url"].startswith("skill/") and p["sub"] and p["sub"] != "SKILL":
            skill_refs.setdefault(p["url"].split("/")[1], {})[p["sub"]] = p["url"]
    OUT.mkdir(exist_ok=True)
    (OUT / "style.css").write_text(CSS, encoding="utf-8")
    index = []
    for p in pages:
        if p["url"] == "index.html":
            body = home(pages, version)
        elif p["url"] == "proyek.html":
            body = proyek_page()
        else:
            body = render_md(p["md"], p, by_src, skill_refs)
            if p["meta"].get("description") and p["url"].startswith("skill/"):
                body = f'<div class="desc"><b>Kapan dipakai.</b> {html.escape(p["meta"]["description"])}</div>' + body
            if not body.lstrip().startswith("<h1"):
                body = f'<h1>{html.escape(p["title"])}</h1>' + body
            if p["src"]:
                body += f'<p class="src">Sumber: <code>{html.escape(str(p["src"].relative_to(ROOT)))}</code></p>'
        f = OUT / p["url"]
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(shell(p, body, pages, version), encoding="utf-8")
        text = plain(body)
        index.append(dict(u=p["url"], t=p["title"], x=text[:4000], k=(p["title"] + " " + text).lower()[:4000]))
    (OUT / "search.json").write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")
    return len(pages)

def newest_source():
    files = [p for d in ("skills", "commands", "hooks", "panduan") for p in (ROOT / d).rglob("*.md")]
    files += [ROOT / f for f in ("CLAUDE.md", "INBOX.md", "CHANGELOG.md", ".claude-plugin/plugin.json", "scripts/build-docs.py")]
    return max(p.stat().st_mtime for p in files if p.exists())



# ---------- proyek dan form Ask ----------

class ApiError(Exception):
    def __init__(self, code, msg):
        super().__init__(msg)
        self.code, self.msg = code, msg

NAMA_OK = re.compile(r"^[\w .-]{1,60}$")
STATUS_OK = ("dijawab", "default", "ditunda")
tulis_lock = threading.Lock()

def atomic_write(path, text):
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".tmp-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        os.replace(tmp, path)
    except BaseException:
        try: os.unlink(tmp)
        except OSError: pass
        raise

def load_registry():
    try:
        d = json.loads(read(CONFIG))
    except (OSError, ValueError):
        return {}
    return {k: v for k, v in d.items() if isinstance(k, str) and isinstance(v, str)} if isinstance(d, dict) else {}

def save_registry(reg):
    CONFIG.parent.mkdir(parents=True, exist_ok=True)
    atomic_write(CONFIG, json.dumps(reg, ensure_ascii=False, indent=2) + "\n")

def proyek_root(nama):
    p = load_registry().get(nama)
    if not p:
        return None
    r = Path(p).expanduser().resolve()
    return r if r.is_dir() else None

def jawaban_file(root):
    return root / "docs" / "ask" / "jawaban.json"

def pastikan_di_dalam(root, f):
    if not f.parent.resolve().is_relative_to(root):
        raise ApiError(403, "Jalur keluar dari folder proyek ditolak")

def baca_jawaban(root, nama):
    f = jawaban_file(root)
    pastikan_di_dalam(root, f)
    try:
        raw = f.read_bytes()
    except OSError:
        return {"versi": 1, "proyek": nama, "jawaban": {}, "terkunci": None, "terkunci_bisnis": None}, "kosong"
    try:
        d = json.loads(raw)
    except ValueError:
        d = None
    if not isinstance(d, dict) or not isinstance(d.get("jawaban"), dict):
        raise ApiError(500, "docs/ask/jawaban.json rusak (bukan JSON dengan kunci 'jawaban'); perbaiki manual")
    return d, hashlib.sha256(raw).hexdigest()[:16]

def berlaku(q, jawaban):
    k = q.get("kondisi")
    if not k:
        return True
    a = jawaban.get(k["id"]) or {}
    return a.get("nilai") is not None and a.get("nilai") != k["bukan"]

def sesuaikan(q, jawaban):
    """Opsi dan default pertanyaan berkunci 'ikut' mengikuti varian jawaban yang diikuti (mis. stack)."""
    if "varian" not in q:
        return q
    acuan = (jawaban.get(q["ikut"]) or {}).get("nilai")
    v = next((v for v in q["varian"] if acuan in v["stack"]), None)
    out = {**q, "default": v.get("default") if v else None}
    opsi = v.get("opsi") if v else None
    if isinstance(opsi, list):
        out["opsi"] = opsi
    elif opsi:
        out["baris"] = [{**b, "opsi": opsi.get(b["id"], b["opsi"])} for b in q["baris"]]
    return out

def cek_nilai(q, nilai):
    t = q["tipe"]
    if t == "teks":
        if not isinstance(nilai, str) or not nilai.strip() or len(nilai) > 2000:
            raise ApiError(400, "Isi jawaban teks (maksimal 2000 karakter)")
        return nilai.strip()
    if t in ("pilih", "ya-tidak"):
        if nilai not in (q.get("opsi") or ["Ya", "Tidak"]):
            raise ApiError(400, "Pilih salah satu opsi")
        return nilai
    if t == "multi":
        if (not isinstance(nilai, list) or not nilai or len(set(map(str, nilai))) != len(nilai)
                or any(v not in q["opsi"] for v in nilai)):
            raise ApiError(400, "Pilih minimal satu opsi yang tersedia")
        return nilai
    if t == "matriks":
        if not isinstance(nilai, dict):
            raise ApiError(400, "Isi semua baris")
        out = {}
        for b in q["baris"]:
            row = nilai.get(b["id"])
            if not isinstance(row, dict):
                raise ApiError(400, f"Baris '{b['label']}' belum diisi")
            out[b["id"]] = {}
            for k in q["kolom"]:
                if row.get(k) not in b["opsi"]:
                    raise ApiError(400, f"{b['label']} / {k}: pilih salah satu opsi")
                out[b["id"]][k] = row[k]
        return out
    raise ApiError(500, f"Tipe pertanyaan tidak dikenal: {t}")

def api_proyek():
    pq = json.loads(read(PERTANYAAN))["pertanyaan"]
    hasil = []
    reg = load_registry()
    for nama in sorted(reg):
        root = proyek_root(nama)
        if not root:
            hasil.append({"nama": nama, "ada": False})
            continue
        try:
            d, _ = baca_jawaban(root, nama)
        except ApiError as e:
            hasil.append({"nama": nama, "ada": True, "galat": e.msg})
            continue
        j = d["jawaban"]
        selesai = lambda q: (j.get(q["id"]) or {}).get("status") in ("dijawab", "ditunda")
        inti = [q for q in pq if q["inti"] and q["ranah"] == "non-bisnis"]
        lain = [q for q in pq if not q["inti"] and q["ranah"] == "non-bisnis" and berlaku(q, j)]
        inti_b = [q for q in pq if q["inti"] and q["ranah"] == "bisnis"]
        lain_b = [q for q in pq if not q["inti"] and q["ranah"] == "bisnis" and berlaku(q, j)]
        fase = None
        try:
            m = re.search(r"Fase aktif:\s*(\S+)", read(root / "docs" / "status.md"))
            fase = m.group(1) if m else None
        except OSError:
            pass
        hasil.append({"nama": nama, "ada": True, "fase": fase, "terkunci": d.get("terkunci"), "terkunci_bisnis": d.get("terkunci_bisnis"),
                      "inti_selesai": sum(map(selesai, inti)), "inti_total": len(inti),
                      "bisnis_inti_selesai": sum(map(selesai, inti_b)), "bisnis_inti_total": len(inti_b),
                      "bisnis_lain_ditangani": sum(1 for q in lain_b if (j.get(q["id"]) or {}).get("status") in STATUS_OK),
                      "bisnis_lain_total": len(lain_b),
                      "lain_ditangani": sum(1 for q in lain if (j.get(q["id"]) or {}).get("status") in STATUS_OK),
                      "lain_total": len(lain)})
    for h in hasil:
        h["path"] = str(reg[h["nama"]])
    return {"proyek": hasil}

def api_pertanyaan(nama):
    root = proyek_root(nama) if nama else None
    if not root:
        raise ApiError(404, "Proyek tidak terdaftar atau foldernya tidak ada")
    d, rev = baca_jawaban(root, nama)
    pq = json.loads(read(PERTANYAAN))
    return {"proyek": nama, "path": str(root), "bagian": pq["bagian"], "pertanyaan": pq["pertanyaan"],
            "jawaban": d["jawaban"], "rev": rev, "terkunci": d.get("terkunci"),
            "terkunci_bisnis": d.get("terkunci_bisnis")}

def api_simpan(p):
    nama, qid, status, rev = p.get("proyek"), p.get("id"), p.get("status"), p.get("rev")
    root = proyek_root(nama) if isinstance(nama, str) else None
    if not root:
        raise ApiError(404, "Proyek tidak terdaftar atau foldernya tidak ada")
    q = {x["id"]: x for x in json.loads(read(PERTANYAAN))["pertanyaan"]}.get(qid)
    if not q:
        raise ApiError(400, "ID pertanyaan tidak dikenal")
    if status not in STATUS_OK:
        raise ApiError(400, "Status harus dijawab, default, atau ditunda")
    catatan = p.get("catatan") or ""
    if not isinstance(catatan, str) or len(catatan) > 500:
        raise ApiError(400, "Catatan maksimal 500 karakter")
    with tulis_lock:
        d, cur = baca_jawaban(root, nama)
        if rev != cur:
            raise ApiError(409, "Berkas berubah sejak form dimuat")
        if d.get("terkunci" if q["ranah"] == "non-bisnis" else "terkunci_bisnis"):
            raise ApiError(423, "Bagian ini sudah terkunci; ubah lewat /naz-dev-kit:project-ask revisi")
        q = sesuaikan(q, d["jawaban"])
        if status == "ditunda":
            nilai = None
        elif status == "default":
            if q["inti"] or q.get("default") is None:
                raise ApiError(400, "Pertanyaan ini tidak boleh memakai default; jawab atau tunda")
            nilai = q["default"]
        else:
            nilai = cek_nilai(q, p.get("nilai"))
        entri = {"nilai": nilai, "status": status, "tanggal": datetime.date.today().isoformat(), "catatan": catatan.strip()}
        d["jawaban"][qid] = entri
        d.setdefault("versi", 1)
        d["proyek"] = d.get("proyek") or nama
        d.setdefault("terkunci", None)
        d.setdefault("terkunci_bisnis", None)
        f = jawaban_file(root)
        f.parent.mkdir(parents=True, exist_ok=True)
        pastikan_di_dalam(root, f)
        teks = json.dumps(d, ensure_ascii=False, indent=2) + "\n"
        atomic_write(f, teks)
        return {"rev": hashlib.sha256(teks.encode("utf-8")).hexdigest()[:16], "jawaban": entri}

PROYEK_JS = r'''
(function(){
const TOKEN="__TOKEN__";
const root=document.getElementById('proyek-app');
function el(tag,attrs,...kids){const e=document.createElement(tag);
 for(const k in (attrs||{})){const v=attrs[k];
  if(k==='class')e.className=v;else if(k==='text')e.textContent=v;
  else if(k.startsWith('on'))e.addEventListener(k.slice(2),v);
  else if(v===true)e.setAttribute(k,'');else if(v!==false&&v!=null)e.setAttribute(k,v)}
 for(const c of kids.flat())if(c!=null)e.append(c.nodeType?c:document.createTextNode(c));return e}
async function api(path,opt){let r;try{r=await fetch(path,opt)}catch(e){const x=new Error('Server tidak terjangkau. Halaman ini butuh: python3 scripts/build-docs.py --serve');x.code=0;throw x}
 let j={};try{j=await r.json()}catch(e){}
 if(!r.ok){const x=new Error(j.galat||('Galat '+r.status));x.code=r.status;throw x}return j}
function msg(node,text,kind){node.textContent=text;node.className='msg '+(kind||'')}
function tampil(v){if(v==null)return '-';if(Array.isArray(v))return v.join(', ');
 if(typeof v==='object')return Object.keys(v).length+' baris';return String(v)}

async function daftar(){
 root.replaceChildren(el('p',{class:'mut',text:'Memuat…'}));
 try{const d=await api('/api/proyek');
  if(!d.proyek.length){root.replaceChildren(el('p',{text:'Belum ada proyek terdaftar. Daftarkan dari terminal:'}),
   el('pre',{},el('code',{text:'python3 scripts/build-docs.py --tambah-proyek NAMA /jalur/ke/proyek'})),
   el('p',{class:'mut',text:'Lalu muat ulang halaman ini.'}));return}
  root.replaceChildren(el('div',{class:'cards'},d.proyek.map(kartu)))
 }catch(e){root.replaceChildren(el('p',{class:'msg err',text:e.message}))}}

function kartu(p){
 if(!p.ada)return el('div',{class:'card'},el('b',{text:p.nama}),el('code',{class:'path',text:p.path}),el('span',{text:'Folder tidak ditemukan. Perbarui lewat --tambah-proyek.'}));
 if(p.galat)return el('div',{class:'card'},el('b',{text:p.nama}),el('code',{class:'path',text:p.path}),el('span',{class:'msg err',text:p.galat}));
 const pct=Math.round(100*p.inti_selesai/Math.max(1,p.inti_total));
 return el('a',{class:'card',href:'#'+encodeURIComponent(p.nama)},el('b',{text:p.nama}),el('code',{class:'path',text:p.path}),
  el('span',{text:'Fase aktif: '+(p.fase||'belum ada docs/status.md')+(p.terkunci?' · fondasi terkunci '+p.terkunci:'')}),
  el('span',{text:'Non-bisnis: inti '+p.inti_selesai+'/'+p.inti_total+' · lainnya '+p.lain_ditangani+'/'+p.lain_total}),
  el('span',{text:'Bisnis (saat brief): inti '+p.bisnis_inti_selesai+'/'+p.bisnis_inti_total+' · lainnya '+p.bisnis_lain_ditangani+'/'+p.bisnis_lain_total+(p.terkunci_bisnis?' · terkunci '+p.terkunci_bisnis:'')}),
  el('div',{class:'bar'},el('i',{style:'width:'+pct+'%'})))}

let S=null;
async function formProyek(nama){
 root.replaceChildren(el('p',{class:'mut',text:'Memuat…'}));
 try{S=await api('/api/pertanyaan?proyek='+encodeURIComponent(nama))}
 catch(e){root.replaceChildren(el('p',{class:'msg err',text:e.message}),el('a',{href:'#',text:'Kembali ke daftar'}));return}
 const head=el('div',{});const prog=el('div',{});const blok={};
 const body=el('div',{});
 const RANAH=[['non-bisnis','Teknis dan proses (ditanyakan di awal, Fase 0)'],['bisnis','Bisnis dan data (ditanyakan setelah fondasi terkunci, saat brief)']];
 S.tabs=[];let aktif=null;
 const pilih=t=>{aktif=t.kunci;for(const x of S.tabs){const on=x.kunci===aktif;x.btn.classList.toggle('on',on);x.btn.setAttribute('aria-selected',on);x.panel.hidden=!on}};
 for(const [rn,jr] of RANAH){
  const bar=el('div',{class:'tabs',role:'tablist'});const panels=el('div',{});
  for(const b of S.bagian){const qs=S.pertanyaan.filter(q=>q.bagian===b.id&&q.ranah===rn);if(!qs.length)continue;
   const t={kunci:rn+'/'+b.id,qs,judul:b.judul};
   t.cnt=el('span',{class:'cnt'});t.btn=el('button',{type:'button',class:'tab',role:'tab',onclick:()=>pilih(t)},el('span',{text:b.judul}),t.cnt);
   t.panel=el('div',{class:'tabpanel',role:'tabpanel',hidden:true},qs.map(q=>(blok[q.id]=buat(q)).node));
   bar.append(t.btn);panels.append(t.panel);S.tabs.push(t);if(!aktif)aktif=t.kunci}
  body.append(el('h3',{class:'ranah',text:jr}),bar,panels)}
 root.replaceChildren(el('p',{},el('a',{href:'#',text:'← Daftar proyek'})),el('h2',{text:nama}),el('p',{},el('code',{class:'path',text:S.path})),head,prog,body);
 head.append(S.terkunci?el('div',{class:'lock',text:'Fondasi non-bisnis terkunci pada '+S.terkunci+'. Bagian itu hanya-baca. Ubah lewat /naz-dev-kit:project-ask revisi.'}):'',
  S.terkunci_bisnis?el('div',{class:'lock',text:'Bagian bisnis terkunci pada '+S.terkunci_bisnis+'. Ubah lewat /naz-dev-kit:project-ask revisi.'}):'');
 S.blok=blok;S.prog=prog;terapkan();pilih(S.tabs.find(x=>x.kunci===aktif)||S.tabs[0])}

function berlakuQ(q){const k=q.kondisi;if(!k)return true;const a=S.jawaban[k.id];return !!a&&a.nilai!=null&&a.nilai!==k.bukan}
function terapkan(){
 const T={'non-bisnis':[0,0,0,0],'bisnis':[0,0,0,0]};
 for(const q of S.pertanyaan){const ok=berlakuQ(q);S.blok[q.id].node.hidden=!ok;if(!ok)continue;
  const st=(S.jawaban[q.id]||{}).status;const t=T[q.ranah];
  if(q.inti){t[0]++;if(st==='dijawab'||st==='ditunda')t[1]++}else{t[2]++;if(st)t[3]++}}
 for(const t of S.tabs){let n=0,ok=0;for(const q of t.qs){if(!berlakuQ(q))continue;n++;const st=(S.jawaban[q.id]||{}).status;if(st==='dijawab'||st==='default')ok++}
  t.cnt.textContent=ok+'/'+n;t.btn.classList.toggle('done',n>0&&ok===n)}
 const unit=(rn,judul,aksi)=>{const [inti,intiOk,lain,lainOk]=T[rn];const pct=Math.round(100*intiOk/Math.max(1,inti));
  return el('div',{},el('b',{text:judul}),el('div',{class:'bar'},el('i',{style:'width:'+pct+'%'})),
   el('p',{class:'mut',text:'Pertanyaan inti '+intiOk+'/'+inti+' · lainnya ditangani '+lainOk+'/'+lain+' (sisanya memakai default saat dikunci).'}),
   intiOk===inti?el('p',{class:'msg ok',text:'Semua pertanyaan inti selesai. Langkah berikut di Claude: '+aksi}):'')};
 S.prog.replaceChildren(unit('non-bisnis','Non-bisnis (Fase 0)','/naz-dev-kit:project-ask kunci.'),
  unit('bisnis','Bisnis (saat brief)','/naz-dev-kit:project-ask kunci bisnis.'))}

function sesuaikan(q){
 if(!q.varian)return q;
 const acuan=(S.jawaban[q.ikut]||{}).nilai;const v=q.varian.find(x=>x.stack.includes(acuan));
 const out=Object.assign({},q,{default:v&&v.default!=null?v.default:null});
 if(v&&v.opsi){if(Array.isArray(v.opsi))out.opsi=v.opsi;else out.baris=q.baris.map(b=>Object.assign({},b,{opsi:v.opsi[b.id]||b.opsi}))}
 return out}
function cocok(q,v){if(v==null)return true;
 if(q.tipe==='matriks')return q.baris.every(b=>q.kolom.every(k=>v[b.id]&&b.opsi.includes(v[b.id][k])));
 return !q.opsi||[].concat(v).every(x=>q.opsi.includes(x))}

function buat(asal){
 const q=sesuaikan(asal);
 const node=el('div',{class:'q',id:'q-'+q.id});
 const a0=S.jawaban[q.id];const dis=!!(q.ranah==='bisnis'?S.terkunci_bisnis:S.terkunci);
 const opsi=q.opsi||['Ya','Tidak'];
 let ambil,isi;
 if(q.tipe==='teks'){const t=el('textarea',{rows:2,disabled:dis});ambil=()=>t.value;isi=v=>{t.value=v==null?'':v};node.ctl=t}
 else if(q.tipe==='pilih'||q.tipe==='ya-tidak'){const g=el('div',{});const rs=opsi.map(o=>{const r=el('input',{type:'radio',name:q.id,value:o,disabled:dis});g.append(el('label',{class:'opt'},r,' '+o));return r});
  ambil=()=>{const r=rs.find(x=>x.checked);return r?r.value:null};isi=v=>rs.forEach(r=>r.checked=(r.value===v));node.ctl=g}
 else if(q.tipe==='multi'){const g=el('div',{});const cs=opsi.map(o=>{const c=el('input',{type:'checkbox',value:o,disabled:dis});g.append(el('label',{class:'opt'},c,' '+o));return c});
  ambil=()=>cs.filter(c=>c.checked).map(c=>c.value);isi=v=>cs.forEach(c=>c.checked=Array.isArray(v)&&v.includes(c.value));node.ctl=g}
 else if(q.tipe==='matriks'){const sel={};
  const tb=el('table',{},el('tr',{},el('th',{text:''}),q.kolom.map(k=>el('th',{text:k}))),
   q.baris.map(b=>el('tr',{},el('td',{text:b.label}),q.kolom.map(k=>{
    const s=el('select',{disabled:dis},el('option',{value:'',text:'—'}),b.opsi.map(o=>el('option',{value:o,text:o})));sel[b.id+'|'+k]=s;return el('td',{},s)}))));
  ambil=()=>{const o={};for(const b of q.baris){o[b.id]={};for(const k of q.kolom)o[b.id][k]=sel[b.id+'|'+k].value}return o};
  isi=v=>{for(const b of q.baris)for(const k of q.kolom)sel[b.id+'|'+k].value=(v&&v[b.id]&&v[b.id][k])||''};node.ctl=el('div',{class:'tbl'},tb)}
 const cat=el('input',{type:'text',placeholder:'Catatan (opsional)',maxlength:500,disabled:dis});
 const st=el('span',{});const info=el('div',{class:'msg'});
 function tandai(a){st.replaceChildren(a?el('span',{class:'badge st-'+a.status,text:a.status+' · '+a.tanggal}):el('span',{class:'badge',text:'belum'}))}
 function muat(a){if(a&&a.nilai!=null)isi(a.nilai);else if(q.default!=null)isi(q.default);else isi(null);cat.value=(a&&a.catatan)||'';tandai(a);
  if(q.ikut){const basi=a&&(!cocok(q,a.nilai)||(a.status==='default'&&JSON.stringify(a.nilai)!==JSON.stringify(q.default)));
   msg(info,basi?'Jawaban tersimpan tidak cocok dengan '+q.ikut+' sekarang; periksa lalu simpan ulang.':'',basi?'err':'')}}
 async function kirim(status){
  const body={proyek:S.proyek,rev:S.rev,id:q.id,status,catatan:cat.value};if(status==='dijawab')body.nilai=ambil();
  msg(info,'Menyimpan…');
  try{const r=await api('/api/jawaban',{method:'POST',headers:{'Content-Type':'application/json','X-Token':TOKEN},body:JSON.stringify(body)});
   S.rev=r.rev;S.jawaban[q.id]=r.jawaban;muat(r.jawaban);
   for(const p of S.pertanyaan.filter(p=>p.ikut===q.id)){const n=buat(p);S.blok[p.id].node.replaceWith(n.node);S.blok[p.id]=n}
   terapkan();msg(info,'Tersimpan','ok')}
  catch(e){if(e.code===409){msg(info,'Berkas berubah di luar form (mungkin oleh sesi Claude). Memuat ulang…','err');setTimeout(()=>formProyek(S.proyek),1200)}
   else msg(info,e.message,'err')}}
 const b1=el('button',{class:'btn pri',type:'button',text:'Simpan jawaban',disabled:dis,onclick:()=>kirim('dijawab')});
 const b2=(!q.inti&&q.default!=null)?el('button',{class:'btn',type:'button',text:'Pakai default',disabled:dis,onclick:()=>kirim('default')}):null;
 const b3=el('button',{class:'btn',type:'button',text:'Tunda',disabled:dis,onclick:()=>kirim('ditunda')});
 node.append(el('h4',{},el('small',{text:q.id+' '}),q.pertanyaan),
  el('div',{},el('span',{class:'badge'+(q.inti?' inti':''),text:q.inti?'inti':'default tersedia'}),el('span',{class:'badge',text:q.ranah}),st,
   el('small',{text:' dibaca oleh: '+q.dibaca_oleh.join(', ')})),
  q.kondisi?el('small',{class:'mut',text:'Berlaku bila '+q.kondisi.id+' bukan "'+q.kondisi.bukan+'"'}):'',
  q.ikut?el('div',{},el('small',{class:'mut',text:'Opsi dan default mengikuti '+q.ikut+' (simpan '+q.ikut+' dulu)'})):'',
  node.ctl,
  (!q.inti&&q.default!=null)?el('div',{},el('small',{text:'Default: '+tampil(q.default)})):'',
  q.catatan?el('div',{},el('small',{text:q.catatan})):'',
  cat,el('div',{class:'row'},b1,b2,b3,info));
 muat(a0);return {node}}

function route(){const n=decodeURIComponent(location.hash.slice(1));if(n)formProyek(n);else daftar()}
window.addEventListener('hashchange',route);route();
})();
'''

def proyek_page():
    return ('<h1>Proyek</h1><p class="mut">Isi pertanyaan Ask per proyek. Form hanya menulis '
            '<code>docs/ask/jawaban.json</code>; fondasi dikunci lewat <code>/naz-dev-kit:project-ask kunci</code> di Claude.</p>'
            '<div id="proyek-app"></div><script>' + PROYEK_JS.replace("__TOKEN__", TOKEN) + '</script>')

# ---------- server ----------

class Handler(SimpleHTTPRequestHandler):
    lock = threading.Lock()
    built = 0.0
    port = 0

    def _host_ok(self):
        h = self.headers.get("Host", "")
        if h not in (f"127.0.0.1:{self.port}", f"localhost:{self.port}"):
            return False
        o = self.headers.get("Origin")
        return o is None or o == f"http://{h}"

    def _json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _api(self, method):
        try:
            if not self._host_ok():
                raise ApiError(403, "Host atau Origin tidak diizinkan")
            u = urllib.parse.urlparse(self.path)
            qs = urllib.parse.parse_qs(u.query)
            if method == "GET" and u.path == "/api/proyek":
                return self._json(200, api_proyek())
            if method == "GET" and u.path == "/api/pertanyaan":
                return self._json(200, api_pertanyaan((qs.get("proyek") or [""])[0]))
            if method == "POST" and u.path == "/api/jawaban":
                if not secrets.compare_digest(self.headers.get("X-Token", ""), TOKEN):
                    raise ApiError(403, "Token tidak valid; muat ulang halaman")
                if not self.headers.get("Content-Type", "").startswith("application/json"):
                    raise ApiError(415, "Harus application/json")
                n = int(self.headers.get("Content-Length") or 0)
                if n <= 0 or n > 65536:
                    raise ApiError(413, "Ukuran isi tidak valid")
                try:
                    p = json.loads(self.rfile.read(n))
                except ValueError:
                    raise ApiError(400, "JSON tidak valid")
                if not isinstance(p, dict):
                    raise ApiError(400, "JSON harus objek")
                return self._json(200, api_simpan(p))
            raise ApiError(404, "Endpoint tidak ada")
        except ApiError as e:
            self._json(e.code, {"galat": e.msg})
        except Exception as e:
            print(f"Galat API: {e}", file=sys.stderr)
            self._json(500, {"galat": "Galat server"})

    def do_POST(self):
        if self.path.startswith("/api/"):
            return self._api("POST")
        self.send_error(405)

    def do_GET(self):
        if self.path.startswith("/api/"):
            return self._api("GET")
        with Handler.lock:
            m = newest_source()
            if m > Handler.built:
                try: build()
                except Exception as e: print(f"Gagal membangun ulang: {e}", file=sys.stderr)
                Handler.built = m
        super().do_GET()
    def log_message(self, *a): pass

def main():
    ap = argparse.ArgumentParser(description="Dokumentasi lokal naz-dev-kit")
    ap.add_argument("--serve", action="store_true", help="sajikan di localhost")
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--tambah-proyek", nargs=2, metavar=("NAMA", "PATH"), help="daftarkan proyek untuk form Ask")
    ap.add_argument("--hapus-proyek", metavar="NAMA", help="lepas proyek dari daftar (folder proyek tidak disentuh)")
    ap.add_argument("--daftar-proyek", action="store_true", help="tampilkan proyek terdaftar")
    a = ap.parse_args()
    if a.tambah_proyek:
        nama, path = a.tambah_proyek
        if not NAMA_OK.match(nama):
            sys.exit("Nama proyek: 1-60 karakter huruf, angka, spasi, titik, tanda hubung, garis bawah.")
        r = Path(path).expanduser().resolve()
        if not r.is_dir():
            sys.exit(f"Folder tidak ditemukan: {r}")
        reg = load_registry(); reg[nama] = str(r); save_registry(reg)
        print(f"Terdaftar: {nama} -> {r}\nDaftar di {CONFIG}")
        return
    if a.hapus_proyek:
        reg = load_registry()
        if reg.pop(a.hapus_proyek, None) is None:
            sys.exit("Proyek tidak ada di daftar.")
        save_registry(reg); print(f"Dilepas dari daftar: {a.hapus_proyek}")
        return
    if a.daftar_proyek:
        reg = load_registry()
        for k, v in sorted(reg.items()):
            print(f"{k}\t{v}")
        if not reg:
            print(f"Belum ada proyek terdaftar ({CONFIG}).")
        return
    n = build()
    print(f"{n} halaman dibangun di {OUT.relative_to(ROOT)}/")
    if not a.serve:
        return
    Handler.built = newest_source()
    Handler.port = a.port
    try:
        srv = ThreadingHTTPServer(("127.0.0.1", a.port), partial(Handler, directory=str(OUT)))
    except OSError as e:
        sys.exit(f"Port {a.port} tidak bisa dipakai ({e}). Coba --port lain.")
    print(f"Dokumentasi: http://127.0.0.1:{a.port}  (Ctrl+C untuk berhenti; halaman dibangun ulang saat sumber berubah)")
    try: srv.serve_forever()
    except KeyboardInterrupt: print()

if __name__ == "__main__":
    main()
