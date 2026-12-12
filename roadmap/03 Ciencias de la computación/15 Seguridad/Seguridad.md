---
id: seguridad
tipo: area
titulo: Seguridad
orden: 15
procedencia: sintesis
prerrequisitos:
- sistemas-operativos
- redes-y-comunicaciones
- matematicas-discretas
- probabilidad-y-estadistica
correspondencias:
- CS2023 SEC
- CSEC2017 (8 áreas)
- SWEBOK 13
- CE2016 CE-SEC
- CCS2012 Security and privacy
estado: sin-empezar
requiere: []
recomienda:
- redes-y-comunicaciones
- sistemas-operativos
completa_con:
- matematicas-discretas
- probabilidad-y-estadistica
cobertura: profunda
---

# Seguridad

%% gen:inicio %%
> [!info] Ficha
> **Rama:** [[Ciencias de la computación]] · **Procedencia:** `sintesis` · **Cobertura:** `profunda` — unidades con temas u objetivos literales de una fuente

## Correspondencias

*Nivel de lectura: **P** fuente primaria leída · **S** solo resúmenes que la citan · **F** estudio con metadatos verificados · **?** pendiente. El número de correspondencias no mide la calidad del área.*

| Marco | Elemento | Nivel |
|---|---|---|
| CS2023 | SEC | P |
| CSEC2017 | (8 áreas) | S |
| SWEBOK | 13 | P |
| CE2016 | CE-SEC | P |
| CCS2012 | Security and privacy | S |

## Prerrequisitos

*Tipo: **requiere** = necesaria para empezar · **recomienda** = conviene antes de profundizar · **completa** = necesaria para completar el área, no para empezar. Base = de dónde sale la relación; el tipo es una decisión propia salvo cuando la fuente lo dice. Las relaciones «ver también» nunca son prerrequisitos.*

| Área previa | Tipo | Base | Justificación |
|---|---|---|---|
| [[Sistemas operativos]] | recomienda | `sintesis` | aislamiento y control de acceso |
| [[Redes y comunicaciones]] | recomienda | `sintesis` | seguridad de conexiones (CSEC2017) |
| [[Matemáticas discretas]] | completa | `fuente` | CS2023 SEC, Mathematics Requirements (criptografía) |
| [[Probabilidad y estadística]] | completa | `fuente` | CS2023 SEC, Mathematics Requirements: MSF-Probability (requerido para el área completa) |

## Desbloquea

Áreas que tienen esta como prerrequisito:

- [[Seguridad del software]]

## Unidades

- [[SEC-Foundations - Seguridad fundamental]] · `SEC-Foundations`
- [[SEC-Coding - Programación segura]] · `SEC-Coding`
- [[SEC-Crypto - Criptografía]] · `SEC-Crypto`
- [[SEC-Engineering - Análisis, diseño e ingeniería de seguridad]] · `SEC-Engineering`
- [[SEC-Forensics - Informática forense]] · `SEC-Forensics`
- [[SEC-Governance - Gobernanza de la seguridad]] · `SEC-Governance`
- [[SEC-SEP - Sociedad, ética y profesión en seguridad]] · `SEC-SEP`

## Preguntas para empezar a investigar

*Propuesta de la IA (procedencia `decision`): descártalas o reescríbelas. No tienen respuesta aquí a propósito.*

- ¿Contra quién se protege un sistema y qué puede hacer ese adversario?
- ¿Por qué la criptografía correcta falla tan a menudo en la práctica?
- ¿Cómo se investiga un incidente sin destruir la evidencia?

## Fuentes para investigar

- [[anderson-se3|Security Engineering - A Guide to Building Dependable Distributed Systems]] · acceso: abierto
- [[boneh-shoup|A Graduate Course in Applied Cryptography]] · acceso: abierto
- [[csec2017|Cybersecurity Curricula 2017: Curriculum Guidelines for Post-Secondary Degree Programs in Cybersecurity]] · acceso: abierto
- [[diffie-hellman-1976|New directions in cryptography]] · acceso: restringido
- [[fips203|Module-lattice-based key-encapsulation mechanism standard]] · acceso: abierto
- [[rfc8446|Internet Engineering Task Force (IETF) E. Rescorla Request for Comments: 8446 Mozilla Obsoletes: 5077 , 5246 , 6961 Augu]] · acceso: abierto
- [[sp800-207|Zero Trust Architecture]] · acceso: abierto
- [[thompson-1984|Reflections on trusting trust]] · acceso: restringido

## Investigación actual

*Dónde se publican hoy avances de esta área (preprints sin revisión por pares; categorías de arXiv elegidas por diseño). Usa la plantilla **Noticia o avance** para lo que leas.*

- [arXiv cs.CR — recientes](https://arxiv.org/list/cs.CR/recent)

## Mapa

![[mapa - seguridad.svg]]

Versión editable en Canvas: [[mapa - seguridad.canvas]]
%% gen:fin %%

## Mi recorrido por esta área

- 
