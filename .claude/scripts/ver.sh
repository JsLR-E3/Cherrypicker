#!/bin/bash
# Imprime solo la entrada de uno o varios IDs (EXP-NNN, D-NNN, T-NNN, A-NN, S-NN…), sin leer registros enteros:
# la sección que empieza por «## ID» (hasta el siguiente encabezado de su nivel) y las filas de tabla «| ID |».
# Busca en TAREAS (ruta de .claude/proyecto.conf), docs/ y protocol/; ignora los ejemplos en comentarios HTML.
# Uso: .claude/scripts/ver.sh ID [ID…]      p. ej. ver.sh EXP-012 D-3 T-007
# Solo lee. Sale con 1 si algún ID no aparece. Compatible con el bash 3.2 y el awk de macOS y con Linux.

cd "${CLAUDE_PROJECT_DIR:-$(dirname "$0")/../..}" || exit 1
[ $# -gt 0 ] || { echo "Uso: $0 ID [ID…]   (p. ej. EXP-012, D-003, T-007, A-04)" >&2; exit 64; }
conf() { v=$(sed -n "s/^$1=//p" .claude/proyecto.conf 2>/dev/null | tail -1); printf '%s' "${v:-$2}"; }
T=$(conf TAREAS TAREAS_TEMPORALES_PENDIENTES.md)

buscar() {
	{ [ -f "$T" ] && printf '%s\0' "$T"; find docs protocol -name '*.md' -print0 2>/dev/null; } |
	xargs -0 awk -v id="$1" '
		FNR == 1 { nivel = 0; com = 0 }
		{
			linea = $0
			if (com) { if (index(linea, "-->")) com = 0; next }
			if (index(linea, "<!--") && !index(substr(linea, index(linea, "<!--")), "-->")) { com = 1; next }
		}
		/^#+ / {
			n = index($0, " ") - 1
			if (nivel && n <= nivel) nivel = 0
			if (!nivel && match($0, "^#+ +([0-9]+\\. +)?" id "([^0-9A-Za-z]|$)")) { nivel = n; print "== " FILENAME ":" FNR }
		}
		nivel { print; next }
		match($0, "^\\| *" id " *\\|") { print "== " FILENAME ":" FNR; print }
'
}
# Hay resultado si buscar imprime algo (xargs puede partir la lista en varias llamadas a awk)
mostrar() { out=$(buscar "$1"); [ -n "$out" ] && printf '%s\n' "$out"; }

st=0
for id in "$@"; do
	id=$(printf '%s' "$id" | tr '[:lower:]' '[:upper:]')
	if ! mostrar "$id"; then
		# EXP-12 → EXP-012 (los IDs de la plantilla llevan tres cifras)
		pre=${id%-*}; num=${id##*-}
		if [ "$pre" != "$id" ] && [ -n "$num" ] && [ ${#num} -lt 3 ] && [ -z "$(printf '%s' "$num" | tr -d 0-9)" ] &&
			mostrar "$pre-$(printf '%03d' $((10#$num)))"; then :
		else echo "ver.sh: $id no aparece en $T, docs/ ni protocol/" >&2; st=1; fi
	fi
done
exit $st
