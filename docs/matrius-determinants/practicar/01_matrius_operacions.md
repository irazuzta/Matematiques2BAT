# Matrius i operacions

Exercicis 1–11. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

### Exercici 1

**Elements i dimensió.** Donada la matriu

$$A=\begin{pmatrix}5&0&-2&1\\3&4&7&-8\\-1&2&0&6\end{pmatrix}$$

- **a)** Quina és la dimensió d'$A$?
- **b)** Quant valen els elements $a_{12}$, $a_{23}$ i $a_{31}$?
- **c)** Quin element ocupa la posició $(2,4)$?

??? note "Mostra la solució"

    **a)** $A$ té $3$ files i $4$ columnes: és de dimensió $3\times4$.

    **b)** El primer subíndex és la fila i el segon, la columna: $a_{12}=0$, $a_{23}=7$ i $a_{31}=-1$.

    **c)** La posició $(2,4)$ és la fila $2$, columna $4$: $a_{24}=-8$.

### Exercici 2

**Construcció de matrius.** Escriu les matrius següents:

- **a)** La matriu $A=\left(a_{ij}\right)$ d'ordre $3$ amb $a_{ij}=i+2j$.
- **b)** La matriu $B=\left(b_{ij}\right)$ de dimensió $2\times3$ amb $b_{ij}=i^2-j$.

??? note "Mostra la solució"

    **a)** Per a cada fila $i$ i columna $j$, calculem $i+2j$. Per exemple, $a_{11}=1+2=3$ i $a_{23}=2+6=8$:

    $$A=\begin{pmatrix}3&5&7\\4&6&8\\5&7&9\end{pmatrix}$$

    **b)** A la fila $1$, $b_{1j}=1-j$, i a la fila $2$, $b_{2j}=4-j$:

    $$B=\begin{pmatrix}0&-1&-2\\3&2&1\end{pmatrix}$$

### Exercici 3

**Tipus de matrius.** Classifica les matrius següents (identitat, triangular superior o inferior, diagonal, simètrica, antisimètrica):

- **a)** $M=\begin{pmatrix}1&0&0\\4&2&0\\-1&5&3\end{pmatrix}$
- **b)** $N=\begin{pmatrix}0&2\\-2&0\end{pmatrix}$
- **c)** $P=\begin{pmatrix}5&-1\\-1&3\end{pmatrix}$
- **d)** $Q=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}$

??? note "Mostra la solució"

    **a)** Tots els elements per sobre de la diagonal principal són zero: $M$ és **triangular inferior**.

    **b)** La diagonal és de zeros i $n_{12}=2=-n_{21}$: $N$ és **antisimètrica** ($N^t=-N$).

    **c)** $p_{12}=p_{21}=-1$: $P$ és **simètrica** ($P^t=P$).

    **d)** $Q$ és la **identitat** $I_3$. També és diagonal, triangular (superior i inferior) i simètrica.

### Exercici 4

**Transposada i simetria.** Considera la matriu $B=\begin{pmatrix}2&-1&0\\4&3&6\end{pmatrix}$.

- **a)** Troba la transposada $B^t$ i digues-ne la dimensió.
- **b)** Pot ser simètrica una matriu de dimensió $2\times3$? Justifica-ho.

??? note "Mostra la solució"

    **a)** Les files de $B$ passen a ser les columnes de $B^t$:

    $$B^t=\begin{pmatrix}2&4\\-1&3\\0&6\end{pmatrix}$$

    $B$ és de dimensió $2\times3$ i $B^t$, de dimensió $3\times2$.

    **b)** No. Perquè $B=B^t$, les dues matrius han de tenir la mateixa dimensió, però si $B$ és $2\times3$, $B^t$ és $3\times2$. Només les matrius **quadrades** poden ser simètriques.

### Exercici 5

**Igualtat de matrius.** Troba $x$ i $y$ perquè es compleixi

$$\begin{pmatrix}x+y&3\\-1&2x-y\end{pmatrix}=\begin{pmatrix}5&3\\-1&4\end{pmatrix}$$

