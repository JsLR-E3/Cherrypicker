#!/bin/sh
# Monta Midnamer.app universal y la comprime para repartirla: build/Midnamer-<VERSION>.zip (T-037).
# Firma ad hoc (sin cuenta de Apple Developer): quien la reciba la abre la primera vez con «Open Anyway» (README).
# El .zip lleva también el código fuente (D-015, GPL-3.0): carpeta «Source code» con lo necesario para compilar la app,
# sacado del commit actual con git archive (solo ficheros versionados: nada de reference/ ni docs/; de captures/, solo
# los ficheros sintéticos que usan los tests de la app, EXP-009/010/011/014, sin capturas de pantalla).
set -eu
cd "$(dirname "$0")/.."
ver="$(cat VERSION)"
fuentes="LICENSE README.md VERSION src tools/empaquetar_app.sh tools/distribuir.sh tools/icono
	captures/exp009 captures/exp010 captures/exp011 captures/exp014 :(exclude)*.png"
# El fuente sale del commit: si hay cambios sin commit, la app no sería la del fuente que se reparte.
# shellcheck disable=SC2086
[ -z "$(git status --porcelain -- $fuentes)" ] || {
	echo "Hay cambios sin commit en el código fuente; hacer commit antes de repartir:" >&2
	# shellcheck disable=SC2086
	git status --short -- $fuentes >&2
	exit 1
}
UNIVERSAL=1 tools/empaquetar_app.sh release >/dev/null
app=build/Midnamer.app
[ "$(lipo -archs "$app/Contents/MacOS/Midnamer")" = "x86_64 arm64" ] || { echo "no es universal" >&2; exit 1; }
codesign --verify --strict "$app"
dist="build/dist/Midnamer-$ver"
rm -rf build/dist
mkdir -p "$dist"
ditto "$app" "$dist/Midnamer.app"
# shellcheck disable=SC2086
git archive --format=tar --prefix="Source code/" HEAD $fuentes | tar -x -C "$dist"
printf 'Midnamer %s, source code from commit %s.\nBuild: tools/empaquetar_app.sh (macOS 13 or later, Swift 5.9 or later, e.g. Xcode Command Line Tools).\n' \
	"$ver" "$(git rev-parse --short HEAD)" > "$dist/Source code/SOURCE.txt"
zip="build/Midnamer-$ver.zip"
rm -f "$zip"
# ditto conserva la firma y los atributos del paquete (zip no).
ditto -c -k --sequesterRsrc --keepParent "$dist" "$zip"
echo "$zip"
