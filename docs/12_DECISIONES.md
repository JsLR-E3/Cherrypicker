# 12 — DECISIONES

Decisiones técnicas y acuerdos con el usuario que condicionan el trabajo futuro. Una entrada por decisión, más
recientes arriba; no se borran: si una decisión cambia, se añade otra que la **sustituye** y se marca la antigua.
Lo que es solo una propuesta va en la tarea o en `docs/remoto/`, no aquí.

<!--
## D-001 · AAAA-MM-DD · Título breve
- **Decisión:** …
- **Motivo:** … (EXP-…, documento, medida)
- **Alternativas descartadas:** … y por qué
- **Quién:** usuario / propuesta de Claude aceptada por el usuario
- **Estado:** vigente · sustituida por D-…
-->

## D-015 · 2026-12-17 · El código fuente va dentro del .zip (GPL-3.0)

- **Decisión:** `build/Midnamer-<VERSION>.zip` lleva, junto a `Midnamer.app`, la carpeta **Source code** con el código
  completo para compilarla (`src/`, `tools/empaquetar_app.sh`, `tools/distribuir.sh`, `tools/icono/`, `LICENSE`,
  `README.md`, `VERSION` y los ficheros sintéticos de `captures/` que usan los tests) y `SOURCE.txt` con el commit y cómo
  compilar. `tools/distribuir.sh` lo saca del commit con `git archive` y se niega a montar el `.zip` si esas rutas tienen
  cambios sin commit. El README ya no enlaza al repositorio, que sigue **privado**.
- **Motivo:** la GPL-3.0 (D-011) pide dar el código fuente con el binario; el enlace a un repositorio privado no lo
  cumplía (auditoría del 2026-12-16, M1). Así no se publica el historial del repositorio (nombres y estructura de los
  `.midnam` del usuario, sus aparatos y rutas) ni nada de `docs/`, `reference/` o capturas de pantalla (EXP-047).
- **Alternativas descartadas:** hacer público el repositorio (expone el historial); quitar el enlace y aplazar el reparto.
- **Quién:** usuario (2026-12-17).
- **Estado:** vigente.

## D-014 · 2026-12-17 · Los `.midnam` del PCM-81 y del PCM-91 son de MIDI FX AU

- **Decisión:** la versión buena de `PCM-81 optimizado.midnam` y `PCM-91 optimizado.midnam` es la del proyecto
  **MIDI FX AU** (`../MIDI FX AU/reference/PCM81/` y `…/PCM91/MIDNAM/`), que calcula sus marcas [F]/[M]/[E]/[T] con su
  herramienta (`tools/pcm_marcas.py`, su D-058), los instala en DP y los prueba allí. Aquí no se editan ni se instalan:
  las copias de `reference/midnam_trabajo/` son solo de consulta y para probar la app (abrir, no «Install in DP…»).
- **Motivo:** el 2026-11-23 MIDI FX AU instaló versiones nuevas y la copia de aquí se quedó atrás; reinstalar desde
  Midnamer habría pisado las marcas buenas (auditoría del 2026-12-16, A1). Dos fuentes de la verdad para el mismo
  fichero vuelven a desfasarse (EXP-045).
- **Alternativas descartadas:** mantener aquí una copia sincronizada y probarla en DP (T-040 tal como se planteó):
  repite trabajo y deja el riesgo cada vez que MIDI FX AU cambie las marcas.
- **Quién:** propuesta de Claude aceptada por el usuario.
- **Estado:** vigente. Los demás `.midnam` optimizados (M3000, DSP-128 Plus, LXP-15, SPX2000, EFX 100) siguen aquí (D-010).

## D-013 · 2026-10-24 · Primera versión para compartir: 0.9.0, universal, .zip con firma ad hoc

- **Decisión:** `VERSION` 0.9.0 (beta, a la espera de comentarios antes de la 1.0). Para repartir,
  `tools/distribuir.sh` monta Midnamer.app **universal** (arm64 + x86_64, macOS 13+), con `README.md` y `LICENSE` en
  `Resources`, y la comprime con `ditto` en `build/Midnamer-<VERSION>.zip`. Firma **ad hoc**, sin notarizar (no hay
  cuenta de Apple Developer): la primera vez hay que abrirla con «Open Anyway» (README, Installing).
