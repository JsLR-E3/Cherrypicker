# TAREAS TEMPORALES PENDIENTES — Cherrypicker

> Continuidad: **solo el estado vivo.** Reglas en `CLAUDE.md`; procedimientos en `/inicio` y `/cierre`.
> Al cerrar, lo COMPLETADO sale de aquí a `docs/15_HISTORIAL.md` (una línea por tarea) y ESTADO ACTUAL se reescribe,
> no se amplía. Objetivo: que este fichero quepa en una lectura (< 150 líneas).
> Actualizado: 2026-12-17 · local (`main`) · T-040 cerrada (D-014); T-039: plantilla aplicada, falta revisar `CLAUDE.md`.

<!-- Estados: PENDIENTE · EN PROGRESO · BLOQUEADA (por qué) · IMPLEMENTADA (sin verificar) ·
     PENDIENTE-LOCAL (hecha; falta probarla en el Mac/aparato) · COMPLETADA (verificada: qué se ejecutó y resultado).
     Prioridad: A (lo siguiente) · B · C. Una tarea con varios pasos o archivos lleva su ficha en «Fichas». -->

## ESTADO ACTUAL

- **App Midnamer** (antes CherryPicker; D-006, D-011): fases 1–6 completadas (`docs/14`), `swift test` 111/111,
  `tools/empaquetar_app.sh` → `build/Midnamer.app`, 0.9.0 en `.zip` (D-013). Árbol de D-010 en Patch Banks (P22, EXP-039).
  Guía en `README.md` y Help (D-012); detalle en `docs/30`. Claude ve la app con `tools/capturar_app.sh`.
- **`.midnam` del usuario optimizados y probados en DP:** M3000, DSP-128 Plus, LXP-15 I/II, SPX2000, PCM-81, PCM-91 y
  EFX 100 (EXP-030–038, EXP-044), con la norma D-010 (• y ├ └) y marcas [F]/[M]/[E]/[T]. Copias de trabajo privadas en
  `reference/midnam_trabajo/`; manuales en `reference/manuales/<modelo>/`.
- **Instalado en DP a propósito** (cada EXP dice cómo deshacerlo): `MOTU/Cherrypicker/` (pruebas EXP-011–039) y los
  «… optimizado» / «LXP-15 … Presets|Registers» de `MOTU/TC Electronic`, `Digitech`, `Lexicon`, `Yamaha` y `Viscount`.
- **Permisos:** `MOTU/Digitech`, `Lexicon` y `Yamaha` son del usuario desde 2026-10-24 (deshacer: `sudo chown root` sobre
  las tres); `TC Electronic` ya lo era; `Viscount` es del usuario `E3` (hace falta `sudo`).
- Original en Snow Leopard para contrastar (EXP-009, EXP-012). Idea futura: `docs/40_IDEA_EDITOR_FX_BCR2000.md`.

- **PCM-81/91 optimizados: son de MIDI FX AU** (D-014): allí se editan, se instalan y se prueban. Las copias de
  `reference/midnam_trabajo/` (iguales a lo instalado el 2026-11-23, EXP-045) son solo de consulta: no «Install in DP…».

## EN PROGRESO

- —

## PENDIENTE DE VALIDACIÓN LOCAL

Trabajo hecho (a menudo en la nube) que solo se puede dar por bueno tras probarlo en el Mac del proyecto.

| Tarea | Qué probar y cómo | Necesita | Rama/commit |
|---|---|---|---|
| — | — | — | — |

## TAREAS

| ID | Pri | Estado | Tarea (objetivo) | Depende de | Siguiente paso / criterio de aceptación |
|---|---|---|---|---|---|
| T-039 | A | EN PROGRESO | Adoptar el primer paquete de la plantilla (`proyecto.conf`, `ver.sh`, scripts y reglas nuevas) | Repaso de la auditoría | Hechos los pasos 1–3 (plantilla `f476473` aplicada entera). Falta el 4: `CLAUDE.md` |

## Fichas

### T-039 Adoptar el primer paquete de la plantilla (T-038 queda para la tarea que propone la auditoría)
- Aviso de `PLANTILLA Recuperacion` (2026-12-16, commits `bbbba24` y `8603e7f`; README de la plantilla, «Actualizar
  un proyecto ya creado»): `.claude/proyecto.conf`, `ver.sh ID`, scripts, skills y agente genéricos, reglas nuevas.
- 1. `"../PLANTILLA Recuperacion/actualizar_proyecto.sh" "$PWD" --aplicar` → solo crea `.claude/proyecto.conf`.
  Ajustar: `TIPO=programa`, `ENTORNO_LOCAL=el Mac, Xcode, DP 11.36, un módulo o MIDI`, `COMMIT_CON_PERMISO=no`
  (rutas: las de la plantilla). Commit.
- 2. Informe (sin `--aplicar`). Antes de aplicar, comparar nuestros retoques de `.claude/scripts/`, skills y agente
  («aparato» → DP y módulos) con la plantilla y decir al usuario si se pierde algo que no sea vocabulario.
- **Hecho (2026-12-17):** 1 (`0227675`); 2: lo que se perdía era solo vocabulario (`docs/10`: «ni el aparato» donde
  decía «ni DP 11.36, ni los módulos»); 3: aplicada entera, `settings.json` igual al de la plantilla (permiso de `ver.sh`);
  `comprobar.py`, `estado.sh`, `ver.sh` y `medir.py` funcionan. `PLUGIN_AU.md` y `tests/check.h` no se usan aquí.
- 3. Con su visto bueno, `--aplicar`. 4. `CLAUDE.md`: proponer solo lo que falte (no sobrescribir un fichero entero,
  instalar con DP cerrado); material privado y fuera de la carpeta ya están en las reglas 2 y 3.

## SIGUIENTE PASO EXACTO

**Lo primero:** lo que queda de `AUDITORIA_2026-12-16.md` (A1 resuelto con T-040 y D-014): medios: GPL y repo
privado (la auditoría la llama D-014; será D-015, decide el usuario), `docs/16`, «Install in DP…» sin informe si
falla a medias; bajos: `CLAUDE.md:46`, índice y roadmap hacia la 1.0. Y T-039 paso 4: proponer al usuario las reglas de `CLAUDE.md`
que falten de verdad (el informe da 8; varias ya están con otras palabras) y decidir si hace falta `tools/install.sh`.

0. Si llega otro `.midnam` del usuario: copiarlo a `reference/midnam_trabajo/`, leer el manual (`swift tools/pdf_a_texto.swift`;
   si es un escaneo, `swift tools/ocr_pdf.swift`; salida al scratchpad), comparar nombres y Bank Select, decidir con él y aplicar D-010, como en EXP-037/EXP-044; el árbol de D-010 ya se hace en la
   app (Patch Banks: Convert, ⌘→/⌘←, Mark as All Patches; EXP-039). Manuales en `incoming/` → `reference/manuales/<modelo>/`.
1. **Con el usuario, decidir el siguiente bloque:** repartir `build/Midnamer-0.9.0.zip` (`tools/distribuir.sh`; dónde
   publicarlo y el código fuente que pide la GPL los decide el usuario) y recoger comentarios para la 1.0 o Note Lists (fuera por ahora,
   docs/20 §7.1). Lo que salga del uso real de la app, como tarea nueva.
