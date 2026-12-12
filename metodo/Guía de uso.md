---
id: guia-de-uso
tipo: metodo
titulo: Guía de uso
---

# Guía de uso

> [!important] Dónde escribir
> En el repositorio hay dos vaults. **`mi-master-roadmap/`** es el tuyo: ábrelo en Obsidian, escribe y estudia ahí.
> **`computing-atlas/es/`** es el resultado de las herramientas a partir de los datos de investigación: no se edita a mano. Cuando el
> sistema mejora, `python3 herramientas/sincronizar.py` (desde la raíz del repositorio) lleva los cambios a tu vault **sin tocar tu trabajo**:
> solo actualiza bloques generados, claves del sistema, código, fichas nuevas y documentos que no hayas editado (si editaste uno, te avisa y
> conserva tu versión). `trabajo/` nunca se toca.

## Qué hay en este vault
| Carpeta | Qué es | Quién lo escribe |
|---|---|---|
| `rutas/` | **Rutas de aprendizaje** recursivas: por dónde empezar, qué leer, cómo comprobar el dominio | El generador mantiene el bloque gris; tu `estado` y tu sección *Mi recorrido* son tuyos |
| `roadmap/` | La **base científica**: **ramas → áreas → unidades**, con los temas como hojas dentro de cada unidad | El generador crea las notas y mantiene el bloque gris (`%% gen %%`); **todo lo demás es tuyo** |
| `mapas/` | Mapa maestro (SVG en blanco y negro), versión con todos los temas, índice, prerrequisitos y mapa completo de rutas | Solo el motor |
| `biblioteca/` | Fuentes con metadatos verificados (Crossref, Open Library, arXiv o la propia web) y qué consultó la IA de cada una (`consulta_ia`) | Verificador + tus notas de lectura |
| `trabajo/` | Tus notas, diagramas, experimentos, proyectos, preguntas, errores, lecturas, diario y evidencias | Solo tú |
| `plantillas/` | 12 plantillas cortas (plugin *Templates*, `Ctrl/Cmd+P → Insert template`) | — |
| `metodo/` | Esta guía, la [[Metodología de aprendizaje con IA]], [[Prácticas de científicos e ingenieros]] y [[Actualidad]] | — |
| `actualidad/` | Fuentes OPML y bandejas de titulares | Script manual |
| `sistema/` | Motor, informes, trazabilidad, vistas Bases | — |

## Dos estructuras: rutas y base científica
- **Rutas (`rutas/`)**: estructura **pedagógica**. Responden a *por dónde empiezo, qué estudio primero, cuándo profundizo y cómo sé que lo domino*.
  Cada ruta tiene subrutas, que a su vez pueden tener otras, sin límite de profundidad. Cada nivel muestra solo sus pasos (como mucho 9) y un
  mapa de ese nivel y el siguiente. Arriba de cada ruta, **«Estás en»** indica tu posición; abajo, **«Después»** indica el siguiente paso.
- **Base científica (`roadmap/`)**: estructura de **consulta**. Organiza el conocimiento por disciplinas, sin orden pedagógico. Las rutas
  enlazan a ella; no copian nada. Si una unidad cambia, todas las rutas que la usan la ven cambiada.
- **Tipos de prerrequisito** (en las áreas y en las rutas): **requiere** = lo necesitas para empezar · **recomienda** = conviene antes de
  profundizar · **completa** = lo necesitas para completar el área entera, no para empezar. Las relaciones «ver también» nunca son
  prerrequisitos. Las capas de «Qué puedes empezar» solo usan *requiere*.
- **Cobertura**: `profunda` (temas u objetivos literales de una fuente), `basica` (unidades propias con fuentes) y `esqueleto` (pendiente
  de desarrollo: solo correspondencias, preguntas y líneas de investigación). Los mapas dibujan el esqueleto con borde discontinuo.

## Cómo recorrer una ruta
1. Lee **Para quién** y **Antes de empezar**. Si te falta algo marcado como *requiere*, ve primero a esa ruta.
2. Para cada paso: abre el enlace a la base, lee los **capítulos indicados** en la fuente original y comprueba **sin ayuda** los
   objetivos enlazados (plantilla *Evidencia de aprendizaje*).
