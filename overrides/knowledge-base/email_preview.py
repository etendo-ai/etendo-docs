#!/usr/bin/env python3
"""Genera la vista previa de un email para testers beta.

La versión para enviar enlaza las capturas desde https://help.etendo.ai/.
Muchos visores (entre ellos la vista previa de archivos de Claude) bloquean
las imágenes de otros sitios, así que para revisar el email se crea una copia
con las capturas incrustadas, leídas de docs/es/.

Esa copia NO se envía: Gmail y la mayoría de clientes de correo bloquean
las imágenes incrustadas.

Uso:
    python3 overrides/knowledge-base/email_preview.py <carpeta>/email-beta.html

<carpeta> está fuera del repositorio: el email no se commitea.

Crea email-beta-vista-previa.html junto al original. Sale con código 1 si
alguna imagen de help.etendo.ai no está en docs/es/.
"""
import base64
import mimetypes
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DOCS = REPO / "docs" / "es"
URL = re.compile(r'src="https://help\.etendo\.ai/([^"]+)"')


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    src = Path(sys.argv[1])
    html = src.read_text(encoding="utf-8")
    missing = []

    def embed(match: re.Match) -> str:
        rel = match.group(1)
        local = DOCS / rel
        if not local.is_file():
            missing.append(rel)
            return match.group(0)
        mime = mimetypes.guess_type(local.name)[0] or "image/png"
        data = base64.b64encode(local.read_bytes()).decode()
        return f'src="data:{mime};base64,{data}"'

    out = URL.sub(embed, html)
    out = out.replace("<title>", "<title>[Vista previa] ", 1)
    dst = src.with_name(src.stem + "-vista-previa" + src.suffix)
    dst.write_text(out, encoding="utf-8")
    print(f"Vista previa: {dst}")
    for rel in missing:
        print(f"ERROR: no está en docs/es/: {rel}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
