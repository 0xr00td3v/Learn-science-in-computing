---
id: actualidad
tipo: metodo
titulo: Actualidad científica y tecnológica
---

# Actualidad científica y tecnológica

**Objetivo:** enterarte de lo nuevo **y** saber qué necesitas para entenderlo, sin confundir un titular con un resultado establecido.

## Fuentes (verificadas el 2026-12-11)
`actualidad/fuentes.opml` contiene 28 feeds que respondían ese día, clasificados por **tipo de evidencia** y asociados a un área:
- **estándar:** RFC Editor (RFC publicados), W3C News.
- **preprint (sin revisión por pares):** arXiv por categoría (cs.AI, cs.AR, cs.CC, cs.CL, cs.CR, cs.DB, cs.DC, cs.DS, cs.FL, cs.GR, cs.HC, cs.LG, cs.LO, cs.NI, cs.OS, cs.PL, cs.SE, math.NA).
- **lanzamiento:** versiones del kernel Linux, Python Insider, Rust Blog, LLVM Blog.
- **noticia:** LWN.net, Quanta Magazine (Computer Science), IEEE Spectrum (Computing), Hacker News (agregador: contrastar siempre).
No respondieron: Communications of the ACM (bloquea descargas automáticas) y el feed de publicaciones de NIST CSRC (404). Puedes importar el OPML en cualquier lector RSS.

## Jerarquía de confianza
1. Estándar publicado o artículo revisado por pares → hecho establecido (con sus límites).
2. Preprint → resultado preliminar: puede cambiar o no sostenerse.
3. Lanzamiento → hecho técnico (existe una versión) pero no una evaluación.
4. Noticia o agregador → pista para investigar, nunca fuente final.
5. Predicción → opinión; anótala como tal.

## Rutina sugerida (manual, sin servicios recurrentes)
1. Una vez por semana: `python3 sistema/actualidad/actualidad.py` → crea `actualidad/bandeja/AAAA-MM-DD.md` con titulares nuevos agrupados por área.
2. Elige 1-3 que te interesen. Para cada uno, plantilla **Noticia o avance**: tipo de evidencia, qué dice en una frase y **qué nodos del roadmap necesitas para entenderlo**.
3. Si te lleva a una fuente primaria, añádela a la biblioteca.

*No se ha activado ningún proceso automático ni servicio externo. Si quieres que la bandeja se genere sola, hay que decidirlo expresamente.*
