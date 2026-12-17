# Anexo — Plug-in o bundle que carga otro programa

<!-- Anexo opcional: lo aprendido en los proyectos que entregan un Audio Unit o un bundle para el programa anfitrión
     (FW-1884, ROLAND MKS-50, MIDI FX AU, BCR2000). Lo que aplique se copia al apartado del componente en docs/16. -->

Vale para un plug-in (Audio Unit u otro formato) o un bundle que carga un programa anfitrión (un DAW, el módulo de
superficies de control de un DAW). Se suma a las reglas generales; no las sustituye.

## Instalar

- Con el anfitrión **cerrado**, y lo cierra el usuario (reglas 7 y de «Sesión»): un anfitrión abierto sigue con la
  versión anterior en memoria y la prueba no vale.
- Antes, `make -C tests` sin fallos (regla 14).
- Copiar con `ditto` y después `touch` del bundle instalado y `auval -a` (o abrir el anfitrión), para que macOS
  refresque su caché de componentes: sin eso puede seguir cargando el anterior.
- `tools/install.sh --comprobar`: lo instalado es igual a lo compilado (versión+commit) y no lleva «-dirty».
- Apartado «Instalado» en el EXP (fecha, versión+commit, resultado de `--comprobar`).

## Versión e identificadores

- Si cambia la lista de parámetros (número, orden, rangos), subir `VERSION`: el anfitrión guarda el estado de cada
  proyecto del usuario y podría restaurar valores en los parámetros equivocados.
- Los identificadores (tipo, subtipo, fabricante; o el del bundle) no cambian después de que el usuario los use: el
  anfitrión dejaría de encontrar el plug-in en sus proyectos.

## Validar

- `auval -v <tipo> <subtipo> <fabricante>` tras cada cambio. En `docs/16` se anota cuántos avisos son los esperados
  y por qué: un aviso nuevo es un fallo.
- Una variable de entorno para validar y probar sin MIDI ni aparato (p. ej. `<PREFIJO>_SIN_MIDI=1`): `auval` y las
  pruebas no deben depender de que el aparato esté conectado.

## Registros y CPU

- Registro con niveles y rotación (`docs/16`, «Registros»): un plug-in se carga en muchos procesos y sesiones, y sin
  rotación el fichero crece sin fin.
- La CPU se mide en el proceso anfitrión (y en el del plug-in si corre fuera de él) con `tools/cpu.sh`, antes y después
  del cambio (regla 9).
