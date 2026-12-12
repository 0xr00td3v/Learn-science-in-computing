# Revisión legal de los contenidos reproducidos

Fecha: 2026-12-11. **No es asesoramiento jurídico.** Recoge lo que dice cada fuente sobre su reutilización, con la cita textual leída por la IA, y
qué implica para este repositorio. La decisión de publicar es del propietario del repositorio.

## Qué se reproduce y en qué condiciones

| Fuente | Qué hay en el vault | Condiciones (texto leído en la fuente) | Implicación |
|---|---|---|---|
| **CS2023** (ACM, IEEE-CS, AAAI) | 1.211 temas y 802 objetivos de aprendizaje literales en las notas de unidad; datos en `investigacion/datos/cs2023.json` | Informe HTML: «Copyright © 2024 by ACM, IEEE, AAAI ALL RIGHTS RESERVED. Copyright and Reprint Permissions: Permission is granted to use these curriculum guidelines for the development of educational materials and programs. Other use requires specific permission.» | El uso para desarrollar materiales educativos está permitido. Publicar el texto literal en un repositorio abierto es una redistribución que conviene consultar (permissions@acm.org, copyrights@ieee.org). El HTML completo está fuera de git. |
| **SWEBOK v4.0** (IEEE Computer Society) | Títulos de capítulos, secciones y subsecciones (índice) | Página de descarga: «The document you are about to download is protected by US and international copyright laws, and is made available to you exclusively for your own individual, non-commercial purposes.» La guía «will remain freely accessible in at least one format». | Uso personal permitido. **No publicar** sin permiso. Además, desde el 25-09-2025 existe la revisión **v4.0a**: el índice extraído es de la v4.0 (ver limitaciones). |
| **CE2016** (ACM/IEEE-CS) | Nombres de áreas y de 3 unidades | No se leyeron términos específicos | Tratar como CS2023 hasta verificar. |
| **OpenStax** (Rice University) | Títulos de capítulos y secciones de 12 libros como temas y lecturas | Archivo oficial del libro: «Creative Commons Attribution-NonCommercial-ShareAlike License» (CC BY-NC-SA 4.0) | Reutilización no comercial permitida **con atribución** y misma licencia para las obras derivadas. El vault atribuye en cada nota que usa sus títulos. Una publicación del vault que incluya esos títulos debería ser no comercial y compatible con CC BY-NC-SA. |
| **Think Python 3e** (Downey) | Títulos de capítulos | «Creative Commons Attribution-NonCommercial-ShareAlike 4.0» (pie de la edición en línea) | Igual que OpenStax. |
| **Pro Git** | Títulos de capítulos y secciones | «Creative Commons Attribution Non Commercial Share Alike 3.0» | Igual, versión 3.0. |
| **Algorithms (Erickson)** | Títulos de capítulos | «Creative Commons Attribution 4.0 International license» | Reutilización libre con atribución. |
| **OSTEP** | Títulos de capítulos y enlaces a los PDF del autor | «This book is and will always be free in PDF form»; sin licencia de redistribución declarada | Enlazar sí; no se ha copiado ningún PDF. Los títulos de capítulos son datos breves de un índice. |
| **Crafting Interpreters** | Títulos de capítulos | «© 2015 – 2020 Robert Nystrom»; lectura libre en línea | Enlazar sí; no redistribuir el texto. |
| **Missing Semester (MIT)** | Títulos de clases | Licencia no encontrada en el texto descargado | Pendiente de verificar antes de publicar. |
| **Resúmenes de artículos** (`investigacion/datos/resumenes/`) | Resúmenes completos descargados de OpenAlex o Crossref | Los resúmenes conservan los derechos de autor de los editores, aunque OpenAlex los distribuya | Uso de investigación personal. **No publicar** esos JSON sin revisar. |
| **Arquitectura, código, rutas, preguntas, metodología** | Todo lo demás | Obra propia del vault | Sin restricciones de terceros. |

## Riesgo principal antes de publicar
- **El historial de git ya contiene** el texto literal de CS2023 y SWEBOK, y los resúmenes. Borrarlos ahora no basta para publicar: haría
  falta reescribir el historial o publicar un repositorio nuevo con solo las partes propias. Ninguna de las dos cosas se ha hecho; requieren
  tu decisión expresa.
- Opción razonable si quieres publicar: un repositorio nuevo con el código (`herramientas/`, `sistema/motor/`), la arquitectura y las rutas, y
  un script que reconstruya localmente los datos curriculares desde las fuentes oficiales.

## Copias locales
No se ha descargado ninguna copia local de libros o artículos. Los libros CC BY y CC BY-NC-SA lo permitirían para uso personal; se ha
preferido enlazar a la versión oficial (siempre actualizada y sin peso en el repositorio). Si quieres copias, guárdalas fuera de git o en una
carpeta ignorada.

## Decisión del propietario (2026-12-12)
- **Camino elegido: B, sin quitar nada.** Computing Atlas se publica tal cual (incluidos CS2023, el índice de SWEBOK v4 y el resto), acogiéndose
  al permiso educativo de CS2023 y con atribución. El propietario decide no solicitar permiso expreso.
- **Licencias:** MIT para el código y CC BY-NC-SA 4.0 para el contenido propio (`LICENSE`, `LICENSE-CONTENT.txt`, `LICENSING.md`), con el
  material de terceros detallado en `THIRD-PARTY-NOTICES.md`, en `computing-atlas/`, `study-atlas/es` y `study-atlas/en`.
