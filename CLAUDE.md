# CLAUDE.md — Apunts de Matemàtiques II (2n de Batxillerat)

Aquest fitxer és la guia del projecte per a Claude Code. Va a l'**arrel del repositori nou** i descriu com s'ha de muntar, escriure i publicar el lloc d'apunts de 2n de Batxillerat. El projecte és germà de `Matematiques1BAT` (carpeta local `ApuntsBatProva`): **mateixa tecnologia, mateixa estructura, mateixa autoria i mateix estil pedagògic**. Quan dubtis de com es fa una cosa, mira com està feta a `Matematiques1BAT` i fes-ho igual.

Treballa sempre en **català** i tracta en Jordi de tu.

---

## 0. Dades del projecte

| Camp | Valor |
|:--|:--|
| Nom del lloc (`site_name`) | **Matemàtiques II** |
| Curs | 2n de Batxillerat |
| Repositori GitHub | `irazuzta/Matematiques2BAT` (local: `Matematiques_2nBAT`) |
| Web publicat | `https://irazuzta.github.io/Matematiques2BAT/` |
| Branca principal | `main` |
| Autor dels commits | `Jordi <irazuzta@gmail.com>` |
| Projecte de referència | `https://github.com/irazuzta/Matematiques1BAT` (local: `..\ApuntsBatProva`) |
| Apunts d'origen (LaTeX) | `font/`, una subcarpeta per tema; en Jordi els hi va afegint (el primer és límits i continuïtat) |

---

## 1. Tecnologia i estructura

### Eines