??? note "Mostra la solució"

    Igualem els elements homòlegs. Les posicions $(1,2)$ i $(2,1)$ ja coincideixen, i les altres dues donen el sistema

    $$\left\{\begin{aligned}x+y&=5\\2x-y&=4\end{aligned}\right.$$

    Sumant les equacions, $3x=9$, i per tant $x=3$ i $y=2$.

### Exercici 6

**Suma i producte per un nombre.** Donades les matrius

$$A=\begin{pmatrix}1&-2\\3&4\end{pmatrix},\quad B=\begin{pmatrix}0&3\\-1&5\end{pmatrix},\quad C=\begin{pmatrix}2&1\\0&-3\end{pmatrix}$$

- **a)** Calcula $2A-3B+C$.
- **b)** Troba la matriu $X$ tal que $A+X=B$.

??? note "Mostra la solució"

    **a)** Operem element a element:

    $$\begin{aligned}2A-3B+C&=\begin{pmatrix}2-0+2&-4-9+1\\6+3+0&8-15-3\end{pmatrix}\\[6pt]&=\begin{pmatrix}4&-12\\9&-10\end{pmatrix}\end{aligned}$$

    **b)** Aïllem com en una equació de nombres: $X=B-A$.

    $$X=\begin{pmatrix}0-1&3+2\\-1-3&5-4\end{pmatrix}=\begin{pmatrix}-1&5\\-4&1\end{pmatrix}$$

### Exercici 7

**Dimensions i productes possibles.** Considera les matrius

$$\begin{gathered}A=\begin{pmatrix}1&0\\-2&3\end{pmatrix},\quad B=\begin{pmatrix}5&1&4\\0&-2&6\end{pmatrix}\\[6pt]C=\begin{pmatrix}1\\7\\-3\end{pmatrix},\quad D=\begin{pmatrix}2&8&0\end{pmatrix}\end{gathered}$$

- **a)** Indica la dimensió de cada matriu.
- **b)** Quins dels productes $A\cdot B$, $B\cdot A$, $B\cdot C$, $C\cdot D$, $D\cdot C$ i $A\cdot D$ es poden fer? Quina dimensió té el resultat?
- **c)** Si $X$ és una matriu $2\times3$ i $M$ és una matriu $3\times5$, quina dimensió ha de tenir la matriu nul·la de l'equació $X\cdot M=O$?

??? note "Mostra la solució"

    **a)** $A$ és $2\times2$, $B$ és $2\times3$, $C$ és $3\times1$ i $D$ és $1\times3$.

    **b)** Un producte es pot fer si les columnes del primer factor coincideixen amb les files del segon:

    * $A\cdot B$: $2\times\boxed2$ per $\boxed2\times3$. Sí, és $2\times3$.
    * $B\cdot A$: $2\times\boxed3$ per $\boxed2\times2$. No.
    * $B\cdot C$: $2\times\boxed3$ per $\boxed3\times1$. Sí, és $2\times1$.
    * $C\cdot D$: $3\times\boxed1$ per $\boxed1\times3$. Sí, és $3\times3$.
    * $D\cdot C$: $1\times\boxed3$ per $\boxed3\times1$. Sí, és $1\times1$.
    * $A\cdot D$: $2\times\boxed2$ per $\boxed1\times3$. No.

    **c)** El producte d'una $2\times\boxed3$ per una $\boxed3\times5$ és una matriu $2\times5$. Per tant, $O$ ha de ser la matriu nul·la $O_{2\times5}$.

### Exercici 8

**Càlcul de productes.** Calcula els productes següents:

- **a)** $\begin{pmatrix}2&1\\-3&0\end{pmatrix}\begin{pmatrix}4&-2\\1&5\end{pmatrix}$
- **b)** $\begin{pmatrix}1&2&3\end{pmatrix}\begin{pmatrix}-1\\0\\4\end{pmatrix}$
- **c)** $\begin{pmatrix}5\\2\end{pmatrix}\begin{pmatrix}1&-3\end{pmatrix}$