3. Cuando superes el **criterio de dominio**, pon `estado: completada` en la ruta (estados: `sin-empezar` → `en-curso` → `completada`). Para seguir otro día, abre [[Rutas.base]].
4. ¿Quieres profundizar más de lo que ofrece una ruta? Crea una carpeta dentro de la suya con una nota que tenga `tipo: ruta`, un `id`
   único y una lista `pasos` con identificadores de la base. El motor la incorpora a los mapas como subruta.

## Cómo leer un nodo
- **Ficha:** de dónde viene (fuente literal, síntesis o decisión) y su procedencia.
- **Objetivos de comprensión:** literales de la fuente (CS2023 o CE2016). Son tu examen sin ayuda; no traen respuestas.
- **Temas:** hojas del árbol, en el idioma original, con su nivel (*CS Core*, *KA Core*, *Non-core*). Enlaza uno con `[[unidad#^t03]]`.
- **Relaciones / prerrequisitos:** con su base (`fuente`, `sintesis`, `decision`) y su justificación.
- **Preguntas para empezar:** propuestas por la IA, marcadas como tales. Bórralas o cámbialas.
- **Fuentes para investigar:** enlaces a la biblioteca, con su condición de acceso.
- **Mis preguntas / Mi trabajo:** tu espacio. El generador nunca lo toca.
- **`estado`** (propiedad): `sin-empezar` → `explorando` → `estudiando` → `consolidado`. Solo marca `consolidado` si superas los objetivos **sin ayuda**.

## Un día de trabajo
1. Abre una unidad, plantilla **Sesión de estudio**.
2. Sigue el ciclo de la [[Metodología de aprendizaje con IA]] (intentar → leer → explicar → dibujar → experimentar → contrastar → comprobar sin ayuda).
3. Un tema que merezca nota propia: plantilla **Concepto propio** en `trabajo/notas/`, enlazado a `[[unidad#^tNN]]`.

## Diagramas
- **Tus diagramas** van en `trabajo/diagramas/` (Canvas, Excalidraw o SVG). Son trabajo personal: **ningún script los toca**.
- **Los mapas del roadmap** son infraestructura generada. Para modificar uno, duplícalo en `trabajo/diagramas/`.

## Regenerar mapas y comprobar el vault
Desde la carpeta del vault (requiere Python 3.10+, sin dependencias):
```
python3 sistema/motor/roadmap.py            # regenera todo de forma determinista
python3 sistema/motor/roadmap.py --check    # ¿hay mapas desactualizados? (no escribe)
python3 sistema/motor/roadmap.py --prune    # elimina mapas de nodos que ya no existen
python3 "roadmap/03 Ciencias de la computación/_mapa.py"   # solo el submapa de esa rama (cada rama y área tiene el suyo)
python3 sistema/motor/validar.py            # validación completa del vault
```

## Ampliar el roadmap
- **Nueva unidad o área:** crea la carpeta o la nota con frontmatter (`id` único, `tipo`, `titulo`, `orden`) y vuelve a ejecutar el motor; aparece en los mapas.
  Puedes copiar una nota existente como plantilla.
- **Nueva fuente:** plantilla **Fuente rápida**; si merece entrar en la biblioteca, añádela a `investigacion/datos/candidatas.yaml` del repositorio, ejecuta `python3 herramientas/biblioteca/verificar.py` (actualiza el vault generado) y después `python3 herramientas/sincronizar.py`.
- **Mover o renombrar:** Obsidian actualiza los enlaces; el motor usa el `id`, que no cambia.

## Configuración de Obsidian (una vez)
El vault no trae configuración propia para no imponer ajustes. Activa en **Ajustes → Plugins principales**:
- **Plantillas** (*Templates*) y, en sus opciones, carpeta de plantillas = `plantillas`.
- **Bases** (Obsidian ≥ 1.9) para [[Progreso.base]], [[Rutas.base]] y [[Biblioteca.base]].
- **Canvas** para los mapas `.canvas`.
Recomendado en **Archivos y enlaces**: "Actualizar automáticamente los enlaces internos" activado, y como carpeta para notas nuevas `trabajo/notas`.

## Vistas
- [[Progreso.base]]: unidades por estado (requiere Obsidian ≥ 1.9 con el plugin *Bases* activado).
- [[Biblioteca.base]]: fuentes por tipo y lecturas pendientes de acceso abierto.
- La vista de grafo de Obsidian muestra las relaciones reales (enlaces del bloque generado y los tuyos).
