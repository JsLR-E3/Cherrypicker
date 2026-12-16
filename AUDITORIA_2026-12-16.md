# Auditoría de solo lectura — Cherrypicker (Midnamer) · 2026-12-16

Sesión auxiliar lanzada desde otra sesión. **Solo lectura:** no se ha modificado ningún fichero del proyecto salvo
crear este; sin commit ni push; nada instalado ni descargado; `reference/` solo listado (nombres y sha256 de dos copias
de trabajo, sin leer su contenido). Fuera del proyecto solo se ha leído la plantilla y la FW1884.

Gravedad: **Alta** (puede perder datos, filtrar algo privado o dejar el proyecto en un estado que la sesión siguiente
no ve) · **Media** (falla en un caso real o confunde a la sesión siguiente) · **Baja** (molestia, caso raro o
documentación). Estado: CONFIRMADO (visto o ejecutado) · PROBABLE (deducido del código, sin reproducir).

## 1. Resumen

El proyecto está **sano y casi al día**: `comprobar.py` sin errores ni avisos, `swift test` pasa en los dos paquetes
(MidnamKit 12/12, app 111/111), ningún `.midnam` privado del usuario ni nada de `reference/`/`incoming/` versionado
(ni ahora ni en el historial) y ningún secreto. La estructura de `.claude/` es la de la plantilla actual (T-013 hecha
y sin desfase). Lo importante está **fuera del código**:

1. Hay un **cambio sin commit** en `TAREAS` escrito por otro proyecto (MIDI FX AU) con una **tarea pendiente que no
   está en la tabla**: los PCM-81/91 instalados en DP ya no son los de `reference/midnam_trabajo/`.
2. Hay **1 commit sin subir** desde el 2026-10-27.
3. El `README.md` enlaza al código fuente en GitHub, pero el repositorio se creó **privado** (T-002) y no consta
   decisión de hacerlo público: la oferta de código que pide la GPL no se cumpliría si se reparte el `.zip`.

## 2. Método (comandos ejecutados y resultado real)

| Comprobación | Comando | Resultado |
|---|---|---|
| Estado de git | `git status --short`, `git branch -a -vv`, `git log` | `M TAREAS_TEMPORALES_PENDIENTES.md`; `main` **ahead 1** de `origin/main` (912e674); sin otras ramas; 148 commits |
| Documentación | `python3 .claude/scripts/comprobar.py` | `comprobar: 0 error(es), 0 aviso(s)` |
| Material de terceros | `git ls-files reference incoming`; historial con `git log --all --name-only` | Solo `reference/README.md` (permitido por `.gitignore`); nada de `incoming/` nunca |
| `.midnam` versionados | `git ls-files \| grep .midnam` y `<Manufacturer>/<Model>` de cada uno | 20 ficheros en `captures/exp0xx/`, todos de prueba: «Cherrypicker / CP …», «Prueba», «360 Systems / MIDIBass» sintético (docs/13:222). Ninguno de los aparatos del usuario |
| Secretos | `git ls-files -z \| xargs -0 grep -nIE 'api_key\|secret\|token\|password\|BEGIN …\|ghp_…\|sk-…'` | Solo falsos positivos (`comprobar.py`, `medir.py`, `LICENSE`, `docs/10`) |
| Pruebas | `cd src/MidnamKit && swift test`; `cd src/CherryPickerApp && swift test` (dependencias solo locales, nada se descarga) | **12/12** y **111/111**, 0 fallos (exit 0). MidnamKit leyó los 6 ejemplos privados (ida y vuelta idéntica) |
| Plantilla | `diff` de `.claude/`, `docs/10`, `docs/plantillas`, `docs/remoto`, `.gitignore`, `.gitattributes` contra `PLANTILLA Recuperacion/plantilla` | Idénticos salvo la adaptación «aparato → DP/módulo» (2–4 líneas por fichero) |
| FW1884 | `diff` de `.claude/` y lectura de su `CLAUDE.md` | `.claude/` igual salvo que la FW1884 **no** tiene los permisos de `settings.json` que sí tienen la plantilla y Cherrypicker |

## 3. Hallazgos

### Alta

**A1 · Tarea viva fuera de la tabla y copias de trabajo desfasadas de lo instalado en DP** — CONFIRMADO
- `TAREAS_TEMPORALES_PENDIENTES.md:26-37` (cambio **sin commit**, `git diff`): «AVISO de MIDI FX AU (2026-11-23…)».
  Otro proyecto recalculó las marcas [F]/[M]/[E]/[T] de `PCM-81 optimizado` y `PCM-91 optimizado` y **ya los instaló**
  en `/Library/Audio/MIDI Devices/MOTU/Lexicon/` (sha256 `6b6a8c57…` y `f1e40a99…`). Dice «Pendiente aquí: copiar los
  nuevos a `reference/midnam_trabajo/` y anotarlo en un EXP».
