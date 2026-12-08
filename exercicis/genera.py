#!/usr/bin/env python3
"""Genera el llistat d'exercicis en PDF d'un tema a partir dels apunts del web.

Els enunciats surten sempre dels fitxers docs/<tema>/practicar/*.md (en l'ordre
de la taula de practicar/index.md), de manera que el PDF no es desincronitza
del web. Les respostes breus de l'apartat «Solucions» surten de
exercicis/md/<n>_<tema>-solucions.md, que s'escriu a mà.

Ús (des de l'arrel del repositori):

    python exercicis/genera.py limits-continuitat          # exercicis/tex/1_limits_continuitat.tex
    python exercicis/genera.py limits-continuitat --pdf    # i exercicis/pdf/1_limits_continuitat-complet.pdf
                                                           # (amb còpia a docs/assets/exercicis/)
"""
import os
import re
import shutil
import subprocess
import sys

ARREL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ARREL, "docs")
EXER = os.path.join(ARREL, "exercicis")
sys.path.insert(0, os.path.join(ARREL, "llibre"))
from llibre import TEMES, _cells, inline  # noqa: E402  (mateixa conversió de text que el llibre)

# Preàmbul de les figures TikZ (sense la classe standalone)
PREAMBUL_FIG = "".join(l for l in open(os.path.join(ARREL, "figures", "preambul.tex"), encoding="utf-8")
                       if not l.startswith("\\documentclass") and "amsmath" not in l)

CAP = r"""%% Document generat per exercicis/genera.py a partir de docs/%(tema)s/practicar/
%% i exercicis/md/%(base)s-solucions.md. No l'editis a mà: torna'l a generar.
\documentclass[13pt,a4paper]{extarticle}
\usepackage{amsmath}
\usepackage{fontspec}
\usepackage{unicode-math}
\setmainfont{Latin Modern Roman}
\setmathfont{Latin Modern Math}
\usepackage[margin=1.8cm]{geometry}
\usepackage{enumitem}
\usepackage{array}
\usepackage{multicol}
\setlength{\columnsep}{1.2em}
\linespread{1.04}
\renewcommand{\arraystretch}{1.28}
\usepackage{newunicodechar}
\newunicodechar{·}{\kern-.13em\textperiodcentered\kern-.13em}
\usepackage{parskip}
\setlength{\parindent}{0pt}
%(fig)s
\begin{document}
\section*{%(titol)s: exercicis i problemes}

\begin{quote}\small Llistat d'exercicis per practicar i consolidar els continguts del tema. Segueix l'ordre dels apunts i, dins de cada bloc, va de menys a més dificultat. Les respostes finals són al final; la resolució pas a pas de cada exercici és al web.\end{quote}

"""

LLISTA = r"\begin{itemize}[leftmargin=0pt,itemsep=3pt,topsep=3pt,parsep=0pt,label={}]"
SEP = "\\vspace{1mm}\\hrule\\vspace{3mm}\n"


def display(math):
    return "\\[\n%s\n\\]" % math.strip()


def cel(c):
    return inline(c.strip())


def enunciat(lines, carpeta):
    """Converteix les línies d'un enunciat (Markdown) a LaTeX."""
    out, para, i = [], [], 0

    def flush():
        if para:
            # « · » separa dades (p. ex. la procedència PAU i la puntuació)
            text = inline(" ".join(p.strip() for p in para))
            out.append(text.replace(" · ", " \\textperiodcentered\\ ") + "\\par")
            para.clear()

    while i < len(lines):
        l, s = lines[i], lines[i].strip()
        if not s:
            flush()
            i += 1
        elif s.startswith("$$"):
            flush()
            body = [s[2:]]
            if not (s.endswith("$$") and len(s) > 4):
                i += 1
                while not lines[i].strip().endswith("$$"):
                    body.append(lines[i])
                    i += 1
                body.append(lines[i].strip()[:-2])
            else:
                body = [s[2:-2]]
            out.append(display("\n".join(b for b in body if b.strip())))
            i += 1
        elif s.startswith("|"):
            flush()
            files = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                files.append(lines[i].strip())
                i += 1
            files = [f for f in files if not re.match(r"^\|\s*:?-", f) and f.replace("|", "").strip()]
            rows = []
            for f in files:
                cells = _cells(f)  # no parteix les fórmules que contenen «|»
                alt = "8pt" if "frac" in f else "2pt"  # les fraccions necessiten més aire
                rows.append(" & ".join(cel(c) for c in cells) + " \\\\[%s]" % alt)
            out.append("\\begin{tabular}{@{}p{.46\\linewidth}p{.46\\linewidth}@{}}\n%s\n\\end{tabular}\\par"
                       % "\n".join(rows))
        elif re.match(r"^- ", s):
            flush()
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:])
                i += 1
            if all(re.match(r"\*\*([a-z]\)|\d+\.\d+\.)\*\*", it) for it in items):
                out.append(LLISTA + "\n" + "\n".join("\\item " + inline(it) for it in items) + "\n\\end{itemize}")
            else:
                out.append("\\begin{itemize}[itemsep=2pt,topsep=3pt]\n"
                           + "\n".join("\\item " + inline(it) for it in items) + "\n\\end{itemize}")
        elif s.startswith("<div"):
            flush()
            while i < len(lines) and not lines[i].strip().startswith("!["):
                i += 1
            m = re.match(r"^!\[.*\]\(([^)\s]+)\)", lines[i].strip())
            svg = os.path.normpath(os.path.join(carpeta, m.group(1)))
            tema = os.path.basename(os.path.dirname(svg))
            tikz = os.path.join(ARREL, "figures", tema, os.path.splitext(os.path.basename(svg))[0] + ".tex")
            out.append("\\begin{center}\n%s\\end{center}" % open(tikz, encoding="utf-8").read())
            while i < len(lines) and "</div>" not in lines[i]:
                i += 1
            i += 1
        else:
            para.append(l)
            i += 1
    flush()
    return "\n\n".join(out)


