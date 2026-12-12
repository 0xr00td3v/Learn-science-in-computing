---
tipo: informe
---

# Limitaciones conocidas y propuestas de mejora

## Limitaciones de la v1
1. **Alcance.** Desarrollo profundo en matemáticas (incluida la base elemental), ciencias de la computación e ingeniería de software; básico en física, electrónica, historia y aprendizaje; **esqueleto** en 12 áreas (telecomunicaciones, control, robótica, computación científica y cuántica, ciencia de datos, bioinformática, ingeniería de sistemas, filosofía de la ciencia, química, biología, ciencias cognitivas). Ciencias de la Tierra, medicina, agricultura y otras ingenierías quedan fuera.
2. **Temas en inglés.** Los temas y objetivos de CS2023 y SWEBOK son literales, en el idioma original; solo los títulos de áreas y unidades están traducidos.
3. **Unidades propias.** Las de física, electrónica, señales, embebidos, cálculo, análisis numérico, historia y aprendizaje son síntesis propia, porque CE2016 publica solo 3 de sus 135 unidades. Están marcadas con procedencia `sintesis` o `decision` en [[Trazabilidad]].
4. **Copyright (ver `docs/legal.md` del repositorio).** Los temas y objetivos literales de CS2023 (© ACM, IEEE, AAAI) y las secciones de SWEBOK v4 (© IEEE) están en el vault y en git para estudio personal, con atribución. **No publiques el vault ni el repositorio** sin revisar ese punto. El HTML completo de CS2023 se guarda fuera de git.
5. **Biblioteca.** "Verificada" significa que **los metadatos existen y coinciden**, no que alguien haya leído la fuente. Varias son de acceso restringido, y no se descargó ninguna copia local de PDF.
6. **Prerrequisitos.** Solo existen entre áreas, no entre unidades. Los que tienen base `fuente` proceden de los requisitos matemáticos de CS2023; el resto son síntesis de currículos (OSSU, TYCS, MIT) o decisiones.
7. **Mapas.**
   - El mapa maestro completo (≈1.900 nodos) necesita zoom.
   - La vista de prerrequisitos reduce los cruces con un heurístico, pero no los elimina.
   - Los anchos del texto son aproximados (fuente monoespaciada).
8. **Bases.** Las vistas `.base` requieren Obsidian ≥ 1.9. No se ha podido abrir el vault en Obsidian desde el servidor para comprobarlas visualmente.
9. **Preguntas de área.** Son propuestas de la IA, marcadas como `decision`; no proceden de ninguna fuente.
10. **Investigación pendiente.**
    - Currículos de Asia y América Latina.
    - PDF de MSC2020 y FORD.
    - Línea temporal histórica con fuentes primarias por época.
11. **Orquestador anterior.** Sigue en el repositorio, parado y deshabilitado (ADR 0011). No forma parte del vault.
12. **Especializaciones y aplicaciones.** Las especializaciones existen como subrutas de [[Ruta - Especializaciones]], todas en esqueleto. Las aplicaciones no son nodos propios: los temas *Non-core* de CS2023, el área *Plataformas especializadas* y la categoría de arXiv de cada área hacen ese papel.
13. **Rama de git.** Este trabajo vive en la rama `feat/HU-master-roadmap-01`, porque un hook de un plugin tuyo impide commits en `main`. Si cambias a `main`, el vault no aparece; fusionarlo es decisión tuya.

14. **Rutas (v2).** El corte profundo llega hasta temas de paginación (Ciencias de la computación → Sistemas computacionales → Sistemas
    operativos → Memoria → Memoria virtual). Otras rutas tienen uno o dos niveles; las *Especializaciones* están en esqueleto, con criterio de
    dominio pendiente. El orden de las rutas es `fuente` cuando sigue el índice de un libro y `sintesis` o `decision` en el resto.
15. **Tipos de prerrequisito.** Clasificar cada relación como *requiere*, *recomienda* o *completa* es decisión propia salvo cuando la fuente lo
    dice (requisitos matemáticos de CS2023 = *completa*). Revísalos con tu experiencia.
16. **Recorridos simulados.** Comprueban la coherencia de las rutas con tres perfiles; no sustituyen a estudiantes reales. La lectura propia de
    las rutas encontró y corrigió tres problemas (fuentes irrelevantes por defecto, secciones descartadas, texto de procedencia incorrecto).
17. **Lecturas por capítulo.** Solo para libros con índice descargable (33 nodos). La correspondencia capítulo → nodo es decisión propia a
    partir de los títulos; no se han leído los capítulos.
18. **Áreas en esqueleto.** 12 áreas y la rama *Ciencias naturales y cognitivas* solo tienen correspondencias (arXiv verificado), preguntas
    propuestas y líneas de investigación.
19. **SWEBOK v4.0a.** Desde el 25-09-2025 hay una revisión menor; el índice del vault es el de la v4.0.

## Propuestas de mejora continua
1. **Prerrequisitos entre unidades** derivados de las relaciones "See also" de CS2023 y de los requisitos de MIT, ETH y OSSU, cada uno con su base.
2. **Rutas de aprendizaje** como secuencias recomendadas sobre el árbol (por ejemplo "sistemas desde el transistor" o "teoría para investigar"), con origen en currículos reales.
3. **Unidades de CE2016** cuando estén publicadas, en sustitución de las unidades propias de electrónica y embebidos.
4. **Lectura de fuentes abiertas** para enriquecer las fichas con secciones concretas por unidad, sin resumir el contenido por ti.
5. **Integración con Zotero** mediante `biblioteca/biblioteca.json` (CSL-JSON) y Better BibTeX.
6. **Calibración de la metodología** con tus propias evidencias de aprendizaje, por ejemplo midiendo si las comprobaciones sin ayuda mejoran con el tiempo.
7. **Revisión anual de la taxonomía** frente a nuevos marcos (CS2023+, SWEBOK v5) con el mismo método de convergencia.
7. **Desarrollar las áreas en esqueleto** con unidades de currículos verificados (por ejemplo, currículos de ingeniería eléctrica o de ciencia de
   datos) y rutas propias.
8. **Línea temporal histórica** como preguntas («¿qué problema motivó…?») enlazadas a los artículos fundacionales ya verificados.
9. **Incorporar la investigación de Claude Duet** cuando esté disponible, pasando cada fuente por `herramientas/biblioteca/verificar.py`.
