# ADR 0013: Plantilla base y vault personal; raíz ordenada
Estado: aceptado (2026-12-11)

**Contexto.** La raíz del repositorio estaba dominada por el orquestador de agentes anterior, y el vault mezclaba la estructura generada
con el espacio donde el usuario va a escribir y estudiar.

**Decisión.**
1. Dos vaults: `plantilla-master-roadmap/` (base generada; se regenera con `herramientas/` y no se edita a mano) y `mi-master-roadmap/`
   (el vault del usuario). `herramientas/sincronizar.py` crea el personal y le lleva las mejoras de la plantilla según quién es dueño de cada
   archivo: código del sistema se reemplaza; nodos y fichas solo cambian en el bloque generado (frontmatter, nombre y secciones del usuario ganan);
   documentos solo se actualizan si el usuario no los editó (si los editó, aviso y se conserva su versión); `trabajo/` nunca se toca.
2. Raíz: `mi-master-roadmap/`, `plantilla-master-roadmap/`, `herramientas/`, `investigacion/`, `docs/`, `tests/`, `legado/` y `hooks/`.
3. Todo el sistema anterior (orquestador, estado, worktrees, ADR 0001-0010, pruebas, SPEC) se mueve intacto a `legado/` con `git mv`
   (historial conservado; worktrees movidos con `git worktree move`). Sigue detenido y deshabilitado.
4. Las herramientas nuevas no dependen del legado (`herramientas/lib/webcheck.py` es una copia independiente).
5. `hooks/` se queda en la raíz porque `.claude/settings.json` lo ejecuta en cada herramienta: moverlo sin cambiar la configuración y
   reiniciar Claude Code bloquearía todas las herramientas.
6. `node_modules` del validador de Mermaid se retira del seguimiento de git (sigue en el historial anterior; reescribir el historial requeriría
   autorización expresa).

**Consecuencias.** El flujo es: mejorar la plantilla con `herramientas/` → `python3 herramientas/sincronizar.py`. Las unidades systemd del
legado se actualizaron en `legado/deploy/`, pero las copias instaladas (deshabilitadas) en `~/.config/systemd/user/` siguen con la ruta antigua.

**Actualización (2026-12-12):** `plantilla-master-roadmap/` se renombró a `master-roadmap-generado/`, porque no es una plantilla que se rellene sino el
resultado que generan las herramientas a partir de los datos. La opción `--plantilla` de `sincronizar.py` pasa a `--generado` (la antigua se admite).
