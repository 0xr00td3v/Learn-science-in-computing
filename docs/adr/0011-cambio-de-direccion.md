# ADR 0011: Cambio de dirección — de producir contenido a construir una infraestructura para aprender
Estado: aceptado (2026-12-11). Sustituye el objetivo de los ADR 0009 (wiki generada) y de la Fase 8 de SPEC.

**Contexto.** El usuario redefine la misión (Master Roadmap, 2026-12-11): no quiere una enciclopedia generada por IA, sino un sistema
que le permita descubrir, organizar, recorrer, investigar, comprender, cuestionar y aplicar el conocimiento humano existente. La IA ayuda
a encontrar fuentes, formular preguntas y contrastar, pero no escribe sus notas, diagramas ni soluciones.

**Decisión.**
1. Se detiene la producción masiva: `vault-conductor.service` y `vault-resume.timer` parados y **deshabilitados** (no arrancan al
   reiniciar) y `state/STOP` presente. Las unidades siguen instaladas en `~/.config/systemd/user/` por si se reutilizan; reactivar
   requiere `systemctl --user enable --now ...` explícito.
2. Se preserva todo: orquestador, pruebas, inventario, consolidación, fuentes verificadas (`fuentes/web/db-wal-recuperacion.md`),
   ADR 0001-0010, informes. Nada se borra.
3. Se reutiliza lo que sirve al nuevo objetivo: la consolidación crítica de las investigaciones de NotebookLM, el registro de fuentes con
   estados (consultada/verificada/recomendada), la verificación determinista contra la fuente, los validadores de enlaces y frontmatter,
   el parser real de Mermaid, el sandbox de laboratorios (útil para los experimentos del propio estudiante) y la disciplina de
   trazabilidad. El inventario de 172 conceptos se usa solo como una entrada más, no como taxonomía.
4. Lo que no condiciona el nuevo diseño: la carpeta `wiki/` generada, el contrato de "nota de concepto escrita por IA", el planificador
   de producción y el conductor. Quedan como herramientas dormidas.

**Consecuencias.** El producto principal pasa a ser el vault del Master Roadmap (ver ADR 0012 y siguientes). El presupuesto de Codex no se
gasta en escribir artículos.