- **Motivo:** elección del usuario entre propuestas de Claude; DP 11.36 también es universal.
- **Alternativas descartadas:** 1.0 o seguir con 0.1.0; solo Apple silicon; `.dmg`; Developer ID y notarización
  (necesitan la cuenta de pago; se puede añadir después).
- **Quién:** usuario, 2026-10-24.
- **Estado:** vigente.

## D-012 · 2026-10-24 · Guía de uso en inglés en el README y en Help

- **Decisión:** la guía para quien recibe Midnamer (usuarios de DP, sin compilar) está en `README.md`, **en inglés**
  como la interfaz, y la parte entre `<!-- help:start -->` y `<!-- help:end -->` es la que la app muestra en
  **Help ▸ Midnamer Help** (⇧⌘?; `tools/empaquetar_app.sh` copia el README en `Resources`). Un solo texto: al cambiar
  la app se actualiza el README. El resto de la documentación sigue en español; `docs/30` queda como manual detallado.
- **Motivo:** elección del usuario (destinatario, idioma y sitio) entre propuestas de Claude.
- **Alternativas descartadas:** guía también en español o solo en español; «Léeme» suelto junto a la app; README
  solo, sin ayuda en la app; ayuda de Apple (Help Book), más compleja para lo mismo.
- **Quién:** usuario, 2026-10-24.
- **Estado:** vigente.

## D-011 · 2026-10-24 · Nombre Midnamer, icono propio y GPL-3.0

- **Decisión:** la app se llama **Midnamer** (menú, Dock, ejecutable `Midnamer`, `build/Midnamer.app`, identificador
  `local.midnamer.app`, copias en `~/Library/Application Support/Midnamer/Backups/`, `.middev` propio
  «<Fabricante> (Midnamer).middev», `<Author>Midnamer</Author>` en los ficheros nuevos). El proyecto, el repositorio y
  los módulos de Swift (`CherryPickerApp`, `CherryPickerCore`) conservan su nombre: son internos. Si en una carpeta de
  DP ya existe el `.middev` del nombre anterior «(CherryPicker)», la app sigue escribiendo en ese, para no repartir los
  modelos en dos ficheros. Las preferencias del identificador anterior se copian una vez al nuevo (Open Recent no).
  Icono propio dibujado por código (`tools/icono/dibujar_icono.swift`: lista de nombres y conector MIDI DIN de 5
  pines), generado al empaquetar. Licencia del repositorio: **GPL-3.0** (`LICENSE`, la que ya estaba). Las frases del
  original que la app usaba como tooltips o avisos se reescriben (EXP-041); las etiquetas cortas (títulos, botones,
  opciones) se mantienen (regla 10).
- **Motivo:** D-007 (CherryPicker y su cereza son de Alterspective); elección del usuario entre propuestas de Claude.
- **Alternativas descartadas:** PatchNamer, «Bank & Patch»; licencia MIT o sin licencia libre; renombrar también los
  módulos y la carpeta del paquete (cambio grande sin efecto visible).
- **Quién:** usuario (nombre, icono hecho por Claude, licencia), 2026-10-24.
- **Estado:** vigente.

## D-010 · 2026-10-24 · Sub-bancos en árbol en los `.midnam` del usuario

- **Decisión:** al organizar los `.midnam` del usuario, un grupo es un banco con todos sus presets seguido de sus
  sub-bancos, cuyo nombre empieza por «├ » (U+251C y espacio) y, el último del grupo, por «└ » (U+2514 y espacio):
  «Studio», «├ Halls»… «└ Delay/Pitch/Mod». El banco con todos los presets del aparato o de su memoria principal
  empieza por «• » (U+2022): «• All Presets», «• PRESET»; los demás bancos padre, sin símbolo. («● », U+25CF, se
  probó primero y en DP se veía demasiado grande, EXP-034.) Si el banco padre no existe, se crea con los presets de sus
  sub-bancos (Bank Select por patch si cruza un límite de 128). Los nombres de lista tienen que ser únicos en el fichero:
  si dos grupos tienen sub-bancos con el mismo nombre, se deja el nombre completo («├ Indoor Medium», «├ Outdoor
  Medium»). El usuario la pide para todos los ficheros hechos (M3000, DSP-128 Plus, LXP-15 I/II, SPX2000) y los
  siguientes (2026-10-24, EXP-035). Se aplica a LXP-15 I/II
  y SPX2000 y es la norma para los siguientes.
