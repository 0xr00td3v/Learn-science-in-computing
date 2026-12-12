"""Extrae el índice de SWEBOK v4.0 (página oficial de temas): capítulos, secciones y subsecciones. Salida: investigacion/datos/swebok4.json"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "herramientas"))
from lib import webcheck  # noqa: E402

URL = "https://www.computer.org/education/bodies-of-knowledge/software-engineering/topics"


def main():
    data, ct, final = webcheck.fetch(URL)
    text = webcheck.norm_keep(webcheck.to_text(data, ct, final))
    body = text[text.find("Chapter 1: Software Requirements Fundamentals 1."):]
    parts = re.split(r"(Chapter \d+[:.] [^0-9]+?)(?= 1\. )", body)
    caps = []
    for i in range(1, len(parts) - 1, 2):
        m = re.match(r"Chapter (\d+)[:.] (.+)", parts[i].strip())
        sec_text = parts[i + 1]
        secciones, cur = [], None
        for mm in re.finditer(r"(?<![\d.])(\d+)\.(\d+)?\.?\s+(.+?)(?=\s+\d+\.\d*\.?\s+[A-Z]|$)", sec_text):
            n1, n2, t = mm.group(1), mm.group(2), re.sub(r"\[\d+\*?\]", "", mm.group(3)).strip(" .")
            if len(t) > 140 or not t:
                continue
            if n2 is None:
                cur = {"n": int(n1), "titulo": t, "temas": []}
                secciones.append(cur)
            elif cur is not None and int(n1) == cur["n"]:
                cur["temas"].append(f"{n1}.{n2} {t}")
        caps.append({"capitulo": int(m.group(1)), "titulo": m.group(2).strip(), "secciones": secciones})
    out = {"fuente": "IEEE Computer Society, SWEBOK Guide V4.0 (topics page)", "url": URL, "sha256": hashlib.sha256(data).hexdigest(), "capitulos": caps}
    p = ROOT / "investigacion" / "datos" / "swebok4.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("capítulos", len(caps), "secciones", sum(len(c["secciones"]) for c in caps), "subsecciones", sum(len(s["temas"]) for c in caps for s in c["secciones"]))


if __name__ == "__main__":
    main()
