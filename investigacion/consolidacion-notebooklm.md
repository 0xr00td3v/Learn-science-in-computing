# Consolidación crítica de las investigaciones (2026-12-11)

Documentos analizados (íntegros, copiados a `fuentes/`, FUENTE-001 a FUENTE-004, estado `consultada`): `v1-notebook-guia`, `v2-notebook-guia`, `vfinal-notebook-guia` y el Informe bibliográfico CS2023. Son **evidencia inicial para decisiones de diseño**, no fuentes citables de contenido técnico. Cada corrección de aquí abajo lleva su estado: **verificado** (con fuente consultada), **por verificar** (sospecha razonable, no confirmada) o **decisión** (criterio de diseño).

## 1. Qué aportó cada versión
| Versión | Aportó | Se perdió o se degradó después |
|---|---|---|
| v1 | Ciclo de 8 etapas (lectura, comprensión socrática, escritura atómica, experimentación, **falla dirigida**, perfilado, corrección, repetición espaciada); registro de errores con causa raíz; niveles de competencia; tutor socrático; consolidación periódica contra saturación de contexto; plugins mínimos | Casi todo desaparece en la versión final |
| v2 | Rigor de fuentes (FACT, MMAT, STORM), labs CLI concretos (caché con `perf`, redes con `tc`), 3 proyectos integradores, plantillas de nota, criterios de aceptación ejecutables (cero enlaces rotos, YAML válido, código completo) | Los marcos FACT/MMAT/STORM se aplicaban a todo; benchmarks de IA se usaban para evaluar personas |
| vfinal | Autocrítica correcta (concentración en 4 ejes, retórica "top 0.2 %", benchmarks de IA mal usados, burocracia de metadatos); 16 áreas; catálogo de diagramas mínimos; tipologías CON/EXM/LAB/EXE; mapa de vacíos de fuentes | Perdió: repetición espaciada, registro de errores, falla dirigida, niveles de competencia, proyectos integradores, labs de rendimiento, evaluación; **cero matemáticas** salvo discretas |
| Informe | Inventario granular de ~95 conceptos con fuentes primarias; correspondencia con CS2023; contrato de ingesta con regla "no declarar completa una disciplina sin cobertura de sus conceptos" | Ver contradicciones |

## 2. Contradicciones entre documentos
1. **Numeración y lista de las 16 disciplinas distintas** entre vfinal (D1 Computación Teórica ... D16 Metodología de investigación) y el Informe (D1 Matemáticas Discretas ... D16 Embebidos). El Informe elimina "Metodología de la investigación" y fusiona Computación Gráfica con HCI y Sistemas Distribuidos con Ingeniería de Datos. *Decisión:* el inventario propio (`config/inventario.yaml`) es la autoridad; ninguna numeración externa se hereda.
2. **Estado de las fuentes:** vfinal declara 9 de 16 disciplinas con "vacío de investigación explícito"; el Informe declara 14 de 16 "Completo" con 100 % de cobertura teórica. Ambas no pueden ser ciertas.
3. **Estructura de carpetas:** v1 (PARA+Zettelkasten, 8 carpetas), v2 (6 áreas), vfinal (16 áreas numeradas). *Decisión:* ver ADR 0009.
4. **Metadatos YAML:** tres esquemas incompatibles (v1, v2, vfinal e Informe). *Decisión:* contrato v2 propio y mínimo (ADR 0009).

