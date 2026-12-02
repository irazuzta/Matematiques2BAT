r"""Compila les figures TikZ de figures/<tema>/*.tex a SVG a docs/img/<tema>/.

Ús: python figures/compila.py <tema> [nom ...]
Cada .tex només conté el cos (\begin{tikzpicture}...); el preàmbul comú és figures/preambul.tex.
Cal latex (MiKTeX o TeX Live) i dvisvgm.
"""
import subprocess, sys, tempfile, shutil
from pathlib import Path

ARREL = Path(__file__).resolve().parent
tema = sys.argv[1]
noms = sys.argv[2:]
origen = ARREL / tema
desti = ARREL.parent / "docs" / "img" / tema
desti.mkdir(parents=True, exist_ok=True)
preambul = (ARREL / "preambul.tex").read_text(encoding="utf-8")

fitxers = [origen / f"{n}.tex" for n in noms] if noms else sorted(origen.glob("*.tex"))
for tex in fitxers:
    with tempfile.TemporaryDirectory() as tmp:
        doc = Path(tmp) / "fig.tex"
        cos = tex.read_text(encoding="utf-8")
        doc.write_text(preambul + r"\begin{document}" + "\n" + cos + "\n" + r"\end{document}" + "\n", encoding="utf-8")
        r = subprocess.run(["latex", "-interaction=nonstopmode", "-halt-on-error", "fig.tex"], cwd=tmp, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode:
            linies = r.stdout.splitlines()
            errors = [l for i, l in enumerate(linies) if l.startswith("!") or (i and linies[i - 1].startswith("!"))]
            sys.exit(f"Error en compilar {tex.name}:\n" + "\n".join(errors or linies[-15:]))
        subprocess.run(["dvisvgm", "--no-fonts", "--exact-bbox", "-o", "fig.svg", "fig.dvi"], cwd=tmp, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        shutil.copy(Path(tmp) / "fig.svg", desti / f"{tex.stem}.svg")
    print("ok", desti / f"{tex.stem}.svg")
