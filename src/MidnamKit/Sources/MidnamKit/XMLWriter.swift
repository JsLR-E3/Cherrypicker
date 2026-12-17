// Escritor con el formato de CherryPicker 3.0 (CPXMLStrings.plist, EXP-001):
// sangría con tabuladores, `<Elem A="v" >` al abrir con atributos, `<Elem A="v" />` vacío, texto en la misma línea.

public enum XMLWriter {
	public static func write(_ doc: XMLDocumentFile) -> String {
		var out = doc.prolog
		write(doc.root, depth: 0, style: doc.style, into: &out)
		out += doc.epilog
		return out
	}

	static func write(_ e: XMLElement, depth: Int, style: XMLWriteStyle, into out: inout String) {
		let indent = String(repeating: "\t", count: depth)
		var open = "<" + e.name
		for a in e.attributes {
			open += " \(a.name)=\"\(escape(a.value, attribute: true, style: style))\""
		}
		let hasAttributes = !e.attributes.isEmpty
		if e.children.isEmpty {
			out += indent + open + (hasAttributes ? " />" : "/>")
		} else if e.children.allSatisfy({ if case .text = $0 { return true } else { return false } }) {
			out += indent + open + (hasAttributes ? " >" : ">")
			out += escape(e.text, attribute: false, style: style) + "</\(e.name)>"
		} else {
			out += indent + open + (hasAttributes ? " >" : ">")
			for child in e.children {
				out += "\n"
				switch child {
				case .element(let c):
					write(c, depth: depth + 1, style: style, into: &out)
				case .text(let t):
					out += indent + "\t" + escape(t, attribute: false, style: style)
				case .comment(let c):
					out += indent + "\t<!--\(c)-->"
				}
			}
			out += "\n" + indent + "</\(e.name)>"
		}
	}

	/// Escapa `& < > " '` según el estilo. Además (auditoría 2026-12-16, B1): quita los caracteres que XML 1.0 no
	/// admite (controles U+0000–U+001F salvo tab, LF y CR, y U+FFFE/U+FFFF), que harían el fichero ilegible, y en los
	/// atributos escribe tab, LF y CR como referencias numéricas, para que al releer no se conviertan en espacios.
	static func escape(_ s: String, attribute: Bool, style: XMLWriteStyle) -> String {
		guard s.unicodeScalars.contains(where: { "&<>\"'".unicodeScalars.contains($0) || $0.value < 0x20 || $0.value == 0xFFFE || $0.value == 0xFFFF })
		else { return s }
		var r = ""
		r.reserveCapacity(s.utf8.count + 8)
		for sc in s.unicodeScalars {
			switch sc {
			case "&": r += "&amp;"
			case "<": r += "&lt;"
			case ">": r += "&gt;"
			case "\"" where attribute || style.escapeQuoteInText: r += "&quot;"
			case "'" where style.escapeApostrophe: r += "&apos;"
			case "\t", "\n", "\r":
				if attribute { r += "&#\(sc.value);" } else { r.unicodeScalars.append(sc) }
			default:
				if sc.value < 0x20 || sc.value == 0xFFFE || sc.value == 0xFFFF { continue }
				r.unicodeScalars.append(sc)
			}
		}
		return r
	}
}