- **Motivo:** DP 11.36 solo muestra un nivel de submenús (EXP-006, EXP-011) y respeta el orden del fichero (EXP-013);
  muestra bien estos símbolos y los espacios iniciales en los nombres de banco (EXP-033). El árbol deja ver qué cuelga
  de qué y dónde acaba el grupo.
- **Alternativas descartadas:** «- » (lo usaba el usuario en el SPX2000; menos claro), sangría con espacios, `›`, `▸`,
  `→`, `·`, `—` (todos se ven bien en DP, EXP-033).
- **Quién:** usuario (2026-10-24).
- **Estado:** vigente.

## D-009 · 2026-10-24 · Pestaña Controllers sencilla aunque DP no la use

- **Decisión:** la fase 5 se hace con una pestaña Controllers sencilla: listas de controles del dispositivo, sus
  controles (número 0–127 y nombre, ordenados por número) y qué Channel Sets usan cada lista (P20). Sin `Values` ni
  `ValueNameList` (se conservan si vienen en el fichero) ni edición de listas dentro de un Channel Set o de un patch.
- **Motivo:** DP 11.36 no muestra estos nombres en ningún sitio mirado y su manual no los menciona (EXP-006,
  EXP-027), pero el usuario la quiere «por si acaso» (otros programas o versiones de DP).
- **Alternativas descartadas:** dejarla fuera (bastaba con que MidnamKit conserve las listas).
- **Quién:** usuario (2026-10-24).
- **Estado:** vigente.

## D-008 · 2026-10-24 · Nota de prueba opcional en la audición (amplía D-002)

- **Decisión:** además de Bank Select (CC0/CC32) y Program Change, la audición puede tocar una **nota de prueba**
  (Note On y su Note Off) por el mismo canal, poco después del cambio de programa. Desactivada por defecto; se activa y
  se ajusta (nota, velocidad, duración) **por fabricante y modelo** en la pestaña MIDI («Test Note»). Sigue sin
  enviarse SysEx, volcados ni ningún otro mensaje (filtro `isAllowedAuditionMessage`).
- **Motivo:** con módulos de sonido sirve para oír el patch sin tocar el teclado; con multiefectos (M3000) no tiene
  sentido y queda apagada (T-021). Una nota no cambia la memoria del módulo (regla 4).
- **Alternativas descartadas:** secuencias o ficheros MIDI («Audition Riff» del original, docs/20 §7.3): más adelante.
- **Quién:** usuario (2026-10-24, al abrir T-025).
- **Estado:** vigente.

## D-007 · 2026-10-20 · Mejoras sobre el original y copyright

- **Decisión:** (1) se puede mejorar CherryPicker o añadir funciones cuando se considere necesario; cada mejora se
  propone, se acuerda con el usuario y queda marcada [PROPUESTA] en `docs/20`. (2) Pensando en distribuir o compartir
  la app: el código es propio y se escribe desde cero (no se copian ni se descompilan binarios ni nibs del original;
  de los nibs y capturas solo se toman la organización y las etiquetas cortas de la interfaz); no se copian el icono,
  las imágenes, el manual ni textos largos (avisos, ayudas); los recursos con listas (p. ej. categorías de
  `Categories.plist`) se rehacen, no se copian; nada de `reference/` se distribuye (ya no se versiona); los ficheros de
  prueba del repositorio son propios. **Antes de compartir la app** hace falta: nombre e icono propios (CherryPicker y
  su cereza son de Alterspective), revisar los textos cortos tomados de los nibs (tooltips) y confirmar la licencia del
  repositorio (`LICENSE` es la GPL-3.0 que venía con la plantilla, sin decidir).
- **Motivo:** indicación del usuario (2026-10-20).
- **Quién:** usuario; el detalle de las medidas, propuesta de Claude.
- **Estado:** vigente.

## D-006 · 2026-10-20 · La app se hace con AppKit (macOS 13 o posterior)

- **Decisión:** app AppKit (NSDocument, NSTableView, hojas), construida en código sin nibs, como paquete Swift
  (`src/CherryPickerApp`) que depende de MidnamKit; `tools/empaquetar_app.sh` monta `build/CherryPicker.app` (hoy `Midnamer.app`, D-011) con firma
  ad hoc. Versión mínima: macOS 13, igual que MidnamKit.
- **Motivo:** el original es AppKit (sus 26 nibs), así que las ventanas se traducen casi una a una (regla 10); las
  tablas de AppKit resuelven edición de celdas, arrastrar entre ventanas, clic en cabecera y deshacer, que en SwiftUI
  dan problemas. Sin proyecto Xcode: se compila y se prueba con `swift build`/`swift test` también desde la terminal.