## 3. Afirmaciones sospechosas
| Afirmación | Dónde | Estado |
|---|---|---|
| "CS2023 define 17 áreas" | Informe | **Verificado**: 17 áreas (csed.acm.org/knowledge-areas) |
| Los códigos IAS, IS, GV/GIT, PBD, DS/MATH de la tabla "CS2023" | Informe | **Verificado como incorrecto en parte**: CS2023 usa AI, AL, AR, DM, FPL, GIT, HCI, MSF, NC, OS, PDC, SEC, SEP, SF y SE (SDF y SPD **por verificar**); IAS, IS y PBD son nombres de CS2013. El Informe mezcla ambos y omite **MSF (fundamentos matemáticos y estadísticos)** y **AI** como área propia |
| "Grado de cobertura 100 %, 95 %, 90 %" y cobertura práctica por disciplina | Informe | **Sin metodología**: ningún criterio de cálculo. Se descarta; la cobertura se mide por conceptos con nota aprobada |
| Cifras de BrowseComp: 1.266 preguntas, GPT-4o 0,6 %, con navegación 1,9 %, Deep Research ~51 % | v2 | **Verificado en lo esencial** (arXiv 2504.12516). El 51,5 % viene de un resumen de terceros: contrastar con el paper |
| "Humanos 29,2 %" | v2 | **Por verificar** (no localizado) |
| "Error de calibración 69 % → 82 % → 91 %" | v2 | 69 % para GPT-4o aparece en el paper; los otros dos: **por verificar** |
| "WebResearcher 51,7 %" y "FACT 96 %/92 % de precisión" | v1, v2 | **Por verificar**; hasta entonces no se citan |
| "DDIA 2.ª ed. 2026", "White 2nd Ed (2023)", "Stallings 4th Ed", "Jin (Web APIs)" | Informe | **Por verificar** (edición y fecha); quedan como referencia `recomendada` |
| "Ilusión de competencia y degradación del pensamiento crítico por delegar en IA" | v1 | **Por verificar**; plausible pero sin cita concreta |
| Pregunta socrática de v2: "¿la consistencia eventual satisface la linealizabilidad que exige Raft?" | v2 | **Error conceptual**: Raft implementa un log replicado con consistencia fuerte; la eventual y la linealizabilidad son propiedades distintas. No reutilizar |
| Asignar herramientas de calidad de estudios (MMAT 2018) a notas de CS | v1, v2 | **Decisión** (ya corregida en vfinal): MMAT solo para literatura empírica |
| Evaluar al estudiante con BrowseComp / "Humanity's Last Exam" | v1, v2 | **Decisión** (ya corregida en vfinal): son benchmarks de modelos, no de personas |
| "Top 0,2 %" / "top 1 %" | v1, v2, vfinal | **Eliminado**: retórica sin sustento (los validadores la rechazan) |
| Plugins como núcleo (Dataview, Templater, Spaced Repetition, Git) | v1 | **Decisión**: la wiki funciona sin plugins; Dataview es opcional y solo para vistas, nunca para datos esenciales |

## 4. Aportaciones recuperadas de versiones anteriores
- Ciclo **lectura → comprensión → escritura → experimentación → fallo → depuración → corrección → consolidación** (v1), integrado en rutas y laboratorios (ADR 0011).
- **Falla dirigida** y **registro de errores** con causa raíz mecánica (v1).
- **Niveles de competencia** comprobables (v1) como rúbrica de evaluación propia, no benchmarks de IA.
- **Proyectos integradores** construidos desde fundamentos (v2): simulador de caché, shell, servidor HTTP, motor de almacenamiento, intérprete.
- **Labs concretos** con medición real (v2): localidad de caché, pérdida de paquetes.
- **Criterios de aceptación ejecutables** de v2: cero enlaces rotos, YAML válido, código completo y ejecutable. Ya son validadores deterministas.
- **Separación asistencia/razonamiento** (v1, v2): ejercicios sin solución visible; la IA construye el entorno, no sustituye al estudiante.
- **Consolidación periódica del contexto** (IterResearch, v1): cada agente recibe un paquete mínimo y trabaja en sesión nueva.

## 5. Vacíos curriculares detectados
Ninguna versión cubre: **álgebra lineal, cálculo, probabilidad y estadística, métodos numéricos** (CS2023 MSF), **pensamiento computacional y resolución de problemas**, **concurrencia y HPC** como área, **virtualización y contenedores a bajo nivel**, **cloud**, **ingeniería de requisitos, depuración, rendimiento**, **ética y profesión (SEP)** como contenido, **computación científica**, **LLMs/transformers/MLOps/evaluación de IA** con profundidad, **seguridad ofensiva autorizada e ingeniería inversa**, y **robótica/IoT**. El inventario propio los incorpora (`config/inventario.yaml`).

## 6. Vacíos de investigación abiertos (generan tareas)
1. Informe oficial CS2023: lista exacta de áreas y unidades (leer `csed.acm.org`), para el mapeo definitivo.
2. Evidencia sobre cada técnica de aprendizaje (condiciones de eficacia y límites): Dunlosky et al. 2013, Roediger y Karpicke, Sweller (carga cognitiva), Kapur (fracaso productivo), Bjork (dificultades deseables).
3. Edición y año de cada libro recomendado (ver `config/referencias.yaml`).
4. Frecuencia de repetición espaciada para código frente a hechos (v1 lo reconoce como sin evidencia).
5. Actualidad 2026 de cada área (estándares, RFC nuevos, versiones).

## 7. Reglas que se derivan
1. Un libro o paper no leído es `recomendada`, nunca `verificada`; no se cita para respaldar afirmaciones.
2. Una afirmación técnica de una nota solo puede citar fuentes `verificadas` (extracto literal comprobado contra la página por el orquestador).
3. Ningún porcentaje de cobertura sin método: la cobertura es `conceptos con nota aprobada / conceptos del inventario`.
4. La numeración de disciplinas y el contrato de metadatos son propios y están en ADR.
