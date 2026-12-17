#!/usr/bin/env python3
"""Comprobaciones deterministas del repositorio y su documentación (sin dependencias externas).

Uso: .claude/scripts/comprobar.py            (desde la raíz del proyecto; también funciona desde otra carpeta)
Errores (salida 1): marcadores {{…}} sin rellenar, enlaces Markdown rotos, IDs duplicados, tarea en «Pendiente de
validación local» y cerrada en el historial, material de terceros versionado, nombres de reference/PRIVADO.txt en
ficheros versionados, posibles secretos. Avisos (salida 0): referencias `….md` que no existen, TAREAS o CLAUDE.md demasiado largos, registros grandes, capturas versionadas grandes, tareas
COMPLETADAS que deberían estar en el historial, estados desconocidos. Rutas y límites: .claude/proyecto.conf.
"""
import glob, os, re, subprocess, sys
from collections import Counter

RAIZ = os.environ.get("CLAUDE_PROJECT_DIR") or os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(RAIZ)
CONF = {"TAREAS": "TAREAS_TEMPORALES_PENDIENTES.md", "DECISIONES": "docs/12_DECISIONES.md",
        "REGISTRO": "docs/13_REGISTRO_DE_EXPERIMENTOS.md", "HISTORIAL": "docs/15_HISTORIAL.md",
        "MAX_TAREAS_K": "10", "MAX_CLAUDE_K": "7", "MAX_REGISTRO_K": "300", "MAX_CAPTURA_MB": "5"}
if os.path.exists(".claude/proyecto.conf"):
    for linea in open(".claude/proyecto.conf", encoding="utf-8"):
        k, igual, v = linea.strip().partition("=")
        if igual and not k.startswith("#") and v:
            CONF[k] = v
TAREAS, HISTORIAL = CONF["TAREAS"], CONF["HISTORIAL"]
ESTADOS = {"PENDIENTE", "EN PROGRESO", "BLOQUEADA", "IMPLEMENTADA", "PENDIENTE-LOCAL", "COMPLETADA"}
MAX_TAREAS = 150
errores, avisos = [], []


def git(*a):
    r = subprocess.run(["git", *a], capture_output=True, text=True)
    return r.stdout.splitlines() if r.returncode == 0 else []


def familia(ruta):
    # Un registro y sus archivos (docs/13_… y docs/13a_…): misma numeración delante del primer «_»
    pre = ruta.split("_")[0]
    return sorted(glob.glob(pre + "*_*.md")) if "_" in ruta else [ruta]


def kilo(clave):
    return int(CONF[clave]) * 1000


def ficheros_md():
    for d, subdirs, fs in os.walk("."):
        subdirs[:] = [s for s in subdirs if s not in (".git", "reference", "incoming", "node_modules", "build", "DerivedData")]
        for f in fs:
            if f.endswith((".md", ".txt")):
                yield os.path.normpath(os.path.join(d, f))


def sin_codigo(texto):
    # Quita bloques ``` y comentarios HTML: lo que hay dentro son ejemplos, no referencias reales.
    texto = re.sub(r"```.*?```", "", texto, flags=re.S)
    return re.sub(r"<!--.*?-->", "", texto, flags=re.S)


PLANTILLA_RUTA = re.compile(r"NNN|AAAA|[0-9]x_|…|<|>|\*|\{")

nombres = {os.path.basename(f) for f in ficheros_md()}
for f in ficheros_md():
    texto = open(f, encoding="utf-8", errors="replace").read()
    for n, linea in enumerate(texto.splitlines(), 1):
        for m in re.findall(r"\{\{[A-Z_]+\}\}", linea):
            errores.append(f"{f}:{n}: marcador sin rellenar {m}")
    util = sin_codigo(texto)
    base = os.path.dirname(f)
    for destino in re.findall(r"\]\(([^)\s]+)\)", util):
        if re.match(r"[a-z]+:", destino) or destino.startswith("#"):
            continue
        ruta = destino.split("#")[0]
        if ruta and not os.path.exists(os.path.join(base, ruta)):
            errores.append(f"{f}: enlace roto ({destino})")
    for ref in set(re.findall(r"`([^`\s]+\.md)`", util)):
        if PLANTILLA_RUTA.search(ref) or ref.startswith("!") or \
                (ref.startswith("docs/remoto/") and not os.path.isdir("docs/remoto")):
            continue  # ejemplo de ruta, patrón de .gitignore («!reference/README.md») o la carpeta del modo paralelo
        cands = [os.path.join(base, ref), ref, os.path.join("docs", ref)]
        if "/" not in ref and ref in nombres:  # nombre sin ruta de un documento que existe en otra carpeta
            continue
        if not any(os.path.exists(c) for c in cands):
            avisos.append(f"{f}: menciona `{ref}`, que no existe")