- **Alternativas descartadas:** SwiftUI (tablas insuficientes para lo que pide `docs/20`); mezcla SwiftUI + AppKit
  (dos tecnologías y un puente que mantener).
- **Quién:** usuario, sobre la recomendación de Claude (2026-10-20); el empaquetado sin Xcode, propuesta de Claude.
- **Estado:** vigente.

## D-005 · 2026-10-20 · Diseño de la app (fase 3): `docs/20_DISENO_APP.md`

- **Decisión:** la app reproduce las ventanas y nombres de CherryPicker descritos en `docs/20` (en inglés). Entran Patch
  Banks, listas de patches, Custom Banks, Find, Zap Dups, Merge, Categories, Import desde otros `.midnam`, Device (modos
  y Channel Sets), Controllers, Preview y Device Setup. Quedan fuera por ahora Note Lists, el thru del teclado y el
  reproductor de ficheros MIDI (se añaden si hacen falta). La audición solo envía CC0/CC32 + Program Change.
  Se aceptan las propuestas P1–P7 de `docs/20` §5: solo formato DP, `PatchNameList` con el nombre del banco,
  «Instalar en DP…» con confirmación, comprobación al guardar, sin SysEx, deshacer y textos en inglés.
- **Motivo:** uso declarado por el usuario; comportamiento de DP 11.36 (EXP-002, EXP-006); regla 10.
- **Alternativas descartadas:** mantener los formatos ProTools/Cubase/FreeMIDI y los XML Filters (solo hay un destino,
  D-001).
- **Quién:** usuario (respuestas a `docs/20` §7, 2026-10-20) sobre la propuesta de Claude.
- **Estado:** vigente.

## D-004 · 2026-10-19 · Los `.midnam` del usuario son privados

- **Decisión:** los ficheros de `reference/midnam_usuario/` no se versionan ni se publican; para tests en el repo se
  usan copias anonimizadas o ficheros propios, previa consulta. Las capturas versionadas guardan estructura y recuentos,
  no nombres de presets.
- **Motivo:** son trabajo personal del usuario.
- **Quién:** usuario.
- **Estado:** vigente.

## D-003 · 2026-10-19 · DOCTYPE de los ficheros nuevos

- **Decisión:** los `.midnam` que cree la app llevan el DOCTYPE de MIDINameDocument 1.0 con la URL de midi.org
  (validable); los ficheros que se abren conservan el suyo al reescribirlos.
- **Motivo:** el DOCTYPE de CherryPicker (identificador de sistema `""`) no es validable tal cual (EXP-005); DP 11.36
  acepta el de midi.org (EXP-006, nivel A).
- **Alternativas descartadas:** copiar el DOCTYPE de CherryPicker o el de MOTU (DTD 0.7).
- **Quién:** usuario (commit 9cf1545).
- **Estado:** vigente (`MidnamFile.newFileProlog`).

## D-002 · 2026-10-19 · Audición por CoreMIDI, solo Bank Select y Program Change

- **Decisión:** la app podrá enviar Bank Select (CC0/CC32) y Program Change al módulo elegido desde la lista, para
  probar antes de exportar. Nunca SysEx ni volcados.
- **Motivo:** función que el usuario usaba en CherryPicker; los mensajes de selección no cambian la memoria del módulo.
- **Quién:** usuario (T-005).
- **Estado:** vigente; ampliada por D-008 (nota de prueba opcional).

## D-001 · 2026-10-19 · Alcance: app nativa parecida a CherryPicker para DP 11.36

- **Decisión:** programa de destino **Digital Performer 11.36**; editor como **app nativa de macOS parecida a
  CherryPicker** (misma organización y nombres; las mejoras se proponen antes) para crear `.midnam` desde cero y editar
  los existentes sin pérdidas, con bancos agrupados por nombre, bank select configurable por banco, controles con nombre
  y audición (D-002). Tabla de funciones y fases 1–6 en `docs/14_ROADMAP.md`.
- **Motivo:** uso declarado por el usuario (T-005); la app 3.0 no arranca en el Mac actual (EXP-001).
- **Alternativas descartadas (por ahora):** Sibelius, Cubase/FreeMIDI/OMS, Gigastudio y mapas de notas.
- **Quién:** usuario (commit 11ae25b).
- **Estado:** vigente.