- **Zensical** (successor de Material for MkDocs), versió fixada a `requirements.txt`: `zensical==0.1.4` (a 1r encara hi ha la 0.0.54; convé pujar-la també allà).
- **KaTeX** per a les fórmules, **incrustat** a `docs/assets/katex/` (no carregat d'unpkg). Copia la carpeta tal qual de `Matematiques1BAT/docs/assets/katex/`.
- **Python 3.10+** amb entorn virtual a `.venv`.
- **XeLaTeX** (TeX Live, fonts TeX Gyre Pagella, `texlive-lang-spanish` per als patrons de partició del català) per als PDF.
- **Node + Playwright** només si hi ha figures dibuixades amb JavaScript que hagin d'anar al llibre en PDF.

### Estructura de carpetes

```
Matematiques2BAT/
  CLAUDE.md
  README.md
  requirements.txt          # zensical==<versió>
  install.bat / install.sh  # creen .venv i instal·len requirements.txt
  zensical.toml
  .gitignore                # .venv/  site/  .cache/  _to_delete/
  .github/workflows/docs.yml
  font/                     # apunts LaTeX d'origen (no es publiquen)
  docs/
    index.md                # portada: temes, autoria, llicència, ús d'IA
    assets/
      katex/                # KaTeX incrustat
      llibre/               # PDF de teoria per tema (enllaçats des del web)
      exercicis/            # PDF dels llistats d'exercicis
    javascripts/katex.js    # + <tema>-lab.js si hi ha interactius
    stylesheets/extra.css   # + <tema>-lab.css si hi ha interactius
    img/<tema>/             # figures (SVG preferentment)
    <tema>/
      index.md              # Introducció del bloc
      01_<apartat>.md ...   # Teoria, numerada
      NN_nota_historica.md  # Nota històrica (últim apartat)
      llibre.md             # versió contínua per imprimir (només snippets)
      laboratori.md         # opcional: interactius
      practicar/
        index.md            # taula de blocs i rangs d'exercicis + PDF
        01_<bloc>.md ...    # exercicis amb solució plegada
        NN_pau.md           # «Exercicis inspirats en les PAU»
  exercicis/
    md/  tex/  pdf/         # fonts i PDF dels llistats (<n>_<tema>.tex, <n>_<tema>-complet.pdf)
  llibre/
    llibre.py               # Markdown de docs/ -> LaTeX -> PDF (llibre de teoria)
    figures.js              # captura de figures JS per al llibre (opcional)
    estil/apunts.sty        # estil dels llibres (+ cc-by-nc-sa.pdf)
    tex/<tema>/  fig/<tema>/  pdf/
  PAU/
    Enunciats/  Solucions/  # exàmens PAU de Matemàtiques II (material de consulta)
```

Noms de fitxer: minúscules, sense accents, paraules separades per `_`, prefix numèric de dues xifres (`01_`, `02_`…). Carpetes de tema amb guionet (`nombres-reals`, `geometria-espai`).

### Temes

L'ordre i la divisió exactes surten dels apunts LaTeX de `font/`. Decidit fins ara:

1. `limits-continuitat` — Límits i continuïtat (**tema 1 oficial**, font: `font/20260818_BATX2_Limits_continuitat/`)
2. `derivades` — Derivades i aplicacions (font: `font/20261004_BATX2_Aplicacions_de_la_derivada/`)
3. `integrals` — Primitives i integrals (font: `font/20261110_BATX2_Primitives_i_Integrals/`)
4. `matrius-determinants` — Matrius i determinants (font: `font/20261210_BATX2_Matrius_i_determinants/`)

La resta s'anirà numerant a mesura que en Jordi deixi els `.tex` a `font/`. Proposta orientativa: derivades i aplicacions, integrals, matrius, determinants, sistemes, geometria de l'espai i, si cal, probabilitat.

Esquema aprovat del tema 1 (teoria): `01_funcions` (repàs), `02_concepte_limit`, `03_operacions_limits`, `04_calcul_limits`, `05_asimptotes`, `06_continuitat`, `07_teorema_bolzano`, `08_valors_intermedis_weierstrass` (apartat extra), `09_nota_historica`. Practicar: funcions, concepte de límit, càlcul de límits, asímptotes, continuïtat, Bolzano, problemes, PAU.

Exercicis del tema 1 (decidit): les activitats surten de les «Activitats de consolidació» de cada `.tex` i de `Activitats_finals.tex`. De la «Miscel·lània» de límits només s'agafen els apartats que no repeteixen exercicis anteriors. L'activitat «$\frac{e^x-1}{x}$ en $x=0$» es guarda per al tema de derivades (L'Hôpital). El bloc PAU s'espera fins que hi hagi exàmens a `PAU/`. De l'activitat de lectura de gràfiques es treu la funció $h(x)$ oscil·lant (discontinuïtat de 2a espècie) i es deixen $f$ i $g$.

Esquema aprovat del tema 2 (teoria): `01_concepte_derivada` (definició, interpretacions, derivades laterals, derivabilitat i continuïtat, funcions a trossos: a la font és als «Requisits previs» de l'estudi general), `02_calcul_derivades`, `03_recta_tangent` (tangent, normal, paral·lela, aproximació lineal), `04_monotonia_extrems`, `05_curvatura_inflexio`, `06_estudi_complet`, `07_optimitzacio`, `08_regla_lhopital` (**apartat extra, al final**: no és a la font), `09_nota_historica`. El límit $x\ln x$ de l'exemple logarítmic de l'estudi complet es dona amb una referència endavant a L'Hôpital, i es resol com a exemple a l'apartat 8. Convenció de curvatura de la font: **còncava** $\smile$ ($f''>0$) i **convexa** $\frown$ ($f''<0$), sempre amb el símbol al costat. Practicar: càlcul de derivades, recta tangent, derivabilitat, monotonia i extrems, curvatura, estudi de funcions, optimització, L'Hôpital, PAU. Els «Exercicis de selectivitat» de la font són fragments o variacions: van als blocs normals; el bloc PAU es fa des de `PAU/`.

Esquema aprovat del tema 3 (teoria): `01_primitives` (els dos problemes, integral indefinida, família $F+C$, linealitat, taula d'immediates), `02_quasi_immediates` (cadena inversa, canvi de variable), `03_integral_definida` (sumes de Riemann, àrea amb signe, «per què la primitiva dona l'àrea», teorema fonamental, Barrow), `04_calcul_arees` (àrea geomètrica, entre dues corbes), `05_aplicacio_treball` (treball, llei de Hooke: de la introducció i l'annex), `06_integracio_parts` i `07_integrals_racionals` (**apartats extra, al final**: no són a la font ni a les PAU 2021–2026; racionals amb denominador de grau ≤ 2 i arrels reals, simples o dobles, i divisió prèvia si cal), `08_nota_historica`. Practicar: primitives immediates, quasi immediates i canvi de variable, integral definida, àrees, problemes, per parts i racionals, PAU.

Esquema aprovat del tema 4 (teoria): `01_matrius` (definició, dimensió, igualtat, tipus), `02_operacions` (suma, escalar, producte, no commutativitat, propietats), `03_potencies` (a la font és l'annex A, però surt a les PAU: inducció, diagonals, cícliques, idempotents, nilpotents), `04_determinants` (ordre 2, Sarrus, propietats), `05_matriu_inversa` (definició, $|A|\neq0$, sistema, adjunts, fórmula $2\times2$, propietats), `06_equacions_matricials` (a la font només hi ha exercicis; és el tipus de qüestió PAU més freqüent), `07_rang` (per menors, orlant; sense Gauss), `08_determinants_ordre_n` (**apartat extra, al final**: annex B, Laplace i Gauss), `09_nota_historica`. Notació: $\operatorname{rang}(A)$, $\operatorname{Adj}(A)$ (matriu d'adjunts, sense transposar) i $A^{-1}=\frac{1}{|A|}(\operatorname{Adj}(A))^t$. Practicar: matrius i operacions, potències, determinants, inversa, equacions matricials, rang, determinants d'ordre $n$, PAU. Els apartats PAU que demanen discutir o resoldre sistemes (p. ex. $AX=0$ amb $A$ singular) es guarden per al tema de sistemes.

El número de tema (1, 2, 3…) segueix l'ordre del menú i s'usa als noms dels PDF (`3_sistemes.pdf`) i al diccionari `TEMES` de `llibre/llibre.py`.

---

## 2. Configuració (copiar de 1r, no reinventar)

### `zensical.toml`

Copia el de `Matematiques1BAT` i canvia **només**:

- `site_name`, `site_url = "https://irazuzta.github.io/Matematiques2BAT/"` (al de 1r encara hi ha `example.com`; aquí posa-hi la bona des del principi) i, si cal, `site_author = "Jordi Irazuzta i Ignasi Irazuzta"`.
- `nav`: un bloc per tema amb aquesta forma exacta:

```toml
{ "Sistemes d'equacions lineals" = [
  { "Introducció" = "sistemes/index.md" },
  { "Teoria" = [{ "Títol de l'apartat" = "sistemes/01_xxx.md" }, ..., { "Nota històrica" = "sistemes/NN_nota_historica.md" }] },
  { "Per practicar" = ["sistemes/practicar/index.md", { "Bloc" = "sistemes/practicar/01_xxx.md" }, ..., { "Exercicis inspirats en les PAU" = "sistemes/practicar/NN_pau.md" }] },
  { "Laboratori" = [{ "Laboratori de ..." = "sistemes/laboratori.md" }] },   # només si n'hi ha
] },
```

- `extra_javascript` / `extra_css`: KaTeX local primer (`assets/katex/katex.min.js`, `assets/katex/contrib/auto-render.min.js`, `assets/katex/katex.min.css`), després `javascripts/katex.js` i `stylesheets/extra.css`, i al final els fitxers dels laboratoris que hi hagi.

Tota la resta s'hereta igual: `language = "ca"`, les mateixes `features` (pestanyes, `navigation.indexes`, `navigation.path`, instant + prefetch, `navigation.top`, `navigation.tracking`, `navigation.footer`, cerca amb ressaltat, codi, notes al peu…), icona `lucide/sigma` (es va provar la integral i en Jordi va preferir mantenir el sumatori), les tres paletes (automàtic / clar `default` / fosc `slate`) i totes les `markdown_extensions` (amb `pymdownx.arithmatex generic = true`, `pymdownx.snippets` amb `base_path = ["docs"]` i `check_paths = true`, `pymdownx.details`, `pymdownx.tabbed`, `md_in_html`, `attr_list`, `toc permalink`…).

**Avís:** el TOML fa servir taules en línia repartides en diverses línies amb coma final. Zensical ho accepta, `tomllib` no. No diguis que el fitxer és invàlid per culpa de `tomllib`; la prova bona és `zensical build`.

### `docs/javascripts/katex.js` i `docs/stylesheets/extra.css`

Copia'ls de 1r. `katex.js` es subscriu a `document$` amb els delimitadors `$$`, `$`, `\(…\)`, `\[…\]`. `extra.css` conté: mida de lletra heretada dins de les admonitions, el bloc `@media print` dels llibrets, les classes `only-print` / `no-print` i l'ajust de fórmules i taules per a mòbil. Elimina'n només el que sigui exclusiu de 1r (p. ex. la divisió llarga de polinomis).

### `.github/workflows/docs.yml`

Copia'l tal qual de 1r: dues feines, `build` (configure-pages, checkout, setup-python, `pip install zensical`, `zensical build --clean`, upload-pages-artifact amb `path: site`) i `deploy` (`needs: build`, deploy-pages), activat per push a `main`/`master` i per `workflow_dispatch`, permisos `contents: read`, `pages: write`, `id-token: write`. La separació en dues feines és necessària (evita l'error «No artifacts named github-pages»). Millora recomanada: instal·lar amb `pip install -r requirements.txt` perquè el núvol faci servir la mateixa versió que en local.

### `README.md`, `install.bat`, `install.sh`

Copia'ls de 1r i canvia el títol a «Apunts de Batxillerat — Matemàtiques II». Missatges en català.

---

## 3. Git, GitHub i GitHub Pages

Posada en marxa (una sola vegada):

```bash
git init -b main
git config user.name "Jordi"
git config user.email "irazuzta@gmail.com"
git add . && git commit -m "Esquelet del lloc d'apunts de Matemàtiques II"
gh repo create irazuzta/Matematiques2BAT --public --source . --remote origin --push
gh api -X POST repos/irazuzta/Matematiques2BAT/pages -f build_type=workflow   # Pages des de GitHub Actions
```

Després del primer push, comprova que el workflow acaba bé (`gh run watch`) i que el web respon a la URL de la secció 0.

Normes de treball amb git:

- Commits petits i per unitats de sentit (un apartat, un bloc d'exercicis, un laboratori).
- Missatge **en català, en imperatiu, sense punt final**, primera lletra majúscula, ≤ 72 caràcters, com a 1r: «Afegeix el teorema de Rouché–Frobenius», «Corregeix el signe de l'exemple 3 de determinants», «Llibre en LaTeX del tema 2 i enllaç des del web». Si cal, un cos breu explicant el perquè.
- **No facis `git push` sense que en Jordi ho demani** o ho hagi aprovat en aquella sessió. No reescriguis l'historial publicat (res de `push --force`).
- No pugis `.venv/`, `site/`, `.cache/` ni fitxers auxiliars de LaTeX (`*.aux`, `*.log`, `*.toc`, `*.out`).

---

## 4. Portada (`docs/index.md`)

Mateixa estructura i textos que a 1r, adaptats a 2n:

1. `# Matemàtiques II` i benvinguda: «Benvinguts al recull d'apunts de Matemàtiques II de Batxillerat.» + un paràgraf sobre què hi ha.
2. `## Temes disponibles`: un enllaç per tema amb un guió llarg i la llista de continguts en minúscula, acabada en punt.
3. `## Autoria` — **idèntica**: «Aquests apunts han estat elaborats per **Jordi Irazuzta** ([jordi.irazuzta@inselspallaresos.cat](mailto:jordi.irazuzta@inselspallaresos.cat)) i **Ignasi Irazuzta** ([iirazuzta@insdespuig.cat](mailto:iirazuzta@insdespuig.cat)).»
4. `## Llicència` — CC BY-NC-SA 4.0, amb la imatge `88x31` i el mateix text que a 1r (enllaç a `deed.ca`).
5. `## Ús d'intel·ligència artificial` — mateixa redacció que a 1r (IA per a fórmules LaTeX, gràfics i diagrames, adaptació a Markdown; solucions pas a pas generades amb Claude i verificades amb programari de càlcul simbòlic; laboratoris programats amb Claude). Ajusta les eines esmentades a les que realment s'hagin fet servir en aquest projecte i pregunta-ho a en Jordi.

---

## 5. Del LaTeX d'origen al Markdown

Els apunts de `font/` són **material d'en Jordi**: el contingut matemàtic (definicions, teoremes, exemples, ordre) es respecta, però **es reescriu** seguint l'estil d'aquest projecte (secció 6). No és una conversió mecànica tipus pandoc.

**Què no es passa al web:** les notes al marge (`\notaLateral`) i les ampliacions o annexos que vagin més enllà del currículum de 2n de Batxillerat (p. ex. el criteri de l'entrepà, les discontinuïtats de 2a espècie, la definició ε–δ). Ens mantenim en contingut de 2n BAT. Si una nota al marge conté una idea necessària per entendre el text, s'integra al paràgraf, no com a quadre a part. Els continguts propis de 2n que a la font són en un annex (p. ex. el conjugat i la indeterminació $1^\infty$) sí que van al cos de l'apartat que toca. Quan un tema necessiti un resultat més teòric però curricular (p. ex. Weierstrass i valors intermedis), va com a **apartat extra** al final de la teoria, abans de la nota històrica.

**Compatibilitat amb 1r:** l'estil, l'estructura dels fitxers i la manera de presentar (admonitions, exemples numerats, taules resum, solucions plegades) han de ser els de `Matematiques1BAT`. Abans d'escriure un apartat, mira'n un de semblant a 1r.

Procediment, **tema a tema** i **apartat a apartat**:

1. Llegeix tot el tema a `font/` i proposa a en Jordi l'esquema: apartats (fitxers `NN_*.md`), títols per al `nav` i què va a teoria, a exercicis o a la nota històrica. Espera el vistiplau.
2. Escriu un apartat, verifica'l (secció 8) i fes commit. Passa al següent.
3. Quan el tema estigui complet: `index.md`, `llibre.md`, `practicar/`, nota històrica, entrada a la portada i al `nav`.

Correspondència d'entorns LaTeX → admonitions:

| LaTeX d'origen | Markdown |
|:--|:--|
| `definition`, `definicio` | `!!! abstract "Definició: <nom>"` |
| `theorem`, `proposition`, `property`, `corollary` | `!!! tip "<Nom del teorema>"` o `!!! tip "Propietat: <nom>"` |
| `proof` | `??? note "Demostració"` (plegada) |
| `example` | `!!! example "**Exemple N:** <què s'hi fa>"` |
| `remark`, `note` | `!!! note "<títol curt>"` |
| avís d'error freqüent | `!!! warning "Compte: <l'error>"` |
| notació nova | `!!! info "Notació: <nom>"` (o `note`, però coherent dins del fitxer) |
| `exercise` | va a `practicar/`, no a la teoria |
| `tikzpicture` | figura SVG a `docs/img/<tema>/` (compilar amb `standalone` + `dvisvgm`/`pdf2svg`), o figura JS si ha de ser interactiva |
| `\begin{align}`, `eqnarray` | `$$\begin{aligned}…\end{aligned}$$` (o `gathered`) |
| `\label`/`\ref`, `\cite` | treure; referenciar amb enllaç Markdown relatiu |

Macros pròpies del LaTeX d'origen: substitueix-les per la seva expansió (KaTeX no les coneix) o, si són moltes i útils, defineix-les a `katex.js` amb l'opció `macros`.

---

## 6. Estil dels apunts (l'important)

### 6.1 To i redacció

- Català estàndard, registre **proper però no col·loquial**. S'adreça a l'alumne **de tu** («ja coneixes de l'ESO», «comprova-ho»), en primera persona del plural per al raonament compartit («Tracem l'altura…», «Ara farem…»).
- Evita expressions col·loquials lligades al cos: «a ull», «d'una ullada», «al carrer» (→ «col·loquialment»). «A mà» només com a contrari de «amb calculadora».
- Estil **lleuger però amb forma**: concís i rigorós. Si una frase repeteix el que dirà el quadre que ve tot seguit, escurça-la.
- Destaca en **negreta** els conceptes clau la primera vegada que apareixen. Cursiva per a mots estrangers o termes històrics.
- Cometes baixes «…». Guió llarg «—» a les llistes d'enllaços.
- Apostrofació davant de lletres en mode matemàtic segons el **so del nom de la lletra**: «d'$A$», «l'$x$», però «de $B$», «la $P$».

### 6.2 Flux pedagògic

- **Motivar abans de formalitzar**: cada apartat comença amb un paràgraf que connecta amb el que ja se sap («A l'apartat anterior hem…», «Ja coneixes de l'ESO…») i planteja per què cal el concepte nou; després ve la definició o el teorema formal.
- Introdueix els conceptes **en l'ordre en què es necessiten**. Cap exemple que depengui d'una cosa encara no explicada; si un exemple respon una pregunta motivadora, ha de resoldre **exactament** aquella pregunta.
- Després d'un teorema: per a què serveix, **quan** es fa servir (sovint amb una taula *Dades → Incògnita*) i exemples graduats.
- Interpretar resultats: comprovar si són raonables («L'angle més gran és l'oposat al costat més llarg, com havia de ser»).
- Taules de decisió del tipus «Quin mètode faig servir?» quan hi ha diversos camins.
- Molts apartats acaben amb `## Taula resum` (consulta ràpida) i amb una frase pont cap al següent apartat o un enllaç a un altre tema.
- Les demostracions van **plegades** (`??? note "Demostració"`): hi són, però no tallen el fil.
- Cada tema acaba amb una **Nota històrica** en prosa (5–8 paràgrafs, personatges en negreta, alguna anècdota en un `!!! note`) que arribi fins a una aplicació actual.

### 6.3 Ús de les admonitions (freqüències reals a 1r)

`??? note "Mostra la solució"` (≈300, exercicis) · `!!! example` (≈190) · `!!! note` (≈75) · `!!! tip` (≈65) · `!!! abstract` (≈50) · `!!! warning` (≈10) · `!!! info` (poques).

- Títols: `"Definició: …"`, `"Propietat: …"` o el nom del teorema, `"**Exemple N:** …"` (numerats dins de cada fitxer; descripció en minúscula, p. ex. «**Exemple 4:** dos costats i l'angle que formen»), `"Compte: …"`.
- Dins d'un mateix fitxer, el mateix tipus per al mateix propòsit.
- Dins dels exemples: enunciat en una línia, passos amb vinyetes `*` o fórmules destacades, i una frase de conclusió en negreta si cal («Hi ha **dos triangles** que compleixen les dades»).

### 6.4 Convencions de fórmules (KaTeX)

- Coma decimal amb `{,}`: `3{,}14`, `\approx 13{,}00`. Resultats aproximats amb **dues xifres decimals** i `\approx`.
- Unitats amb `\ \text{cm}` dins de fórmules.
- `\dfrac` en línia i a les taules; `\frac` en mode display.
- `\Rightarrow`, `\Longrightarrow`, `\Leftrightarrow` (mai `\implies` ni `\iff`).
- `\left( … \right)` quan hi ha fraccions, exponents o arrels a dins.
- **Mòbil primer**: cap fórmula destacada ha de fer scroll horitzontal. Talla les expressions llargues amb `\begin{aligned}` o `\begin{gathered}` i `\\[5pt]`/`\\[6pt]` entre línies. Compte amb matrius grans i sistemes: prova-les a amplada de mòbil.
- KaTeX **no** suporta `@{…}` a `\begin{array}`; fes servir `{rcl}`, `{cc|c}`, etc. Per a matrius: `pmatrix`, `vmatrix` (determinants), `array` amb `|` per a la matriu ampliada.
- Cap `\label`, `\eqref`, `\newcommand` dins del Markdown.
- Cap fórmula als títols de secció (`##`): la taula de continguts lateral les perd.
- Taules de signes (monotonia, curvatura): una fila per interval, `| Interval | Signe de $f'$ | $f$ |`. Taula resum de l'estudi complet: `| $x$ | $f'$ | $f''$ | $f$ |`, amb una fila per interval i per punt notable. Mai els intervals en columnes: no caben al mòbil.

### 6.5 Figures i interactius

- Figures estàtiques en SVG a `docs/img/<tema>/` amb nom descriptiu (`pla_tres_punts.svg`). Coherents amb el tema clar i el fosc.
- **Com es fan:** la font TikZ/pgfplots va a `figures/<tema>/<nom>.tex` (només el `tikzpicture`); el preàmbul comú, amb els colors `blau`/`vermell`, l'estil `eixos`, les macros `\forat` i `\punt` i les biblioteques `fillbetween` (àrees entre corbes) i `patterns` (zones ratllades o puntejades), és a `figures/preambul.tex`. `python figures/compila.py <tema> [nom]` les compila amb `latex` + `dvisvgm --no-fonts` a `docs/img/<tema>/`. Al Markdown: `<div class="figura" markdown="1">![text alternatiu](../img/<tema>/<nom>.svg)</div>`. En el tema fosc, `extra.css` posa les SVG sobre una targeta blanca.
- Interactius (com `trig-lab.js`, `sistemes-lab.js` a 1r): un `<div class="<tema>-fig" data-…="…" markdown="1"></div>` al Markdown, la lògica a `docs/javascripts/<tema>-lab.js` i l'estil a `docs/stylesheets/<tema>-lab.css`. Han de tenir un **mode `?print=1`** (estat fix, sense controls) per al llibre en PDF.
- Text que només té sentit al web («Mou el punt…») dins de `<div class="no-print" markdown="1">`; la versió per al paper dins de `<div class="only-print" markdown="1">`.
- Candidats naturals a 2n: discussió gràfica de sistemes 3×3 (posició de tres plans), rectes i plans a l'espai, recta tangent, àrea sota una corba (sumes de Riemann).
- Els **laboratoris** són pàgines pròpies (`laboratori.md`) que comencen explicant el concepte amb exemples i després ofereixen l'eina.

### 6.6 Pàgines d'introducció (`<tema>/index.md`)

1. `# <Tema>`
2. Dos paràgrafs: què és i per què interessa (amb aplicacions), i el recorregut del tema amb els conceptes en **negreta**.
3. `**Apunts en PDF:** [descarrega la teoria de tot el tema en format de llibre](../assets/llibre/<n>_<tema>.pdf).` (quan existeixi)
4. `## Apartats`: `- [Títol](01_x.md) — continguts en minúscula, separats per comes.`
5. `## Per practicar`: `- [Exercicis i problemes](practicar/index.md) — relació d'exercicis de tot el bloc, ordenada com els apartats i de menys a més dificultat. Cada exercici té la solució pas a pas plegada.`

### 6.7 Exercicis («Per practicar»)

- `practicar/index.md`: `# Per practicar`, paràgraf d'instruccions, enllaç al PDF (`[Descarrega el llistat en PDF, amb solucions](../../assets/exercicis/<n>_<tema>-complet.pdf)`) i taula `| Bloc | Exercicis |` amb els rangs (`1–7`, `8–16`…).
- Cada fitxer de bloc: `# <Bloc>`, línia «Exercicis 26–33. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.», convencions comunes en un `>` si cal.
- Cada exercici: `### Exercici N` (**numeració contínua a tot el tema**), enunciat amb la idea clau en negreta, apartats com a llista `- **a)** …`, i solució dins de `??? note "Mostra la solució"` amb el mateix nivell de detall que els exemples de teoria i comentaris breus del perquè de cada pas.
- Ordenats com la teoria i **de menys a més dificultat**. L'últim bloc del tema: `Problemes` (en context) i `Exercicis inspirats en les PAU` (a 2n, aquest bloc té molt pes: fes servir `PAU/` com a referència de nivell i format, sense copiar enunciats literalment si no s'indica la procedència).
- Bloc PAU (decidit): només **apartats sencers o exercicis sencers** de les PAU, copiats literalment i amb la procedència i la puntuació en una línia en cursiva sota el títol: `*PAU 2024, juny, sèrie 5, qüestió 1a* · [0,75 punts]`. Fins al 2024 les PAU parlen de «qüestió 1a» i des del 2025 d'«exercici 1a» o «exercici 1.1»: es respecta el nom de cada convocatòria. Si s'agafen diversos apartats, es diu a la línia (`qüestions 1a i 1b` · `[0,75 punts + 0,75 punts]`), i en un exercici sencer la puntuació de cada apartat va al final del seu enunciat. Trobar $f$ a partir de $f'$ és una primitiva: va al tema d'integrals. Si un apartat necessita eines d'un tema posterior (derivades, integrals, L'Hôpital per comparar $\ln x$ amb $x$…), es guarda per a aquell tema. Els PDF de `PAU/Enunciats/` i `PAU/Solucions/` són només en local (`.gitignore`): al repositori només hi ha `PAU/README.md`. Per llegir-los: `pdftotext -layout`; les fórmules sovint són imatges, i cal mirar-les amb `pdftoppm`.
- PDF del llistat: `exercicis/tex/<n>_<tema>.tex` (XeLaTeX, `extarticle` 13pt, Latin Modern, cada exercici en un `minipage` perquè no es parteixi, apartats curts en graella de dues columnes) → `exercicis/pdf/` i còpia a `docs/assets/exercicis/`. Copia l'estructura del `.tex` de 1r.
- A 2n el `.tex` **no s'escriu a mà**: `python exercicis/genera.py <tema> --pdf` treu els enunciats de `docs/<tema>/practicar/*.md` (en l'ordre de la taula de `practicar/index.md`, amb les figures des de la font TikZ) i les respostes breus d'`exercicis/md/<n>_<tema>-solucions.md`, que sí que s'escriu a mà (format de 1r: `**Bloc N.**` i `**k.** a) … · b) …`). Si canvies un enunciat al web, torna a generar el PDF; si canvies un resultat, actualitza també el fitxer de solucions.

### 6.8 Llibre en PDF de la teoria

- `docs/<tema>/llibre.md`: frontmatter `search: exclude: true`, un comentari HTML que expliqui què és, i només inclusions `--8<-- "<tema>/NN_x.md"` en ordre (introducció inclosa).
- `llibre/llibre.py` + `llibre/estil/apunts.sty`: copia'ls de 1r i adapta `TEMES`, `WEB` (URL de la secció 0), `CURS = "2n de Batxillerat"` i el títol a l'`.sty`. Ús: `python3 llibre/llibre.py <tema> --pdf` → `llibre/pdf/<n>_<tema>.pdf` i còpia a `docs/assets/llibre/`.
- Figures: per a cada SVG que tingui font a `figures/<tema>/<nom>.tex`, `llibre.py` fa `\input` de la font TikZ (mateixa lletra que el text); per això `apunts.sty` repeteix els colors, l'estil `eixos` i les macros de `figures/preambul.tex`. Si canvies el preàmbul, canvia també l'`.sty`. L'estil `eixos` porta `clip mode=individual` perquè les etiquetes no es retallin.
- L'enllaç «Apunts en PDF» de `<tema>/index.md` va dins de `<div class="no-print" markdown="1">`, perquè no surti al llibre.
- MiKTeX: si una compilació es queda encallada, és que vol instal·lar un paquet. Prova `xelatex -disable-installer` per veure quin fitxer falta i instal·la'l amb `miktex packages install <paquet>` (amb el vistiplau d'en Jordi).
- Objectiu de mida: ~50 pàgines per tema. Els interactius hi surten com a figura fixa amb un codi QR cap a l'apartat del web.

---

## 7. Ordres habituals

```bash
./install.sh                         # o install.bat a Windows
.venv/bin/zensical serve             # Windows: .venv\Scripts\zensical serve  -> http://127.0.0.1:8000
.venv/bin/zensical build --clean     # construcció completa (ha d'acabar sense avisos de fitxers no trobats)
python3 llibre/llibre.py <tema> --pdf
node llibre/figures.js <tema>        # només si el tema té figures JS (abans, zensical build)
python figures/compila.py <tema>     # figures TikZ -> SVG a docs/img/<tema>/
cd exercicis/tex && xelatex <n>_<tema>.tex
```

---

## 8. Verificació (abans de dir que una cosa està feta)

- **Càlculs**: comprova numèricament i simbòlicament **tots** els resultats d'exemples i solucions executant-los (Python + SymPy/NumPy): determinants, rangs, inverses, solucions de sistemes, discussions amb paràmetre (prova valors concrets a cada cas), distàncies i angles, límits, derivades, primitives (derivant-les) i àrees. No donis res per bo «a ull».
- **Fórmules**: claus, `\left`/`\right` i `\begin`/`\end` aparellats; cap `\implies`, `\iff`, `@{`, `\label`; decimals amb `{,}`.
- **Navegació**: tot fitxer nou és al `nav`, sense salts ni duplicats a la numeració de fitxers ni d'exercicis; els rangs de `practicar/index.md` quadren.
- **Construcció**: `zensical build --clean` sense errors ni enllaços trencats.
- **Visual**: si hi ha navegador disponible, mira la pàgina a amplada d'escriptori i de mòbil (≈ 380 px), en tema clar i fosc.
- **Català**: ortografia, apostrofació davant de lletres, puntuació amb fórmules.

Si alguna part no s'ha pogut verificar, digues quina i per què.

---

## 9. Com treballar amb en Jordi

- Pregunta quan una cosa sigui ambigua (sobretot l'organització del temari), però **no preguntis el que pots comprovar** mirant els fitxers o el projecte de 1r.
- Si et demana una cosa que creus que és un error, digues-ho abans de fer-la. Si t'equivoques, explica exactament en què.
- Proposa l'esquema d'un tema abans d'escriure'l; escriu-lo apartat a apartat.
- Quan acabis una tasca: resum breu del que ha canviat i quin és el següent pas. Res de llistes llargues del procés.
- Mantén aquest `CLAUDE.md` al dia: quan es pren una decisió d'estil o d'estructura nova, afegeix-la a la secció que toqui.

---

## 10. Primera sessió (checklist)

- [x] Confirmar les dades de la secció 0 (nom del lloc, nom del repositori, carpeta dels .tex).
- [ ] Llegir tots els `.tex` de `font/` i proposar la llista de temes i apartats (secció 1).
- [x] Muntar l'esquelet copiant de `Matematiques1BAT`: `zensical.toml`, `katex.js`, `extra.css`, `assets/katex/`, workflow, `install.*`, `README.md`, `.gitignore`, `docs/index.md`.
- [x] `./install.sh` i `zensical build --clean` sense errors.
- [x] `git init`, primer commit, crear el repositori a GitHub i activar Pages amb Actions (amb el vistiplau d'en Jordi per al push).
- [x] Comprovar que el web es publica a la URL de la secció 0.
- [ ] Començar pel primer tema, apartat a apartat.
