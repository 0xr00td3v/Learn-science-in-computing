---
id: cs-dm-processing
tipo: unidad
titulo: Query Processing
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

# Query Processing

%% gen:inicio %%
> [!info] Card
> **Branch:** [[Computer science]] · **Area:** [[Data management]] · **Provenance:** `fuente`
> **Origin:** CS2023, area DM (Data Management), unit DM-Processing 'Query Processing'

## Learning objectives

*Verbatim from the source. They are goals, not answers: check them without help.*

1. Describe the purpose and organization of both B+ tree and hash index structures. ^o01
2. Compose an SQL command to create an index (any kind). ^o02
3. Specify the steps for the various query operator algorithms: external sorting, projection with duplicate elimination, sort-merge join, hash-join, block nested-loop join. ^o03
4. Derive the run-time (in I/O requests) for each of the above algorithms. ^o04
5. Transform a query in relational algebra to its equivalent appropriate for a left-deep, pipelined execution. ^o05
6. Compute selectivity estimates for a given selection and/or join operation. ^o06
7. Describe how to modify an index structure to facilitate an index-only operation for a given relation. ^o07
8. For a given scenario decide on which indices to support for the efficient execution of a set of queries. ^o08
9. Describe how DBMSs leverage parallelism to speed up query processing by dividing the work across multiple processors or nodes. ^o09

## Topics

- Page structures · *KA Core* ^t01
- Index structures · *KA Core* ^t02
- File structures · *KA Core* ^t03
- Algorithms for query operators · *KA Core* ^t04
- Query transformations · *KA Core* ^t05
- Query optimization · *KA Core* ^t06
- Parallel Query Processing (e.g., parallel scan, parallel join, parallel aggregation) · *KA Core* ^t07
- Database tuning/performance · *KA Core* ^t08

## Relations

See also (associative relation cited by CS2023; never a prerequisite):

- [[AL-Complexity - Complexity]]
- [[AL-Foundational - Foundational Data Structures and Algorithms]]
- [[OS-Files - File Systems API and Implementation]]
- [[PDC-Algorithms - Algorithms]]
- [[SEC-Foundations - Foundational Security]]
- [[SEP-Sustainability - Sustainability]]
- [[SF-Performance - System Performance]]

## Sources to investigate

- [[codd-1970|A relational model of data for large shared data banks]] · access: restringido
- [[ddia|Designing Data-Intensive Applications: The Big Ideas Behind Reliable, Scalable, and Maintainable Systems]] · access: restringido
- [[silberschatz-db7|Database System Concepts]] · access: restringido
%% gen:fin %%

## My questions

- 

## My work

*Link here your notes, diagrams, experiments and learning evidence (work folder).*

- 
