#!/usr/bin/env python3
"""Chequeo mecánico de artículos de docs/es.

Hace las comprobaciones que no necesitan criterio, para que Revisor, QA y
Aprobador no gasten tokens en ellas:

- front matter: title, description y al menos 3 tags; sin author ni date
- «Artículos Relacionados»: presente y con 3 enlaces como máximo
- términos de la tabla «Términos a evitar» de la guía (sección 3) y voseo,
  fuera de los nombres de la interfaz en negrita y del código
- nombres de países
- líneas en blanco alrededor de las listas
- imágenes: dentro de assets/, en PNG, con texto alternativo, que existan
- enlaces relativos a .md que no resuelven
- capturas de pantalla completa por debajo de 1280×720 (aviso)

Uso:
    python3 overrides/knowledge-base/check_docs.py [archivos.md ...]

Sin argumentos revisa los .md de docs/ modificados o nuevos según git.
Sale con código 1 si hay errores (los avisos no cuentan).
"""
import re
import subprocess
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    Image = None

ROOT = Path(__file__).resolve().parents[2]
GUIDE = ROOT / "overrides/knowledge-base/guia-de-documentacion.md"

VOSEO = r"\b(tenés|podés|hacé|elegí|querés|sabés|fijate|mirá|andá|poné|decí|vení|tocá|escribí|completá|guardá|buscá|revisá|usá|vos)\b"
PAISES = r"\b(España|Argentina|México|Chile|Colombia|Perú|Uruguay|Paraguay|Venezuela|Ecuador|Bolivia|Guatemala|Cuba|Panamá|Costa Rica|Honduras|Nicaragua|El Salvador|República Dominicana|Puerto Rico|Latinoamérica|Hispanoamérica)\b"

# Formas extra que la tabla escribe en forma base. Clave = texto de la columna «Evitar».
EXTRA_FORMS = {
    "pulsa, clica, cliquea, presiona": ["pulsa", "pulsar", "clica", "cliquea", "presiona", "presionar"],
    "rellenar (un formulario o campo)": ["rellena", "rellenar", "rellenando"],
    "cargar, cargado (un registro)": ["cargar", "cargado", "cargada", "cargados", "cargadas", "carga los", "carga el", "carga la"],
    "ingresar, introducir (datos)": ["ingresa", "ingresas", "ingresar", "ingresando", "introduce", "introduces", "introducir"],
    "editable / no editable": ["editable", "editables"],
    "autocompleta, autocarga, prellenado": ["autocompleta", "autocarga", "prellenado", "precargado"],
    "heredado de": ["heredado", "heredada", "heredados", "heredadas"],
    "asistente (referido a Copilot o a cualquier IA)": [],  # necesita criterio
    "Hacienda (en artículos generales)": ["Hacienda"],
    "NIF, CUIT, RUT (en artículos generales)": ["NIF", "CUIT", "RUT"],
    "vale, guay, coger": ["guay", "coger", "coge"],  # «vale» da demasiados falsos positivos
}


def load_terms():
    """Lee la tabla «Términos a evitar» de la guía: [(regex, evitar, usar)]."""
    text = GUIDE.read_text(encoding="utf-8")
    m = re.search(r"#### Términos a evitar\n(.*?)\n#### ", text, re.S)
    terms = []
    if not m:
        return terms
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or cells[0] in ("Evitar", "---") or set(cells[0]) <= {"-", ":"}:
            continue
        evitar, usar = cells[0], cells[1]
        forms = EXTRA_FORMS.get(evitar)
        if forms is None:
            base = re.sub(r"\(.*?\)", "", evitar).replace("*", "")
            forms = [f.strip() for f in re.split(r"[,/]", base) if f.strip()]
        for f in forms:
            terms.append((re.compile(r"(?<![\w-])" + re.escape(f) + r"(?![\w-])", re.I if f.islower() else 0), evitar, usar))
    return terms


def strip_ui_and_code(line):
    """Quita negritas (nombres de la interfaz), código, URLs y destinos de enlaces."""
    line = re.sub(r"`[^`]*`", "", line)
    line = re.sub(r"\*\*[^*]+\*\*", "", line)
    line = re.sub(r"\]\([^)]*\)", "]", line)
    line = re.sub(r"https?://\S+", "", line)
    line = re.sub(r"<[^>]+>", "", line)
    return line


def changed_files():
    out = subprocess.run(["git", "status", "--porcelain", "--", "docs"], cwd=ROOT, capture_output=True, text=True).stdout
    files = []
    for l in out.splitlines():
        p = l[3:].strip()
        if l.startswith(" D") or l.startswith("D "):
            continue
        path = ROOT / p
        if path.is_dir():
            files += sorted(path.rglob("*.md"))
        elif p.endswith(".md"):
            files.append(path)
    return files