def caixa(cos):
    return "\\par\\noindent\\begin{minipage}{\\linewidth}\n%s\n\\end{minipage}\\par\\vspace{1.6mm}\n" % cos


def blocs(tema):
    """Fitxers de blocs en l'ordre de la taula de practicar/index.md."""
    index = open(os.path.join(DOCS, tema, "practicar", "index.md"), encoding="utf-8").read()
    return re.findall(r"^\|\s*\[([^\]]+)\]\(([^)]+\.md)\)", index, re.M)


def exercicis(tema):
    parts = []
    for k, (nom, fitxer) in enumerate(blocs(tema), 1):
        path = os.path.join(DOCS, tema, "practicar", fitxer)
        text = open(path, encoding="utf-8").read()
        parts.append("\\section*{%d. %s}\n" % (k, inline(nom)))
        for m in re.finditer(r"^### Exercici (\d+)\n(.*?)(?=^\?\?\? note)", text, re.S | re.M):
            n, cos = m.group(1), m.group(2).strip("\n").split("\n")
            tex = enunciat(cos, os.path.dirname(path))
            parts.append(caixa("\\textbf{%s.} %s" % (n, tex)))
        parts.append(SEP)
    return "\n".join(parts)


def solucions(base):
    md = os.path.join(EXER, "md", base + "-solucions.md")
    out = ["\\section*{Solucions}", "\\small\\begin{multicols}{2}"]
    for l in open(md, encoding="utf-8"):
        l = l.strip()
        if re.match(r"^\*\*Bloc \d+\.\*\*$", l):
            out.append(inline(l) + "\\par")
        elif re.match(r"^\*\*\d+\.\*\*", l):
            # « · » separa apartats: sense el \kern de la ela geminada
            out.append(caixa(inline(l).replace(" · ", " \\textperiodcentered\\ ")).rstrip())
    out.append("\\end{multicols}")
    return "\n".join(out)


def genera(tema):
    num = TEMES[tema]
    base = "%d_%s" % (num, tema.replace("-", "_"))
    titol = re.match(r"^#\s+(.*)$", open(os.path.join(DOCS, tema, "index.md"), encoding="utf-8").readline()).group(1)
    doc = CAP % dict(tema=tema, base=base, titol=titol, fig=PREAMBUL_FIG)
    doc += SEP + "\n" + exercicis(tema) + "\n" + solucions(base) + "\n\\end{document}\n"
    os.makedirs(os.path.join(EXER, "tex"), exist_ok=True)
    tex = os.path.join(EXER, "tex", base + ".tex")
    with open(tex, "w", encoding="utf-8") as f:
        f.write(doc)
    return tex, base


def compila(tex, base):
    carpeta = os.path.dirname(tex)
    for _ in range(2):
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", os.path.basename(tex)],
                           cwd=carpeta, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                           encoding="utf-8", errors="replace")
        if r.returncode != 0:
            sys.stdout.write(r.stdout[-3000:])
            sys.exit("Error en compilar " + base)
    pdf = os.path.join(EXER, "pdf", base + "-complet.pdf")
    os.makedirs(os.path.dirname(pdf), exist_ok=True)
    shutil.copy(os.path.join(carpeta, base + ".pdf"), pdf)
    web = os.path.join(DOCS, "assets", "exercicis")
    os.makedirs(web, exist_ok=True)
    shutil.copy(pdf, os.path.join(web, os.path.basename(pdf)))
    for ext in (".aux", ".log", ".out", ".pdf"):
        p = os.path.join(carpeta, base + ext)
        if os.path.exists(p):
            os.remove(p)
    return pdf


def main(argv):
    temes = [a for a in argv if not a.startswith("--")]
    if not temes:
        sys.exit(__doc__)
    for tema in temes:
        tex, base = genera(tema)
        print("Generat:", os.path.relpath(tex, ARREL))
        if "--pdf" in argv:
            print("PDF:", os.path.relpath(compila(tex, base), ARREL))


if __name__ == "__main__":
    main(sys.argv[1:])
