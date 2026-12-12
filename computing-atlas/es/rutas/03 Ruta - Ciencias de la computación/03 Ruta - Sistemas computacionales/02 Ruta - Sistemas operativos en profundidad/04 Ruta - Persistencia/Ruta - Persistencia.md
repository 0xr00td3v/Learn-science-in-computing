---
id: ruta-persistencia
tipo: ruta
titulo: Persistencia
orden: 4
procedencia: fuente
cobertura: profunda
pasos:
- cs-os-devices
- cs-os-files
- cs-os-faults
entrada_requiere: []
entrada_recomienda:
- ruta-procesos
estado: sin-empezar
---

# Persistencia

%% gen:inicio %%
> [!info] Ruta de aprendizaje
> **Estás en:** [[Rutas]] › [[Ruta - Ciencias de la computación]] › [[Ruta - Sistemas computacionales]] › [[Ruta - Sistemas operativos en profundidad]] › **Persistencia**
> **Procedencia del orden:** `fuente` — OSTEP caps. 36-45
> **Cobertura:** `profunda`

**Para quién:** Tercera pieza de OSTEP.

**Al terminar podrás:** Dispositivos, discos, sistemas de archivos y consistencia ante fallos.

## Antes de empezar

- **Conviene antes** (recomienda): [[Ruta - Procesos y planificación]]

## Pasos

*Sigue el orden; los pasos son enlaces a la base científica (no copias). Cada uno indica qué leer y cómo comprobar, sin ayuda, que lo dominas.*

1. **Estudia** [[OS-Devices - Gestión de dispositivos]] · `OS-Devices`
   - **Lee:** *Operating Systems: Three Easy Pieces*: cap. 36 [I/O Devices](https://pages.cs.wisc.edu/~remzi/OSTEP/file-devices.pdf), cap. 37 [Hard Disk Drives](https://pages.cs.wisc.edu/~remzi/OSTEP/file-disks.pdf), cap. 38 [Redundant Disk Arrays (RAID)](https://pages.cs.wisc.edu/~remzi/OSTEP/file-raid.pdf)
   - **Comprueba sin ayuda:** [[OS-Devices - Gestión de dispositivos#^o01|objetivo 1]] · [[OS-Devices - Gestión de dispositivos#^o02|objetivo 2]] · [[OS-Devices - Gestión de dispositivos#^o03|objetivo 3]] · [[OS-Devices - Gestión de dispositivos#^o04|objetivo 4]] · [[OS-Devices - Gestión de dispositivos#^o05|objetivo 5]] · [[OS-Devices - Gestión de dispositivos#^o06|objetivo 6]]
2. **Estudia** [[OS-Files - Sistemas de archivos]] · `OS-Files`
   - **Lee:** *Operating Systems: Three Easy Pieces*: cap. 39 [Files and Directories](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), cap. 40 [File System Implementation](https://pages.cs.wisc.edu/~remzi/OSTEP/file-implementation.pdf), cap. 41 [Fast File System (FFS)](https://pages.cs.wisc.edu/~remzi/OSTEP/file-ffs.pdf), cap. 42 [FSCK and Journaling](https://pages.cs.wisc.edu/~remzi/OSTEP/file-journaling.pdf), cap. 43 [Log-structured File System (LFS)](https://pages.cs.wisc.edu/~remzi/OSTEP/file-lfs.pdf), cap. 44 [Flash-based SSDs](https://pages.cs.wisc.edu/~remzi/OSTEP/file-ssd.pdf), cap. 45 [Data Integrity and Protection](https://pages.cs.wisc.edu/~remzi/OSTEP/file-integrity.pdf)
   - **Comprueba sin ayuda:** [[OS-Files - Sistemas de archivos#^o01|objetivo 1]] · [[OS-Files - Sistemas de archivos#^o02|objetivo 2]] · [[OS-Files - Sistemas de archivos#^o03|objetivo 3]]
3. **Estudia** [[OS-Faults - Tolerancia a fallos]] · `OS-Faults`
   - **Lee:** [[csapp3|Computer Systems: A Programmer's Perspective (3rd Edition)]] (acceso restringido) · [[ostep|Operating Systems: Three Easy Pieces]] (acceso abierto) · [[ritchie-thompson-1974|The UNIX time-sharing system]] (acceso restringido)
   - **Comprueba sin ayuda:** [[OS-Faults - Tolerancia a fallos#^o01|objetivo 1]] · [[OS-Faults - Tolerancia a fallos#^o02|objetivo 2]] · [[OS-Faults - Tolerancia a fallos#^o03|objetivo 3]] · [[OS-Faults - Tolerancia a fallos#^o04|objetivo 4]] · [[OS-Faults - Tolerancia a fallos#^o05|objetivo 5]]

## Cómo saber que dominas esta ruta

Explicas sin ayuda cómo un sistema de archivos con registro (journaling) se recupera tras un corte de luz.

## Mapa

![[mapa - ruta-persistencia.svg]]

Versión editable: [[mapa - ruta-persistencia.canvas]]

## Después

- **Vuelve a:** [[Ruta - Sistemas operativos en profundidad]]
%% gen:fin %%

## Mi recorrido

*Notas, dudas y evidencias de esta ruta.*

- 