def check(path, terms):
    errors, warns = [], []
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()

    # Front matter
    fm = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not fm:
        errors.append("sin front matter")
        body_start = 0
    else:
        f = fm.group(1)
        body_start = f.count("\n") + 3
        for key in ("title", "description"):
            if not re.search(rf"^{key}:", f, re.M):
                errors.append(f"front matter sin «{key}»")
        tags = re.search(r"^tags:\n((?:\s+- .*\n?)+)", f + "\n", re.M)
        n = len(re.findall(r"^\s+- ", tags.group(1), re.M)) if tags else 0
        if n < 3:
            errors.append(f"front matter con {n} tags (mínimo 3)")
        for key in ("author", "date"):
            if re.search(rf"^{key}:", f, re.M):
                errors.append(f"front matter con «{key}» (lo resuelve git-committers)")
        t = re.search(r"^title:\s*(.+)$", f, re.M)
        if t and len(t.group(1).strip()) > 60:
            warns.append(f"título de {len(t.group(1).strip())} caracteres (máximo ~60)")

    # Artículos relacionados
    is_index = path.name == "index.md"
    rel_m = re.search(r"^## Art[ií]culos [Rr]elacionados\s*\n(.*?)(?=^---|^## |\Z)", text, re.M | re.S)
    if rel_m:
        n = len(re.findall(r"^\s*- \[", rel_m.group(1), re.M))
        if n > 3:
            errors.append(f"«Artículos Relacionados» con {n} enlaces (máximo 3)")
    elif not is_index:
        errors.append("falta «## Artículos Relacionados»")

    # Línea a línea
    in_code = False
    for i, raw in enumerate(lines, 1):
        if raw.strip().startswith(("```", "~~~")):
            in_code = not in_code
            continue
        if in_code or i <= body_start or raw.startswith("Esta obra está bajo la licencia"):
            continue
        clean = strip_ui_and_code(raw)
        for rx, evitar, usar in terms:
            mt = rx.search(clean)
            if mt:
                # Los que dependen del tipo de artículo (fiscal o general) son aviso, no error.
                (warns if "artículos generales" in evitar else errors).append(f"L{i}: «{mt.group(0)}» → {usar}")
        mv = re.search(VOSEO, clean, re.I)
        if mv:
            errors.append(f"L{i}: voseo «{mv.group(0)}»")
        mp = re.search(PAISES, clean)
        if mp:
            warns.append(f"L{i}: nombra un país «{mp.group(0)}» (válido solo si es literal de la interfaz)")

        # Listas: línea de lista justo después de texto que no es lista ni vacía
        if re.match(r"^\s*([-*]|\d+\.) ", raw) and i > 1:
            prev = lines[i - 2]
            if (prev.strip() and not re.match(r"^\s*([-*]|\d+\.) ", prev)
                    and not re.match(r"^\s*(!!!|\?\?\?|===|<figure|</figure>)", prev)
                    and (len(prev) - len(prev.lstrip())) <= (len(raw) - len(raw.lstrip()))
                    and prev.strip() != "---"):
                errors.append(f"L{i}: lista sin línea en blanco antes")

        # Imágenes
        for alt, src in re.findall(r"!\[([^\]]*)\]\(([^)\s]+)", raw):
            if src.startswith("http"):
                continue
            if not alt.strip():
                errors.append(f"L{i}: imagen sin texto alternativo ({src})")
            if not src.startswith("assets/"):
                errors.append(f"L{i}: imagen fuera de assets/ ({src})")
            if not src.lower().endswith(".png"):
                errors.append(f"L{i}: imagen que no es PNG ({src})")
            img = (path.parent / src).resolve()
            if not img.exists():
                errors.append(f"L{i}: imagen que no existe ({src})")
            elif Image is not None:
                w, h = Image.open(img).size
                if w >= 1200 and h < 720:
                    warns.append(f"L{i}: {src} es {w}×{h}: si es de pantalla completa, está recortada (mínimo 1280×720)")

        # Enlaces relativos a .md
        for target in re.findall(r"\]\(([^)\s]+?\.md)(?:#[^)]*)?\)", raw):
            if target.startswith("http"):
                continue
            if not (path.parent / target).resolve().exists():
                errors.append(f"L{i}: enlace roto ({target})")

    # Carpeta homónima
    if not is_index and path.parent.name != path.stem:
        warns.append("el .md no está en una carpeta con su mismo nombre")

    return rel, errors, warns


def main():
    files = [Path(a).resolve() for a in sys.argv[1:]] or changed_files()
    files = [f for f in files if f.suffix == ".md" and "docs" in f.parts]
    if not files:
        print("No hay artículos que revisar.")
        return 0
    if Image is None:
        print("aviso: no está instalado Pillow, así que no se comprueba el tamaño de las capturas.\n"
              "       Instálalo con: pip install -r requirements.txt\n")
    terms = load_terms()
    if not terms:
        print("aviso: no se encontró la tabla «Términos a evitar» en la guía; no se comprueba el léxico.\n")
    total = 0
    for f in files:
        rel, errors, warns = check(f, terms)
        if not errors and not warns:
            print(f"OK  {rel}")
            continue
        print(f"{'ERR' if errors else 'AVI'} {rel}")
        for e in errors:
            print(f"    error: {e}")
        for w in warns:
            print(f"    aviso: {w}")
        total += len(errors)
    print(f"\n{len(files)} archivos, {total} errores")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