??? note "Mostra la solució"

    **a)** Fila per columna:

    $$\begin{pmatrix}2\cdot4+1\cdot1&2\cdot(-2)+1\cdot5\\-3\cdot4+0\cdot1&-3\cdot(-2)+0\cdot5\end{pmatrix}=\begin{pmatrix}9&1\\-12&6\end{pmatrix}$$

    **b)** Una $1\times3$ per una $3\times1$ dona una $1\times1$: $\ 1\cdot(-1)+2\cdot0+3\cdot4=11$. El resultat és la matriu $(11)$.

    **c)** Una $2\times1$ per una $1\times2$ dona una $2\times2$:

    $$\begin{pmatrix}5\cdot1&5\cdot(-3)\\2\cdot1&2\cdot(-3)\end{pmatrix}=\begin{pmatrix}5&-15\\2&-6\end{pmatrix}$$

    Fixa't que, canviant l'ordre dels factors, els apartats b i c donen resultats de dimensions ben diferents.

### Exercici 9

**No commutativitat i identitat.** Siguin $M=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ i $N=\begin{pmatrix}2&0\\1&1\end{pmatrix}$.

- **a)** Comprova que $M\cdot N\neq N\cdot M$.
- **b)** Comprova que $M\cdot I_2=I_2\cdot M=M$.

??? note "Mostra la solució"

    **a)** Calculem els dos productes:

    $$M\cdot N=\begin{pmatrix}3&1\\1&1\end{pmatrix}\qquad N\cdot M=\begin{pmatrix}2&2\\1&2\end{pmatrix}$$

    Són diferents: $M$ i $N$ no commuten.

    **b)** $M\cdot I_2=\begin{pmatrix}1\cdot1+1\cdot0&1\cdot0+1\cdot1\\0\cdot1+1\cdot0&0\cdot0+1\cdot1\end{pmatrix}=\begin{pmatrix}1&1\\0&1\end{pmatrix}=M$, i de la mateixa manera $I_2\cdot M=M$.

### Exercici 10

**El quadrat d'una suma.** Siguin $A=\begin{pmatrix}1&k\\0&1\end{pmatrix}$ i $B=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. Hi ha algun valor de $k$ per al qual es compleixi $(A+B)^2=A^2+B^2$?

??? note "Mostra la solució"

    Desenvolupant, $(A+B)^2=A^2+AB+BA+B^2$. Per tant, la igualtat és certa si i només si $AB+BA=O$.

    $$AB=\begin{pmatrix}k&1\\1&0\end{pmatrix},\qquad BA=\begin{pmatrix}0&1\\1&k\end{pmatrix}$$

    $$AB+BA=\begin{pmatrix}k+0&1+1\\1+1&0+k\end{pmatrix}=\begin{pmatrix}k&2\\2&k\end{pmatrix}$$

    L'element $(1,2)$ val $2$ sigui quin sigui $k$, i per tant $AB+BA\neq O$. **No hi ha cap valor de $k$** que compleixi la igualtat.

### Exercici 11

**Matrius i polinomis.** Donada $B=\begin{pmatrix}1&2\\3&4\end{pmatrix}$, calcula $B^2-5B-2I$. Quin resultat obtens?

??? note "Mostra la solució"

    $$B^2=\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}1&2\\3&4\end{pmatrix}=\begin{pmatrix}7&10\\15&22\end{pmatrix}$$

    $$\begin{aligned}B^2-5B-2I&=\begin{pmatrix}7-5-2&10-10-0\\15-15-0&22-20-2\end{pmatrix}\\[6pt]&=\begin{pmatrix}0&0\\0&0\end{pmatrix}\end{aligned}$$

    **El resultat és la matriu nul·la.** No és casualitat: tota matriu d'ordre $2$ compleix una igualtat d'aquest tipus (és el teorema de Cayley–Hamilton, del qual parlem a la nota històrica).