- Comprobado: `reference/midnam_trabajo/PCM-81 optimizado.midnam` = `6a629e7daf44…` y `PCM-91 optimizado.midnam` =
  `7e13c3e512fe…`: **siguen siendo los anteriores**. Lo instalado en DP ya no coincide con la copia de trabajo del
  proyecto ni con lo que cuentan EXP-037/EXP-038 (sus apartados «Deshacer» describen un estado que ya no existe).
- Problemas: (a) la tarea está en prosa dentro de ESTADO ACTUAL, no en la tabla TAREAS (vacía, `:53-55`) ni con ID;
  (b) el aviso está **sin commit**: si se pierde la copia local, la sesión siguiente no lo verá (regla «el repositorio
  es la memoria»); (c) si alguien abre ahora la copia de `midnam_trabajo` en Midnamer y la reinstala con «Install in
  DP…», **pisaría** las marcas nuevas (la app guarda una copia en `~/Library/Application Support/Midnamer/Backups/`,
  así que se puede recuperar, pero nadie lo sabría).
- Arreglo propuesto: commit de `TAREAS` tal cual; convertir el aviso en **T-038** (Pri A) y registrar **EXP-045** al
  copiar (con permiso del usuario: la carpeta del otro proyecto está fuera de esta) los ficheros nuevos a
  `reference/midnam_trabajo/`, comprobando sha256 contra lo instalado.

**A2 · Commit sin subir desde hace 7 semanas** — CONFIRMADO
- `git branch -vv`: `main 912e674 [origin/main: ahead 1]` (2026-10-27, «EXP-032: anotar el consejo de uso de las dos
  LXP-15»). `estado.sh` también dice «remotos: nunca se ha hecho fetch», así que no se sabe si `origin` tiene algo
  nuevo (por ejemplo, ramas `claude/…` de la nube).
- Arreglo: el usuario hace `git fetch` y `git push` (regla 7).

### Media

**M1 · El README promete un código fuente que quizá no es accesible (GPL)** — PROBABLE
- `README.md` (commit `56a3ed0`): «Source code: <https://github.com/JsLR-E3/Cherrypicker>». `docs/15_HISTORIAL.md:48`
  (T-002): «Repo GitHub privado `JsLR-E3/Cherrypicker`». No hay decisión D-NNN de hacerlo público, y
  `TAREAS:66-68` dice que dónde publicar y «el código fuente que pide la GPL los decide el usuario». No se ha consultado
  GitHub (sin red en esta auditoría).
- Si se reparte `build/Midnamer-0.9.0.zip` (lleva el README dentro, D-013) con el repo privado, el enlace no sirve.
  Antes de hacerlo público, revisar que el historial no lleve nada que el usuario no quiera publicar: `captures/exp001/
  midnam_estructura.txt` y `captures/exp002/carpetas_dp.txt` contienen **nombres y estructura** (no contenido) de sus
  `.midnam` y rutas de su sistema; los `docs/` nombran sus aparatos y el usuario `E3` (`TAREAS:23`). D-004 lo permite
  (estructura y recuentos), pero conviene que el usuario lo sepa.
- Arreglo: decisión del usuario (D-014): repo público, código en el `.zip`, o quitar el enlace.

**M2 · `docs/16_ARQUITECTURA.md` desfasado** — CONFIRMADO
- `docs/16_ARQUITECTURA.md:3-5` conserva el texto de la plantilla («Se escribe cuando el roadmap fije los
  componentes… helper de usuario (LaunchAgent…)… FW-1884»), que no aplica a una app de documentos.
- `:11`: «CoreMIDI en la fase 4» (ya hecha) y «`build/CherryPicker.app`» (desde D-011 es `build/Midnamer.app`). No
  menciona `MIDIOut`, `InstallInDP`, Import, Categories ni `tools/distribuir.sh`.
- Arreglo: reescribir la tabla con los módulos de `src/` (21 ficheros de app, 15 de Core, 4 de MidnamKit).

**M3 · Estados de EXP-037 y del historial no coinciden** — CONFIRMADO
- `docs/13_REGISTRO_DE_EXPERIMENTOS.md:951`: «COMPLETADO (la versión con los grupos de la User Guide, **sin volver a
  probar en DP**)». `docs/15_HISTORIAL.md:15` y el commit `37734b1` dicen «probado en DP» / «reinstalado en DP».
  Lo reinstalado (sha `6a629e7d…`) no se probó en DP después del cambio; y ya fue sustituido por A1.
