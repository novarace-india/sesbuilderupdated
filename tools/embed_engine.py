#!/usr/bin/env python3
"""Embed the StartList Builder (the proven list engine) into ses-builder/index.html.

The universal builder stays ONE file: the list builder's complete HTML is stored gzip+base64
inside <script id="lbEngine" type="application/x-gzip-base64">…</script> and started in a
hidden frame at run time. Its list code is used exactly as it is in the StartList Builder.

Run again whenever the StartList Builder changes:
    python3 ses-builder/tools/embed_engine.py [path/to/rr14_startlist_builder.html]
"""
import base64, gzip, hashlib, re, sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDEX = HERE.parent / "index.html"
DEFAULT_ENGINE = HERE.parents[1] / "Old ListGeneratorProjects" / "SplitsGenerator" / "rr14_startlist_builder.html"

engine = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_ENGINE
raw = engine.read_bytes()
b64 = base64.b64encode(gzip.compress(raw, 9, mtime=0)).decode()
sha = hashlib.sha256(raw).hexdigest()[:12]
stamp = datetime.fromtimestamp(engine.stat().st_mtime).strftime("%Y-%m-%d %H:%M")

html = INDEX.read_text(encoding="utf-8")
pat = re.compile(r'(<script id="lbEngine" type="application/x-gzip-base64"[^>]*>)(.*?)(</script>)', re.S)
if not pat.search(html):
    sys.exit('No <script id="lbEngine" type="application/x-gzip-base64"> block in index.html')
open_tag = f'<script id="lbEngine" type="application/x-gzip-base64" data-src="{engine.name}" data-sha="{sha}" data-date="{stamp}">'
html = pat.sub(lambda m: open_tag + b64 + m.group(3), html, count=1)
INDEX.write_text(html, encoding="utf-8")
print(f"Embedded {engine.name} ({len(raw):,} bytes, sha {sha}, {stamp}) → {len(b64):,} chars in {INDEX.name}")
