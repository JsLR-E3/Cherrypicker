# 16 — ARQUITECTURA

Midnamer (D-006, D-011) es una app de documentos de AppKit sin procesos en segundo plano: lee y escribe `.midnam`,
envía MIDI solo para la audición (D-002, D-008) y copia ficheros a la carpeta de DP solo cuando el usuario lo pide
(«Install in DP…»). Tres capas, de abajo arriba; cada una solo usa las de debajo.

| Componente | Tipo | Usa | Ficheros y responsabilidad |
|---|---|---|---|
| **MidnamKit** | Biblioteca (paquete Swift `src/MidnamKit/`) | Foundation | Lectura y escritura **sin pérdidas**: `XMLReader` (propio; `XMLParser` no conserva orden de atributos ni prólogo), `XMLTree` (árbol con orden conservado), `XMLWriter` (formato de CherryPicker 3.0, EXP-001) y `Model` (modelo tipado de MIDINameDocument sobre el árbol). Tests: ida y vuelta byte a byte y validación DTD (`RoundTripTests`, `DTDValidationTests`). `midnam-prueba`: genera el fichero de prueba de EXP-006 |
| **CherryPickerCore** | Biblioteca (`src/CherryPickerApp/Sources/CherryPickerCore/`) | MidnamKit | Lógica sin interfaz, toda con tests: bancos (`BankEditing`, `BankRows`, `BankTools`, `BankTree` de D-010), patches (`PatchEditing`, `PatchExport`), `Categories`, `Controllers`, `DeviceEditing`, `NewDevice` (asistente), `Import`, `Transfer` (arrastrar entre documentos), `Audition` (qué mensajes se envían: CC0/CC32, Program Change y nota opcional), `InstallInDP` (ruta de destino, copia de seguridad, `.middev`) y `HelpText` |
| **Midnamer** (app, destino `CherryPicker`) | Ejecutable AppKit (`src/CherryPickerApp/Sources/CherryPicker/`) | CherryPickerCore, MidnamKit, CoreMIDI | Interfaz en código (sin nibs, D-007): `main`, `AppDelegate`, `MainMenu`; `MidnamDocument` (NSDocument, sin autoguardado); ventana de documento con pestañas (`DocumentWindowController` y un controlador por pestaña: Patch Banks, Device, MIDI, Controllers, Categories); `PatchWindowController` (Patch Names, una por banco), hojas (`BankSheets`, `PatchSheets`, `DeviceSheets`, `InstallSheet`), ventanas Finder, Import, Preview, Help y el asistente `SetupWizardController`; `MIDIOut` (cliente CoreMIDI de la audición) |

## Empaquetado y herramientas

- `tools/empaquetar_app.sh` → `build/Midnamer.app` (no versionado; copia el `README.md` como ayuda).
  `tools/distribuir.sh` → universal (arm64 + x86_64) y `build/Midnamer-<VERSION>.zip` con el código fuente
  dentro (carpeta «Source code», D-015), firma ad hoc (D-013).
- `tools/validar_midnam.sh` valida contra la DTD 1.0 sin red (`reference/dtd/`); `tools/capturar_app.sh` y
  `ventanas_app.swift` capturan solo las ventanas de Midnamer; `tools/pdf_a_texto.swift` y `ocr_pdf.swift` leen manuales.

## Lo que toca fuera de la app

- **Ficheros:** solo los que abre o guarda el usuario y, con «Install in DP…», `/Library/Audio/MIDI Devices/MOTU/<fabricante>/`
  (con confirmación y copia del anterior en `~/Library/Application Support/Midnamer/Backups/<fecha>/`).
- **MIDI:** solo al destino que elige el usuario en la pestaña MIDI, y solo los mensajes de `Audition` (regla 4).
- **CPU:** nada corre en segundo plano; la medida de cada cambio está en su EXP (regla 11).