- Arreglo: al cerrar T-038, probar en DP los PCM nuevos y dejar el estado real en EXP-045.

**M4 · Escritura parcial en «Install in DP…» sin informe de cómo deshacer** — PROBABLE
- `src/CherryPickerApp/Sources/CherryPicker/InstallSheet.swift:99` escribe el `.midnam` y después, `:104-109`, el
  `.middev`. Si falla lo segundo (p. ej. carpeta de otro propietario, como `Viscount`, `TAREAS:23`), `commit()` lanza
  el error **antes** de componer `report` (`:112`): el `.midnam` ya quedó instalado (y el anterior en Backups), pero
  el usuario no ve la ruta de la copia ni cómo deshacerlo.
- Arreglo: componer el informe con lo hecho también en el camino de error.

### Baja

**B1 · Nombres con caracteres de control producen XML inválido** — PROBABLE
- `src/MidnamKit/Sources/MidnamKit/XMLWriter.swift:41-56` solo escapa `& < > " '`. Un nombre pegado con un carácter
  de control (U+0001–U+001F salvo tab/LF/CR) da un fichero que ningún parser acepta; un tab o salto de línea en un
  atributo se normaliza a espacio al releerlo. No se ha encontrado saneado en `PatchEditing.swift` ni
  `BankEditing.swift` (`grep controlCharacters|newlines` sin resultados). Caso raro (pegar desde PDF/OCR, justo el
  flujo de `TAREAS:63`).
- Arreglo: quitar o rechazar caracteres de control al pegar o renombrar; test en MidnamKit.

**B2 · Solo se abren ficheros UTF-8** — PROBABLE
- `src/CherryPickerApp/Sources/CherryPicker/MidnamDocument.swift:21`: `String(data:encoding:.utf8)`; un `.midnam`
  en ISO-8859-1 o UTF-16 da error al abrir. Los 6 del usuario son UTF-8; los de otros fabricantes podrían no serlo.
  Conviene anotarlo en el README (limitación) o leer la codificación del prólogo.

**B3 · Nombre de fabricante sin sanear del todo** — PROBABLE
- `src/CherryPickerApp/Sources/CherryPickerCore/InstallInDP.swift:39-41` cambia `/` y `:`, pero un fabricante «..»
  o que empiece por «.» crearía la carpeta fuera de `MOTU/` o oculta. Lo teclea el propio usuario: riesgo mínimo.

**B4 · Pruebas que dependen de ficheros privados** — CONFIRMADO
- `src/MidnamKit/Tests/MidnamKitTests/RoundTripTests.swift:180-190` y `DTDValidationTests.swift:12` leen
  `reference/midnam_usuario/` y `reference/dtd/` y se **omiten** si faltan. En la nube (sin `reference/`) «12/12» no
  incluye la ida y vuelta de los ejemplos reales ni la validación DTD. Correcto según D-004, pero `CLAUDE.md` («12
  tests: ida y vuelta byte a byte…») no lo dice; una sesión en la nube podría dar por buena una prueba que se omitió.
- Arreglo: una línea en `CLAUDE.md` («en la nube se omiten 2: sin `reference/`») o un fixture propio anonimizado.

**B5 · Documentación con el nombre antiguo o estado de borrador** — CONFIRMADO
- `CLAUDE.md:46`: «`tools/capturar_app.sh` guarda en PNG solo las ventanas de **CherryPicker**», pero el script
  captura «Midnamer» (`tools/capturar_app.sh:8`, `tools/ventanas_app.swift:4`).
- `docs/00_MASTER_INDEX.md:33`: `docs/20` «(T-010, borrador)», cuando `docs/20_DISENO_APP.md:3` dice «ACORDADO».
- `docs/14_ROADMAP.md:36-46`: las 6 fases COMPLETADAS, pero no hay fase o fila para lo que vino después (0.9.0,
  reparto, D-013; Note Lists fuera). El roadmap no dice qué falta para la 1.0.
- `reference/README.md:12` (versionado): la fila de `midnam_trabajo/` describe 4 ficheros; hay 13 (EFX 100, LXP-15,
  SPX2000, PCM-91 optimizado… sin anotar).

**B6 · Cabecera de TAREAS** — CONFIRMADO
- `TAREAS:6` «Actualizado: 2026-10-25», con un commit posterior (`912e674`, 10-27, solo `docs/13`) y el aviso de
  11-23 sin fecha en cabecera. «IDs libres: T-038 · EXP-045 · D-014» (de `estado.sh`) sigue siendo correcto.

