---
name: auditoria
description: "Auditoría general de solo lectura (docs/plantillas/AUDITORIA.md), con un subagente por componente. Usar cuando el usuario pida una auditoría."
argument-hint: "[componentes opcionales]"
allowed-tools:
  - "Bash(.claude/scripts/estado.sh*)"
  - "Bash(.claude/scripts/ver.sh*)"
  - "Bash(git status*)"
  - "Bash(git diff*)"
  - "Bash(git log*)"
  - "Bash(git rev-parse*)"
  - "Read"
  - "Grep"
  - "Glob"
---

# Auditoría general

Objetivo: una foto fiable del proyecto sin cambiar nada; los arreglos van después, en el orden que acuerde el usuario.
Formato y método (pasos 1–11): `docs/plantillas/AUDITORIA.md`. Componentes pedidos (vacío = todos): $ARGUMENTS

Vocabulario y rutas, de `.claude/proyecto.conf`: `TIPO` (qué se recupera y adónde se escribe: el hardware o los
ficheros del usuario), `ENTORNO_LOCAL` (lo que solo hay en local) y las rutas del registro, las decisiones y TAREAS.

1. **Preparar** (sin leer registros enteros):
   - Commit auditado: `git rev-parse --short HEAD`. Si hay cambios sin commit, decirlo: lo compilado llevará «-dirty».
   - Auditoría anterior: la última `docs/*AUDITORIA_*.md`; de ella, su commit, su último ID (`grep -o '^| *[A-Z]-[0-9]*'`)
     y las filas aún abiertas. Si no hay, es la primera: los IDs empiezan en A-01.
   - Componentes y cómo se compilan: «Compilar y probar» de `CLAUDE.md` y `docs/16` (el apartado de cada uno).
2. **Permiso, una sola vez** (regla 12): leer lo instalado, `~/Library/Logs` y ejecutar validadores que cargan lo
   instalado. Sin permiso, esos pasos quedan «sin permiso». En la nube, lo que pida `ENTORNO_LOCAL` queda
   `PENDIENTE-LOCAL`. Nada se instala, se envía ni se escribe fuera del proyecto.
3. **Pasos globales, en esta sesión y en serie** (1, 3, 5, 9 y 10 del método): compilación desde cero, `make -C tests`,
   `tools/install.sh --comprobar`, tamaño de los registros, CPU. Salidas filtradas: avisos, errores y resumen, con el
   código de salida.
4. **Un subagente `revisor-componente` por componente, todos en el mismo mensaje** (en paralelo; modelo según
   `TRABAJO_CON_CLAUDE` §3, el más económico que sea fiable). A cada uno: el componente y sus rutas, el commit de la
   auditoría anterior, sus avisos del paso 3, su validador (y si hay permiso), las filas abiertas que le tocan y `TIPO`.
   Los componentes pequeños pueden ir juntos; la documentación general (roadmap, manual), en uno más o aquí.
5. **Reunir:** quitar duplicados; un hallazgo Alta o Media PROBABLE se comprueba (leer la línea o reproducirlo) antes de
   darlo por bueno; numerar siguiendo la auditoría anterior; ordenar por gravedad.
6. **Escribir** `docs/3x_AUDITORIA_AAAA-MM-DD.md` (número libre de la serie 30–39) desde la plantilla: resumen
   (≤ 10 líneas), método con el resultado de cada paso, hallazgos, y el estado nuevo de lo abierto en la anterior.
7. **Informe al usuario** (≤ 15 líneas): recuento por gravedad, lo Alto y Medio en una línea cada uno, lo que no se
   pudo hacer y un orden de arreglo propuesto. Lo que acuerde va a §4 del documento y a TAREAS (T-NNN por arreglo o
   grupo); después, `/cierre`.
