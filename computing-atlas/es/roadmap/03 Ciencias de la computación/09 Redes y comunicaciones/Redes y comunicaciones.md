---
id: redes-y-comunicaciones
tipo: area
titulo: Redes y comunicaciones
orden: 9
procedencia: sintesis
prerrequisitos:
- sistemas-operativos
- probabilidad-y-estadistica
- matematicas-discretas
- algebra-lineal
correspondencias:
- CS2023 NC
- CE2016 CE-NWK
- SWEBOK 16.7
- CCS2012 Networks
- TYCS networking
- CSEC2017 Connection Security
estado: sin-empezar
requiere: []
recomienda:
- sistemas-operativos
completa_con:
- algebra-lineal
- matematicas-discretas
- probabilidad-y-estadistica
cobertura: profunda
---

# Redes y comunicaciones

%% gen:inicio %%
> [!info] Ficha
> **Rama:** [[Ciencias de la computación]] · **Procedencia:** `sintesis` · **Cobertura:** `profunda` — unidades con temas u objetivos literales de una fuente

## Correspondencias

*Nivel de lectura: **P** fuente primaria leída · **S** solo resúmenes que la citan · **F** estudio con metadatos verificados · **?** pendiente. El número de correspondencias no mide la calidad del área.*

| Marco | Elemento | Nivel |
|---|---|---|
| CS2023 | NC | P |
| CE2016 | CE-NWK | P |
| SWEBOK | 16.7 | P |
| CCS2012 | Networks | S |
| TYCS | networking | S |
| CSEC2017 | Connection Security | S |

## Prerrequisitos

*Tipo: **requiere** = necesaria para empezar · **recomienda** = conviene antes de profundizar · **completa** = necesaria para completar el área, no para empezar. Base = de dónde sale la relación; el tipo es una decisión propia salvo cuando la fuente lo dice. Las relaciones «ver también» nunca son prerrequisitos.*

| Área previa | Tipo | Base | Justificación |
|---|---|---|---|
| [[Sistemas operativos]] | recomienda | `sintesis` | TYCS ordena SO antes que redes; sockets y pilas residen en el kernel |
| [[Probabilidad y estadística]] | completa | `fuente` | CS2023 NC, Mathematics Requirements |
| [[Matemáticas discretas]] | completa | `fuente` | CS2023 NC, Mathematics Requirements: MSF-Discrete (requerido para el área completa) |
| [[Álgebra lineal]] | completa | `fuente` | CS2023 NC, Mathematics Requirements: MSF-Linear (requerido para el área completa) |

## Desbloquea

Áreas que tienen esta como prerrequisito:

- [[Computación paralela y distribuida]]
- [[Seguridad]]
- [[Plataformas especializadas]]

## Unidades

- [[NC-Fundamentals - Fundamentos de redes]] · `NC-Fundamentals`
- [[NC-Applications - Aplicaciones en red]] · `NC-Applications`
- [[NC-Reliability - Soporte de fiabilidad]] · `NC-Reliability`
- [[NC-Routing - Encaminamiento y reenvío]] · `NC-Routing`
- [[NC-SingleHop - Comunicación de un salto]] · `NC-SingleHop`
- [[NC-Security - Seguridad de redes]] · `NC-Security`
- [[NC-Mobility - Movilidad]] · `NC-Mobility`
- [[NC-Emerging - Temas emergentes en redes]] · `NC-Emerging`

## Preguntas para empezar a investigar

*Propuesta de la IA (procedencia `decision`): descártalas o reescríbelas. No tienen respuesta aquí a propósito.*

- ¿Cómo llega un paquete al otro lado del mundo sin que nadie conozca el camino completo?
- ¿Qué garantías da TCP y qué paga por ellas?
- ¿Por qué la red es el lugar donde más se notan los fallos parciales?

## Fuentes para investigar

- [[cerf-kahn-1974|A Protocol for Packet Network Intercommunication]] · acceso: restringido
- [[kurose-ross8|Computer Networking (RENTAL EDITION)]] · acceso: restringido
- [[peterson-davie|Computer Networks: A Systems Approach (6th Edition) - Computer Networks: A Systems Approach Version 6.2-dev documentation]] · acceso: abierto
- [[rfc8446|Internet Engineering Task Force (IETF) E. Rescorla Request for Comments: 8446 Mozilla Obsoletes: 5077 , 5246 , 6961 Augu]] · acceso: abierto
- [[rfc9000|RFC 9000: QUIC: A UDP-Based Multiplexed and Secure Transport]] · acceso: abierto
- [[rfc9293|RFC 9293: Transmission Control Protocol (TCP)]] · acceso: abierto
- [[saltzer-1984|End-to-end arguments in system design]] · acceso: restringido

## Investigación actual

*Dónde se publican hoy avances de esta área (preprints sin revisión por pares; categorías de arXiv elegidas por diseño). Usa la plantilla **Noticia o avance** para lo que leas.*

- [arXiv cs.NI — recientes](https://arxiv.org/list/cs.NI/recent)

## Mapa

![[mapa - redes-y-comunicaciones.svg]]

Versión editable en Canvas: [[mapa - redes-y-comunicaciones.canvas]]
%% gen:fin %%

## Mi recorrido por esta área

- 
