#!/usr/bin/env python3
"""Bangun dan sajikan dokumentasi naz-dev-kit di localhost.

Sumber tunggal: SKILL.md, references/, commands/, hooks/, CHANGELOG.md, INBOX.md, CLAUDE.md,
dan panduan/*.md. Keluaran ada di site/ (tidak di-commit).

  python3 scripts/build-docs.py                bangun saja
  python3 scripts/build-docs.py --serve        bangun, sajikan di http://127.0.0.1:8000 (bangun ulang otomatis)
  python3 scripts/build-docs.py --serve --port 9000
"""
import argparse, html, json, re, sys, threading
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
    for g, items in groups.items():
        if g.startswith("Skill: "):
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
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px;margin:1em 0}.card{border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:var(--soft);text-decoration:none;color:var(--fg)}.card:hover{border-color:var(--pri)}.card b{color:var(--pri);display:block}.card span{font-size:13px;color:var(--mut)}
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
<p>Plugin Claude Code berisi skill pribadi Naz untuk mengeksekusi proyek aplikasi, dari brief sampai rilis. Versi <b>{version}</b>: {len(cards)} skill, {n_ref} berkas referensi.</p>
<p>Baru di sini? Mulai dari <a href="panduan-cepat.html">Panduan cepat</a>. Urutan fase ada di <a href="skill/project-execution/alur-fase.html">Alur fase</a>.</p>
<h2>Skill</h2><div class="cards">{''.join(cards)}</div>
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


# ---------- server ----------

class Handler(SimpleHTTPRequestHandler):
    lock = threading.Lock()
    built = 0.0
    def do_GET(self):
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
    a = ap.parse_args()
    n = build()
    print(f"{n} halaman dibangun di {OUT.relative_to(ROOT)}/")
    if not a.serve:
        return
    Handler.built = newest_source()
    try:
        srv = ThreadingHTTPServer(("127.0.0.1", a.port), partial(Handler, directory=str(OUT)))
    except OSError as e:
        sys.exit(f"Port {a.port} tidak bisa dipakai ({e}). Coba --port lain.")
    print(f"Dokumentasi: http://127.0.0.1:{a.port}  (Ctrl+C untuk berhenti; halaman dibangun ulang saat sumber berubah)")
    try: srv.serve_forever()
    except KeyboardInterrupt: print()

if __name__ == "__main__":
    main()
