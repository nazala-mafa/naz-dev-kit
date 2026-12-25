#!/usr/bin/env python3
"""Validasi struktur plugin naz-dev-kit. Exit 1 bila ada galat; TODO hanya peringatan."""
import json, re, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
errors, warnings = [], []

for f in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
    try:
        json.loads((root / f).read_text())
    except Exception as e:
        errors.append(f"{f}: JSON tidak valid ({e})")

try:
    version = json.loads((root / ".claude-plugin/plugin.json").read_text())["version"]
except Exception:
    version = None

for skill in sorted((root / "skills").glob("*/SKILL.md")):
    folder = skill.parent.name
    text = skill.read_text()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{skill.relative_to(root)}: frontmatter tidak ada")
        continue
    fm = dict(l.split(": ", 1) for l in m.group(1).splitlines() if ": " in l)
    if fm.get("name") != folder:
        errors.append(f"{folder}: name '{fm.get('name')}' harus sama dengan nama folder")
    if not fm.get("description"):
        errors.append(f"{folder}: description kosong")
    credit = re.search(r"naz-dev-kit v(\S+)", text)
    if not credit or credit.group(1) != version:
        errors.append(f"{folder}: baris kredit tidak sama dengan versi plugin ({version})")
    for ref in re.findall(r"references/[\w.-]+\.md", text):
        if not (skill.parent / ref).exists():
            errors.append(f"{folder}: referensi {ref} tidak ditemukan")

changelog = (root / "CHANGELOG.md").read_text()
if version and f"v{version}" not in changelog:
    errors.append(f"CHANGELOG.md: tidak ada entri v{version}")

for md in root.rglob("*.md"):
    if ".git" in md.parts:
        continue
    if "TODO" in md.read_text() and md.name not in ("CLAUDE.md", "CHANGELOG.md", "INBOX.md"):
        warnings.append(f"{md.relative_to(root)}: masih ada TODO")

for w in warnings:
    print(f"::warning::{w}")
for e in errors:
    print(f"::error::{e}")
sys.exit(1 if errors else 0)
