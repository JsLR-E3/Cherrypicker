# 3x · Auditoría general (AAAA-MM-DD)

<!-- Plantilla: copiar a docs/3x_AUDITORIA_AAAA-MM-DD.md (el número libre de la serie 30–39). La skill /auditoria la
     sigue con un subagente de solo lectura (revisor-componente) por componente. Método ampliado con lo de MIDI FX AU
     (sus docs/32 y 33) y las cinco auditorías de la FW-1884. -->

Qué ha cambiado desde la anterior. Sin escrituras en el aparato ni en ficheros del usuario y sin cambios de código:
solo lectura, compilación, medidas y comparación con lo instalado.
Commit auditado: `…` · auditoría anterior: `docs/3x_…` (commit `…`) · los IDs siguen su numeración (A-NN).
Gravedad: **Alta** (puede romper algo fuera del proyecto o perder datos), **Media** (falla en un caso real), **Baja**
(caso raro o molestia), **Trivial**; **O** = optimización, **D** = documentación. Estado: CONFIRMADO (visto o
reproducido), PROBABLE (deducido del código, sin reproducir).

## 1. Resumen

## 2. Método

Lo global, en la sesión principal y en serie (comparte el árbol de compilación); lo de cada componente, en su
subagente. Lo que salga de la carpeta del proyecto (lo instalado, `~/Library/Logs`, validadores que cargan lo
instalado) pide permiso al usuario (regla 12). Un paso que no se haga se dice con su motivo: «no aplica», «sin
permiso» o `PENDIENTE-LOCAL` (en la nube).

| Paso | Dónde | Comando y resultado |
|---|---|---|
| 1. **Compilación desde cero** de todos los componentes (limpiar antes); avisos nuevos | principal | |
| 2. **Análisis estático:** `clang --analyze -Xanalyzer -analyzer-output=text … -o /dev/null` (o el del lenguaje) | componente | |
| 3. **Pruebas sin hardware:** `make -C tests` (o el equivalente), sin fallos | principal | |
| 4. **Validadores del sistema** (`auval`, `codesign --verify`, `plutil -lint`…), con los avisos esperados de `docs/16` | componente | |
| 5. **Lo instalado frente a lo compilado:** `tools/install.sh --comprobar` (versión+commit iguales, sin «-dirty»); permisos de ficheros, sockets y preferencias | principal | |
| 6. **Mensajes que escriben fuera:** cada envío al aparato (SysEx, registros, volcados) o escritura en ficheros del usuario y carpetas de otros programas, respaldado (regla 2) y documentado en `protocol/` | componente | |
| 7. **Código cambiado** desde la auditoría anterior (`git diff --stat <commit>..`) | componente | |
| 8. **Documentación desfasada:** comentarios del código, `docs/14`, `docs/16`, `docs/30` y «Compilar y probar» de `CLAUDE.md` | componente y principal | |
| 9. **Registros de `~/Library/Logs`:** tamaño, niveles y rotación (`docs/16`); solo `ls -lh` y las últimas líneas | principal | |
| 10. **CPU** de lo que corre en segundo plano (`tools/cpu.sh`, regla 9) | principal | |
| 11. **Lo abierto en auditorías anteriores:** estado actual de cada ID | componente | |

## 3. Hallazgos

| ID | Gravedad | Estado | Dónde | Qué pasa | Arreglo propuesto |
|---|---|---|---|---|---|

## 4. Plan acordado con el usuario
