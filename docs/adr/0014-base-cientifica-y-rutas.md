# ADR 0014: Base científica y rutas de aprendizaje como estructuras independientes
Estado: aceptado (2026-12-11). Evidencia: `investigacion/auditoria-v1.md`, `investigacion/registro-investigacion.md` (ronda 3).

## Problema
Usando la v1, el usuario detectó que una **taxonomía no es una ruta de aprendizaje**. La auditoría lo confirmó: las «capas» derivadas de los
prerrequisitos ponían programación detrás de matemáticas discretas (por un requisito de CS2023 para el área completa), el árbol empezaba en
cálculo universitario sin base escolar y no había forma de saber qué estudiar primero, qué leer ni cómo comprobar el dominio.

## Decisiones

| # | Decisión | Fundamento | Tipo |
|---|---|---|---|
| 1 | **Dos estructuras.** La *base científica* (`roadmap/`) clasifica el conocimiento sin orden pedagógico; las *rutas* (`rutas/`) ordenan el aprendizaje. Las rutas solo contienen **referencias por identificador** a la base (`id` o `id#^tNN`), nunca copias | SKOS separa la jerarquía conceptual de otras relaciones; un concepto con un único lugar canónico evita duplicados (ADR 0012). Las dos estructuras pueden cambiar por separado | síntesis + decisión |
| 2 | **Rutas recursivas sin profundidad máxima.** Una ruta es una carpeta con una nota `tipo: ruta`; sus subrutas son subcarpetas. El motor deduce la jerarquía de las **carpetas** del vault y el orden de la lista `pasos`, así que una subruta creada a mano aparece en los mapas | Requisito del usuario; mapas que reflejan la estructura real (directiva §9) | decisión |
| 3 | **Divulgación progresiva.** Cada nivel muestra solo sus pasos (máximo 9, comprobado por el validador) y su mapa enseña ese nivel y el siguiente. El mapa completo (`mapas/Rutas.svg`) existe, pero la navegación diaria usa mapas parciales | Límites de la memoria de trabajo y carga cognitiva (Sweller 1988; Kalyuga et al. 2003); el número 9 es una decisión de diseño, no un resultado experimental | síntesis + decisión |
| 4 | **Cuatro tipos de relación entre áreas.** `requiere` (necesaria para empezar), `recomienda` (antes de profundizar), `completa_con` (para completar el área, como los requisitos matemáticos de CS2023) y «ver también» (asociativa, nunca prerrequisito). `prerrequisitos` mantiene su significado de la v1: la unión de los tres primeros. Las capas de «Qué puedes empezar» y la detección de ciclos obligatorios usan solo `requiere` | La auditoría mostró que tratar un requisito del área completa como bloqueo de inicio contradice OSSU, TYCS, MIT y ETH | decisión (el tipo de cada arista es decisión propia salvo cita) |
| 5 | **Claves de frontmatter del sistema y del usuario.** Del sistema (se reescriben desde los datos): `id, tipo, orden, procedencia, codigo, correspondencias, relacionados, prerrequisitos, requiere, recomienda, completa_con, cobertura, titulo_original, pasos, entrada_requiere, entrada_recomienda`. Todo lo demás (`estado`, `titulo`, cualquier clave nueva) es del usuario | La v1 congelaba el frontmatter tras crearlo: los cambios de prerrequisitos no llegaban a los mapas | decisión |
| 6 | **Cobertura declarada** en cada área y ruta: `profunda`, `basica`, `esqueleto`. Las áreas en esqueleto se admiten sin unidades y se dibujan con borde discontinuo | No declarar una cobertura que no existe (directiva §5) | decisión |
| 7 | **Base elemental desde índices abiertos.** El área *Matemáticas elementales* se construye con títulos literales de secciones de OpenStax (CC BY-NC-SA 4.0), descargados del archivo oficial. Las lecturas por capítulo (`capitulos.yaml`) apuntan a capítulos concretos de índices descargados (OpenStax, OSTEP, Think Python, Erickson, Crafting Interpreters, Pro Git, Missing Semester) | Acceso legal verificado; capítulos concretos en lugar de libros enteros | fuente (índices) + decisión (correspondencia capítulo → nodo) |
| 8 | **Recorridos simulados** con perfiles explícitos (`cero`, `programa-sin-matematicas`, `base-universitaria`) y condiciones de fallo concretas, ejecutados por el validador | Validar la experiencia, no solo contar archivos (directiva §13) | decisión |
| 9 | **Anclas posicionales protegidas.** Los enlaces a temas (`#^tNN`) llevan el texto del tema como alias; el validador avisa si el tema cambia de texto | Una reextracción cambia el orden de los temas sin avisar | decisión |
| 10 | **Nivel de consulta de la IA** en cada ficha de la biblioteca (`consulta_ia`: `completo`, `indice`, `resumen`, `metadatos`), separado de `lectura` (que solo cambia el usuario) | Directiva §7: distinguir texto completo, resumen, solo metadatos | requisito |
| 11 | **Las notas de ruta se llaman «Ruta - …»** | Los enlaces se resuelven por nombre de archivo; «Sistemas operativos» ya es un área | decisión |

## Correspondencia entre niveles de evidencia
Las correspondencias de las áreas conservan los niveles de la v1. Equivalencia con las categorías de la directiva: **P** = texto completo o
índice completo extraído de la fuente primaria; **S** = conocida solo por fuentes secundarias; **F** = metadatos verificados (incluida la
existencia de una categoría de arXiv); **?** = pendiente. En la biblioteca rige `consulta_ia`. Síntesis, decisiones e hipótesis se marcan con
`procedencia` en nodos, rutas y aristas.

## Alternativas descartadas
- **Rutas como copia del árbol** (una nota por concepto dentro de cada ruta): duplicaría conceptos y rompería la referencia canónica.
- **Grafo de prerrequisitos entre unidades generado desde «See also»**: «See also» es asociativa; convertirla en dependencia obligatoria
  sería falso (directiva §6).
- **Renombrar `roadmap/` a `conocimiento/`**: más claro, pero obliga a migrar el vault personal, los identificadores existentes y el estado de
  sincronización. Las dos entradas se separan en `Inicio.md`.
- **Plugins de Obsidian (Dataview, Excalidraw) para rutas o progreso**: dependencia innecesaria; Bases es nativo desde la versión 1.9.

## Consecuencias
- Una ruta nueva o una subruta manual se añade sin tocar la base, y la base puede reorganizarse sin romper rutas mientras conserve los `id`.
- Las rutas en esqueleto (especializaciones) declaran su estado y su criterio de dominio pendiente.
- `herramientas/sincronizar.py` lleva rutas y cambios de claves del sistema al vault personal sin tocar `estado` ni el texto propio (con prueba).
