# ADR 0015: Plantilla estructural del sistema, independiente de la disciplina y bilingüe
Estado: aceptado (2026-12-12).

## Problema
El usuario quiere aplicar el mismo método a otras ciencias e ingenierías. El código del Master Roadmap de computación está acoplado a su
dominio (cargadores de CS2023/SWEBOK/CE2016, requisitos MSF, categorías de arXiv en el código, perfiles de estudiante con ids de computación,
textos en español dentro de generadores y analizadores).

## Decisiones
1. **Carpeta autocontenida `plantilla-sistema/`**, ejecutable desde cualquier ubicación, sin contenido de terceros salvo el índice de OpenStax
   University Physics Vol. 1 (CC BY-NC-SA 4.0, atribuido) para el ejemplo. Sin datos de computación, resúmenes ni fichas.
2. **Un solo código que produce instancias en español o inglés.** Generadores y analizadores comparten una tabla de textos
   (`sistema/motor/textos.json`); los analizadores buscan los encabezados traducidos, así que el inglés no rompe el análisis.
3. **Claves y valores canónicos de frontmatter iguales en ambos idiomas** (glosario en la guía en inglés), para que motor, vistas Bases y
   sincronización no se bifurquen. Nombres de carpetas y documentos configurables (`proyecto.json`, `--carpeta`).
4. **Lo específico del dominio pasa a datos:** marcos curriculares como `marcos/<CLAVE>.json` (formato común), niveles de lectura en
   `taxonomia.yaml → marcos`, líneas de investigación por área (`lineas`), perfiles de estudiante en `rutas.yaml → perfiles`, libros abiertos
   en `indices.yaml` (OpenStax por uuid o página HTML con patrón).
5. **`crear.py`** crea una instancia (con un ejemplo mínimo de física o vacía), la construye, la valida y crea el vault personal. Cada
   instancia lleva sus pruebas; la plantilla tiene las suyas (`pruebas/`), que crean instancias es, en, vacía y con carpetas renombradas.
6. **No se refactoriza el sistema vivo.** La plantilla es una copia generalizada; las dos pueden divergir. Migrar el Master Roadmap a la
   plantilla requeriría convertir CS2023/SWEBOK/CE2016 al formato común de marcos, mover MSF y arXiv a datos, y renombrar `roadmap/` a la
   carpeta base configurada con una migración del vault personal.

## Consecuencia observada
Al generalizar se encontró un fallo también presente en el sistema vivo: títulos de páginas web con `|` rompían el alias de 142 enlaces en
Obsidian sin que el validador lo detectara. Se corrigió en ambos (alias saneados y validación de alias).

## Actualización (2026-12-12): nombres y separación por idioma
- La plantilla se llama **Study Atlas** (`study-atlas/`) y el roadmap de computación **Computing Atlas** (`computing-atlas/`, repositorio de
  destino `Learn-science-in-computing`).
- Por decisión del usuario, cada uno tiene una carpeta por idioma (`es/`, `en/`) que se publicará como una rama por idioma. Study Atlas
  pasa de un código bilingüe a dos copias monolingües (cada `crear.py` solo trae su idioma): las mejoras deben aplicarse en las dos.
- `computing-atlas/es` es el vault generado actual (antes `master-roadmap-generado/`); `computing-atlas/en` está pendiente de generar.
- **Computing Atlas en inglés (2026-12-12):** `computing-atlas/en` se genera con `herramientas/en/construir_en.py` a partir de los mismos datos
  (`taxonomia.yaml`, `rutas.yaml`, marcos extraídos, índices) más una capa de traducción por id (`investigacion/datos/en.yaml`); falla si falta
  una traducción. Las unidades de marcos usan su título original en inglés. Usa el motor bilingüe de Study Atlas; el vault español conserva
  su motor y no cambia (comprobado con `--check`). Las fichas inglesas se generan desde los metadatos ya verificados, sin nueva consulta por red.

