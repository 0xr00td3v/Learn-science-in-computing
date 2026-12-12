"""Descarga una página pública (https, anti-SSRF, caché) y muestra su texto. Uso: python3 tools/leer.py URL [regex] [contexto]"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import webcheck  # noqa: E402

url = sys.argv[1]
data, ct, final = webcheck.fetch(url)
text = webcheck.norm_keep(webcheck.to_text(data, ct, final))
if len(sys.argv) > 2:
    ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    for m in re.finditer(sys.argv[2], text, re.I):
        print("…", text[max(0, m.start() - ctx): m.end() + ctx], "…\n")
else:
    print(text[:20000])
