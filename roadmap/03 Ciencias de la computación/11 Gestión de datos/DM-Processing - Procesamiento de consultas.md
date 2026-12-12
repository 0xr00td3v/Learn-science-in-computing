---
id: cs-dm-processing
tipo: unidad
titulo: Procesamiento de consultas
orden: 6
procedencia: fuente
codigo: DM-Processing
correspondencias:
- CS2023 DM-Processing
relacionados:
- cs-al-complexity
- cs-al-foundational
- cs-os-files
- cs-pdc-algorithms
- cs-sec-foundations
- cs-sep-sustainability
- cs-sf-performance
estado: sin-empezar
titulo_original: Query Processing
---

# Procesamiento de consultas

%% gen:inicio %%
> [!info] Ficha
> **Rama:** [[Ciencias de la computación]] · **Área:** [[Gestión de datos]] · **Procedencia:** `fuente`
> **Origen:** CS2023, área DM (Data Management), unidad DM-Processing "Query Processing" · **Título original:** Query Processing

## Objetivos de comprensión

*Literales de la fuente (en inglés). Son metas, no respuestas: compruébalas sin ayuda.*

1. Describe the purpose and organization of both B+ tree and hash index structures. ^o01
2. Compose an SQL command to create an index (any kind). ^o02
3. Specify the steps for the various query operator algorithms: external sorting, projection with duplicate elimination, sort-merge join, hash-join, block nested-loop join. ^o03
4. Derive the run-time (in I/O requests) for each of the above algorithms. ^o04
5. Transform a query in relational algebra to its equivalent appropriate for a left-deep, pipelined execution. ^o05
6. Compute selectivity estimates for a given selection and/or join operation. ^o06
7. Describe how to modify an index structure to facilitate an index-only operation for a given relation. ^o07
8. For a given scenario decide on which indices to support for the efficient execution of a set of queries. ^o08
9. Describe how DBMSs leverage parallelism to speed up query processing by dividing the work across multiple processors or nodes. ^o09

## Temas

- Page structures · *KA Core* ^t01
- Index structures · *KA Core* ^t02
- File structures · *KA Core* ^t03
- Algorithms for query operators · *KA Core* ^t04
- Query transformations · *KA Core* ^t05
- Query optimization · *KA Core* ^t06
- Parallel Query Processing (e.g., parallel scan, parallel join, parallel aggregation) · *KA Core* ^t07
- Database tuning/performance · *KA Core* ^t08

## Relaciones

Ver también (relación citada por CS2023 en los temas de esta unidad):

- [[AL-Complexity - Complejidad]]
- [[AL-Foundational - Estructuras de datos y algoritmos fundamentales]]
- [[OS-Files - Sistemas de archivos]]
- [[PDC-Algorithms - Algoritmos paralelos y distribuidos]]
- [[SEC-Foundations - Seguridad fundamental]]
- [[SEP-Sustainability - Sostenibilidad]]
- [[SF-Performance - Rendimiento del sistema]]

## Fuentes para investigar

- [[codd-1970|A relational model of data for large shared data banks]] · acceso: restringido
- [[ddia|Designing Data-Intensive Applications: The Big Ideas Behind Reliable, Scalable, and Maintainable Systems]] · acceso: restringido
- [[silberschatz-db7|Database System Concepts]] · acceso: restringido
%% gen:fin %%

## Mis preguntas

- 

## Mi trabajo

*Enlaza aquí tus notas, diagramas, experimentos y evidencias de aprendizaje (carpeta `trabajo/`).*

- 
