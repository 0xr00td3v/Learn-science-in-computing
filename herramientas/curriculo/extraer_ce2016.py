"""Extrae las 135 unidades de conocimiento de Computer Engineering (CE2016, publicadas en csed.acm.org como 'CE Mockup'):
código, título y resultados de aprendizaje literales. Salida: investigacion/datos/ce2016.json"""
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "herramientas"))
from lib import webcheck  # noqa: E402

AREAS = {"CAE": ("Circuits and Electronics", 12), "CAL": ("Computing Algorithms", 10), "CAO": ("Computer Architecture and Organization", 11),
         "DIG": ("Digital Design", 11), "ESY": ("Embedded Systems", 13), "NWK": ("Computer Networks", 11),
         "PPP": ("Preparation for Professional Practice", 11), "SEC": ("Information Security", 11), "SGP": ("Signal Processing", 11),
         "SPE": ("Systems and Project Engineering", 12), "SRM": ("System Resource Management", 8), "SWD": ("Software Design", 14)}


def main():
    out = {"fuente": "ACM/IEEE-CS, Computer Engineering Curricula (CE2016), unidades publicadas en csed.acm.org (CE Mockup, 2025)",
           "url": "https://csed.acm.org/mockup-ce/", "areas": []}
    for code, (name, n) in AREAS.items():
        area = {"codigo": f"CE-{code}", "nombre": name, "unidades": []}
        for i in range(1, n + 1):
            url = f"https://csed.acm.org/ce-{code.lower()}{i}/"
            try:
                data, ct, final = webcheck.fetch(url)
            except webcheck.FetchError as e:
                area["unidades"].append({"codigo": f"CE-{code}{i}", "nombre": None, "error": str(e), "url": url})
                continue
            t = webcheck.norm_keep(webcheck.to_text(data, ct, final))
            m = re.search(rf"CE-{code}{i}-(.+?) CS Core:", t)
            res = re.search(r"Core Learning Outcomes: (.+?) Suggestions Accepted", t)
            outcomes = [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", res.group(1))] if res else []
            area["unidades"].append({"codigo": f"CE-{code}{i}", "nombre": m.group(1).strip() if m else None, "resultados": outcomes, "url": url})
            time.sleep(0.3)
        out["areas"].append(area)
        print(code, sum(1 for u in area["unidades"] if u.get("nombre")), "/", n)
    p = ROOT / "investigacion" / "datos" / "ce2016.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