# TAREAS
if os.path.exists(TAREAS):
    lineas = open(TAREAS, encoding="utf-8").read().splitlines()
    tam = len("\n".join(lineas))
    if len(lineas) > MAX_TAREAS or tam > kilo("MAX_TAREAS_K"):
        avisos.append(f"{TAREAS}: {len(lineas)} líneas y {tam} caracteres (límite {MAX_TAREAS} líneas y "
                      f"{kilo('MAX_TAREAS_K')} caracteres); mover lo cerrado a {HISTORIAL}, acortar líneas y resumir ESTADO")
    ids, validacion, seccion = [], [], ""
    for linea in lineas:
        if linea.startswith("## "):
            seccion = linea
        m = re.match(r"\|\s*(T-\d+)\s*\|", linea)
        if m and "VALIDACIÓN LOCAL" in seccion:
            validacion.append(m.group(1))
        if not m or "## TAREAS" not in seccion:
            continue
        ids.append(m.group(1))
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        estado = celdas[2] if len(celdas) > 2 else ""
        if not any(estado.startswith(e) for e in ESTADOS):
            avisos.append(f"{TAREAS}: {m.group(1)} con estado desconocido «{estado}»")
        if estado.startswith("COMPLETADA"):
            avisos.append(f"{TAREAS}: {m.group(1)} COMPLETADA sigue en la tabla; pasarla a {HISTORIAL}")
    for i, c in Counter(ids).items():
        if c > 1:
            errores.append(f"{TAREAS}: {i} aparece {c} veces en la tabla")
    if os.path.exists(HISTORIAL):
        cerradas = set(re.findall(r"^\|\s*(T-\d+)", open(HISTORIAL, encoding="utf-8").read(), flags=re.M))
        for i in sorted(cerradas & set(ids)):
            avisos.append(f"{i} está a la vez en TAREAS y en el historial")
        # Una tarea cerrada no puede seguir esperando validación local (auditoría de Unitor8, M-1, 2026-12-16)
        for i in sorted(cerradas & set(validacion)):
            errores.append(f"{TAREAS}: {i} está en «Pendiente de validación local» y cerrada en el historial")

# CLAUDE.md: se carga entero en cada sesión (los comentarios HTML no cuentan)
if os.path.exists("CLAUDE.md"):
    tam = len(re.sub(r"<!--.*?-->", "", open("CLAUDE.md", encoding="utf-8").read(), flags=re.S))
    if tam > kilo("MAX_CLAUDE_K"):
        avisos.append(f"CLAUDE.md: {tam} caracteres (> {kilo('MAX_CLAUDE_K')}); pasar el detalle a docs/ y dejar el puntero")

# IDs duplicados en los registros (con sus archivos) y registros grandes
# Un EXP vale también con la numeración de sección delante («# 6. EXP-001 — …», registros antiguos de Unitor8).
for clave, patron in (("REGISTRO", r"^#+ (?:\d+\. )?(EXP-\d+)"), ("DECISIONES", r"^## (D-\d+)")):
    fs = [f for f in familia(CONF[clave]) if os.path.exists(f)]
    texto = "\n".join(sin_codigo(open(f, encoding="utf-8").read()) for f in fs)
    for i, c in Counter(re.findall(patron, texto, flags=re.M)).items():
        if c > 1:
            errores.append(f"{CONF[clave]} (y archivos): {i} definido {c} veces")
    for f in fs:
        if os.path.getsize(f) > kilo("MAX_REGISTRO_K"):
            avisos.append(f"{f}: {os.path.getsize(f) // 1000} KB (> {CONF['MAX_REGISTRO_K']}); consultar solo con "
                          ".claude/scripts/ver.sh ID y plantearse archivar lo antiguo en otro fichero de la misma numeración")

# Git: material de terceros y secretos
versionados = git("ls-files")
for f in versionados:
    if (f.startswith("reference/") and f != "reference/README.md") or f.startswith("incoming/"):
        errores.append(f"versionado por error (material de terceros o bandeja): {f}  → git rm --cached")
for f in versionados:
    if f.startswith("captures/") and os.path.exists(f) and os.path.getsize(f) > int(CONF["MAX_CAPTURA_MB"]) * 1_000_000:
        avisos.append(f"{f}: captura versionada de {os.path.getsize(f) // 1_000_000} MB; ¿hace falta en git?")
# Material privado: nombres (uno por línea) que no pueden aparecer en ficheros versionados
privados = []
if os.path.exists("reference/PRIVADO.txt"):
    for n, linea in enumerate(open("reference/PRIVADO.txt", encoding="utf-8", errors="replace"), 1):
        nombre = linea.strip()
        if len(nombre) >= 3 and not nombre.startswith("#"):
            privados.append((n, nombre.lower()))
SECRETOS = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\bgh[pousr]_[A-Za-z0-9]{30,}|\bsk-ant-[A-Za-z0-9_-]{20,}"
                      r"|\bAKIA[0-9A-Z]{16}\b|\bxox[baprs]-[A-Za-z0-9-]{10,}")
for f in versionados:
    try:
        if os.path.getsize(f) > 2_000_000:
            continue
        for n, linea in enumerate(open(f, encoding="utf-8", errors="ignore"), 1):
            if SECRETOS.search(linea):
                errores.append(f"{f}:{n}: parece contener un secreto (no se muestra)")
            baja = linea.lower()
            for np, nombre in privados:
                if nombre in baja:
                    errores.append(f"{f}:{n}: cita material privado (línea {np} de reference/PRIVADO.txt)")
    except OSError:
        pass

for a in avisos:
    print("AVISO  ", a)
for e in errores:
    print("ERROR  ", e)
print(f"comprobar: {len(errores)} error(es), {len(avisos)} aviso(s)")
sys.exit(1 if errores else 0)
