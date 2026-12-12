"""Extrae del informe oficial CS2023 (HTML) las áreas, unidades de conocimiento (KU) y temas de primer nivel con su nivel
(CS Core / KA Core / Non-core). Salida: investigacion/datos/cs2023.json. Determinista; la procedencia es literal."""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "investigacion" / "fuentes-primarias" / "CS2023-Report.htm"
OUT = ROOT / "investigacion" / "datos" / "cs2023.json"


def clean(t):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", t, flags=re.S)
    t = re.sub(r"</?(li|p|h\d|br|tr|ol|ul|div|td)[^>]*>", "\n", t, flags=re.I)
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("�", " ")
    return [re.sub(r"\s+", " ", l).strip() for l in t.split("\n")]


def main():
    raw = SRC.read_text(encoding="utf-8", errors="replace")
    body = raw[raw.find(">Body of Knowledge<"):]
    heads = [(m.start(), int(m.group(1)), re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", m.group(2)))).strip())
             for m in re.finditer(r"<h(\d)[^>]*>(.*?)</h\1>", body, re.S | re.I)]
    areas, cur_area = [], None
    for k, (pos, lvl, title) in enumerate(heads):
        m_area = re.match(r"^(.+?) \(([A-Z]{2,3})\)$", title)
        if lvl == 1 and m_area:
            cur_area = {"codigo": m_area.group(2), "nombre": m_area.group(1), "unidades": []}
            areas.append(cur_area)
            continue
        m_ku = re.match(r"^([A-Z]{2,3}-[A-Za-z]+): (.+)$", title)
        if lvl == 3 and m_ku and cur_area and m_ku.group(1).startswith(cur_area["codigo"] + "-"):
            end = heads[k + 1][0] if k + 1 < len(heads) else len(body)
            seg = body[pos:end]
            cur_area["unidades"].append({"codigo": m_ku.group(1), "nombre": m_ku.group(2).strip(), "temas": temas(seg),
                                         "ver_tambien": sorted(set(re.findall(r"See also:\s*([^)]*)\)", " ".join(clean(seg))) and
                                                                   [c for grp in re.findall(r"See also:\s*([^)]*)\)", " ".join(clean(seg)))
                                                                    for c in re.findall(r"[A-Z]{2,3}-[A-Za-z]+", grp)] or [])),
                                         "resultados": resultados(seg)})
            continue
        if lvl == 2 and title.lower().startswith("mathematics requirements") and cur_area:
            end = heads[k + 1][0] if k + 1 < len(heads) else len(body)
            cur_area["requisitos_matematicos"] = " ".join(l for l in clean(body[pos:end]) if l)[len(title):].strip()[:1500]
    data = {"fuente": "ACM/IEEE-CS/AAAI, Computer Science Curricula 2023 (CS2023)", "url": "https://csed.acm.org/wp-content/uploads/2025/11/CS2023-Report.htm",
            "sha256": hashlib.sha256(SRC.read_bytes()).hexdigest(), "areas": areas}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    n_ku = sum(len(a["unidades"]) for a in areas)
    n_t = sum(len(u["temas"]) for a in areas for u in a["unidades"])
    print(f"áreas={len(areas)} unidades={n_ku} temas={n_t}")


def resultados(seg):
    """Resultados de aprendizaje ilustrativos (literales), primer nivel."""
    lines = [l for l in clean(seg) if l]
    try:
        i = next(k for k, l in enumerate(lines) if l.startswith("Illustrative Learning Outcomes"))
    except StopIteration:
        return []
    out, cur = [], None
    for l in lines[i + 1:]:
        if re.match(r"^(Professional Dispositions|Mathematics Requirements|Course Packaging)", l):
            break
        if re.match(r"^(CS Core|KA Core|Non-core)\b", l, re.I):
            continue
        m = re.match(r"^(\d{1,2})\.\s*(.*)$", l)
        if m:
            cur = {"n": int(m.group(1)), "texto": m.group(2)}
            out.append(cur)
        elif re.match(r"^([a-z]|[ivx]+)\.\s", l):
            cur = None
        elif cur is not None and len(cur["texto"]) < 220:
            cur["texto"] = (cur["texto"] + " " + l).strip()
    return [{"n": o["n"], "texto": re.sub(r"\s+", " ", o["texto"]).strip()} for o in out if o["texto"]][:12]


def temas(seg):
    lines = [l for l in clean(seg) if l]
    out, tier, cur, started = [], None, None, False
    for l in lines:
        if re.match(r"^(Illustrative )?Learning Outcomes", l, re.I) or l.startswith("Illustrative Learning"):
            break
        mt = re.match(r"^(CS Core|KA Core|Non-core)\b", l, re.I)
        if mt:
            tier, started = {"cs core": "CS Core", "ka core": "KA Core", "non-core": "Non-core"}[mt.group(1).lower()], True
            continue
        if not started:
            continue
        mnum = re.match(r"^(\d{1,2})\.\s*(.*)$", l)
        if mnum:
            cur = {"n": int(mnum.group(1)), "nivel": tier, "texto": mnum.group(2)}
            out.append(cur)
            continue
        if re.match(r"^([a-z]|[ivx]+)\.\s*(.*)$", l):
            cur = None          # subtema: se ignora (granularidad = tema de primer nivel)
            continue
        if cur is not None and len(cur["texto"]) < 160:
            cur["texto"] = (cur["texto"] + " " + l).strip()
    for t in out:
        t["texto"] = re.sub(r"\s*\(See also:[^)]*\)", "", t["texto"]).strip(" :;,")
        t["texto"] = re.sub(r"\s+", " ", t["texto"])
    return [t for t in out if t["texto"]]


if __name__ == "__main__":
    sys.exit(main())