### Lo que está bien (sin hallazgo)

- **Ninguna tarea COMPLETADA sin prueba:** las 37 filas de `docs/15_HISTORIAL.md` citan commit y EXP/D; la tabla de
  TAREAS está vacía y no hay PENDIENTE-LOCAL olvidadas (la tabla de validación local está vacía y todo lo que
  necesitaba DP o un módulo tiene resultado del usuario en su EXP). Todos los EXP 006–044 tienen «Estado:» (los
  001–005 son del formato antiguo, sin esa línea; no es un problema).
- **Regla 2/6 (privacidad y terceros):** nada de `reference/midnam_usuario/` ni de `incoming/` versionado ahora ni en
  ningún commit; `captures/exp001` guarda solo estructura y recuentos, como pide D-004.
- **Regla 4 (MIDI):** `Audition.swift:22-80` construye solo CC0/CC32, Program Change y Note On/Off, y `MIDIOut.send`
  (`MIDIOut.swift:52-65`) rechaza cualquier otro mensaje antes de enviar; el Note Off se envía también al cerrar el
  documento (`MidnamDocument.swift:102-110`). Bien resuelto.
- **Regla 3 (carpetas de DP):** «Install in DP…» pide confirmación antes de sustituir, guarda copia y dice cómo
  deshacer; no toca los `.middev` de MOTU/Apple (`InstallInDP.swift:5-7`).
- **Regla 11 (CPU):** medida y anotada en los EXP de la app (docs/13:448, :616, :1032).

## 4. Frente a la plantilla y a la FW1884 (T-013)

- **T-013 está hecha y sin desfase:** `docs/15_HISTORIAL.md:38` (commit `030bceb`, 2026-10-20). La plantilla no ha
  cambiado desde entonces (último commit `e8adc09`, 2026-10-20, sin cambios locales). Los ficheros genéricos
  (`comprobar.py`, `medir.py`, `settings.json`, `.gitignore`, `.gitattributes`, `docs/plantillas/`, `docs/remoto/`,
  `protocol/discarded/README.md`) son **idénticos**; `estado.sh`, `inicio`, `cierre`, `analista-referencia` y
  `docs/10` solo cambian «el aparato» por «DP 11.36 / un módulo», que es la adaptación correcta a la variante
  `--programa`. **No falta nada de la plantilla.**
- **Frente a la FW1884** (más madura en código, no en `.claude/`): su `.claude/` es igual salvo que le **faltan** los
  permisos de `settings.json` que Cherrypicker sí tiene. Ideas suyas que Cherrypicker podría adoptar (propuestas, no
  faltas):
  - Regla «pruebas sin hardware antes de instalar» (su regla 13: `make -C tests` antes de instalar): aquí sería
    `swift test` en los dos paquetes antes de `empaquetar_app.sh`/`distribuir.sh` o de instalar en DP.
  - Script de desinstalación (`tools/uninstall-helper.sh` allí): aquí, uno que retire de `MOTU/Cherrypicker/` y de los
    `.middev` «(Midnamer)/(CherryPicker)» las instalaciones de prueba que los EXP dejan «sin retirar» (EXP-011, 013,
    015, 016, 021, 022, 027, 039…), hoy repartidas en 10+ apartados «Deshacer».
  - Auditorías numeradas en `docs/3x_AUDITORIA_…` siguiendo `docs/plantillas/AUDITORIA.md` (allí `docs/31…38`). Esta
    se ha dejado en la raíz porque así se pidió; si se conserva, moverla a `docs/31_AUDITORIA_2026-12-16.md`.

## 5. Siguiente paso recomendado

1. **Usuario:** commit de `TAREAS_TEMPORALES_PENDIENTES.md` (el aviso de MIDI FX AU) y `git fetch` + `git push`
   (A1, A2).
2. **Siguiente sesión, Pri A — T-038:** traer los PCM-81/91 con las marcas recalculadas a `reference/midnam_trabajo/`
   (permiso para leer la carpeta de MIDI FX AU), sha256 igual a lo instalado, validar con `tools/validar_midnam.sh`,
   probar en DP y registrarlo en **EXP-045**; corregir de paso EXP-037/038 y `reference/README.md` (M3, B5).
3. **Usuario decide (D-014)** cómo cumplir la GPL antes de repartir el `.zip` (M1).
4. Lote pequeño de documentación: `docs/16` (M2), `CLAUDE.md:46` y nota de tests omitidos (B4, B5), índice y roadmap
   hacia la 1.0.
5. Código, cuando haya una tarea de app: M4, B1 (con test) y B2.
