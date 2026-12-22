# Matriu inversa

Exercicis 24–34. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Recorda els passos del mètode dels adjunts: determinant, matriu d'adjunts, transposada i divisió pel determinant. Per a matrius d'ordre $2$, $\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\dfrac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$.

### Exercici 24

**La definició d'inversa.** Donades les matrius $A=\begin{pmatrix}1&2\\1&3\end{pmatrix}$ i $B=\begin{pmatrix}3&-2\\-1&1\end{pmatrix}$:

- **a)** Calcula $A\cdot B$ i $B\cdot A$. Què observes?
- **b)** Calcula $\lvert A\rvert$ i $\lvert B\rvert$. Quina relació hi ha entre el determinant d'una matriu i el de la seva inversa?

??? note "Mostra la solució"

    **a)** Multipliquem fila per columna:

    $$A\cdot B=\begin{pmatrix}3-2&-2+2\\3-3&-2+3\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

    i de la mateixa manera $B\cdot A=I$. Per tant, **$B$ és la inversa d'$A$**.

    **b)** $\lvert A\rvert=3-2=1$ i $\lvert B\rvert=3-2=1$. En general, $\lvert A\rvert\cdot\lvert A^{-1}\rvert=\lvert I\rvert=1$, de manera que $\lvert A^{-1}\rvert=\dfrac{1}{\lvert A\rvert}$. Aquí, $\dfrac11=1$.

### Exercici 25

**Càlcul de la inversa.** Calcula la inversa de les matrius següents pel mètode dels adjunts:

- **a)** $M=\begin{pmatrix}2&-1\\4&3\end{pmatrix}$
- **b)** $N=\begin{pmatrix}1&0&2\\2&-1&3\\0&2&1\end{pmatrix}$

??? note "Mostra la solució"

    **a)** $\lvert M\rvert=6+4=10$. Els adjunts són $M_{11}=3$, $M_{12}=-4$, $M_{21}=1$ i $M_{22}=2$. Transposant i dividint:

    $$M^{-1}=\frac{1}{10}\begin{pmatrix}3&1\\-4&2\end{pmatrix}$$

    **b)** Per Sarrus, $\lvert N\rvert=(-1+0+8)-(0+6+0)=1$. Els adjunts són:

    * Fila 1: $N_{11}=+\begin{vmatrix}-1&3\\2&1\end{vmatrix}=-7$, $\ N_{12}=-\begin{vmatrix}2&3\\0&1\end{vmatrix}=-2$, $\ N_{13}=+\begin{vmatrix}2&-1\\0&2\end{vmatrix}=4$.
    * Fila 2: $N_{21}=-\begin{vmatrix}0&2\\2&1\end{vmatrix}=4$, $\ N_{22}=+\begin{vmatrix}1&2\\0&1\end{vmatrix}=1$, $\ N_{23}=-\begin{vmatrix}1&0\\0&2\end{vmatrix}=-2$.
    * Fila 3: $N_{31}=+\begin{vmatrix}0&2\\-1&3\end{vmatrix}=2$, $\ N_{32}=-\begin{vmatrix}1&2\\2&3\end{vmatrix}=1$, $\ N_{33}=+\begin{vmatrix}1&0\\2&-1\end{vmatrix}=-1$.

    Transposem la matriu d'adjunts i dividim per $\lvert N\rvert=1$:

    $$N^{-1}=\begin{pmatrix}-7&4&2\\-2&1&1\\4&-2&-1\end{pmatrix}$$

### Exercici 26

**Quan no hi ha inversa.** Per a quins valors de $k$ la matriu $A=\begin{pmatrix}1&k&1\\2&1&0\\0&1&k\end{pmatrix}$ no té inversa?

??? note "Mostra la solució"

    Per Sarrus:

    * Productes amb signe $+$: $\ 1\cdot1\cdot k+k\cdot0\cdot0+1\cdot2\cdot1=k+2$.
    * Productes amb signe $-$: $\ 1\cdot1\cdot0+1\cdot0\cdot1+k\cdot2\cdot k=2k^2$.

    $\lvert A\rvert=-2k^2+k+2$. La matriu és singular quan $\lvert A\rvert=0$:

    $$\begin{gathered}2k^2-k-2=0\\[6pt]\Leftrightarrow\ k=\frac{1\pm\sqrt{1+16}}{4}=\frac{1\pm\sqrt{17}}{4}\end{gathered}$$

    **$A$ no té inversa per a $k=\dfrac{1+\sqrt{17}}{4}\approx1{,}28$ i $k=\dfrac{1-\sqrt{17}}{4}\approx-0{,}78$.**

### Exercici 27

**Dos mètodes.** Donada la matriu $B=\begin{pmatrix}1&a\\0&1\end{pmatrix}$:

- **a)** Troba $B^{-1}$ resolent un sistema d'equacions.
- **b)** Comprova que el resultat coincideix amb el del mètode dels adjunts.

??? note "Mostra la solució"

    **a)** Escrivim $B^{-1}=\begin{pmatrix}x&y\\z&t\end{pmatrix}$ i imposem $B\cdot B^{-1}=I$:

    $$\begin{pmatrix}x+az&y+at\\z&t\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

    D'aquí, $z=0$, $t=1$, $x=1$ i $y=-a$: $\ B^{-1}=\begin{pmatrix}1&-a\\0&1\end{pmatrix}$.

    **b)** $\lvert B\rvert=1$ i la fórmula per a ordre $2$ dona $B^{-1}=\begin{pmatrix}1&-a\\0&1\end{pmatrix}$, el mateix resultat. Fixa't que la inversa existeix per a qualsevol valor d'$a$.

### Exercici 28

**La fórmula ràpida.**

- **a)** Demostra, amb el mètode dels adjunts, que si $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ i $ad-bc\neq0$, aleshores $A^{-1}=\dfrac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$.
- **b)** Aplica la fórmula per calcular la inversa de $M=\begin{pmatrix}3&5\\1&2\end{pmatrix}$.

??? note "Mostra la solució"

    **a)** En una matriu d'ordre $2$, en suprimir una fila i una columna queda un sol element. Els adjunts són:

    $$A_{11}=d,\quad A_{12}=-c,\quad A_{21}=-b,\quad A_{22}=a$$

    Per tant, $\operatorname{Adj}(A)=\begin{pmatrix}d&-c\\-b&a\end{pmatrix}$, la transposada és $\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ i, dividint per $\lvert A\rvert=ad-bc$, obtenim la fórmula.

    **b)** $\lvert M\rvert=6-5=1$, i per tant $M^{-1}=\begin{pmatrix}2&-5\\-1&3\end{pmatrix}$.

### Exercici 29

**Existència d'inversa.** Per a quins valors de $k$ la matriu $A=\begin{pmatrix}1&2&1\\k&4&3\\-1&0&7\end{pmatrix}$ no és invertible?

??? note "Mostra la solució"

    Per Sarrus, $\lvert A\rvert=(28-6+0)-(-4+0+14k)=26-14k$.

    $$26-14k=0\ \Leftrightarrow\ k=\frac{26}{14}=\frac{13}{7}$$

    **$A$ no és invertible només per a $k=\dfrac{13}{7}$.**

### Exercici 30

**Determinant de la inversa i de la matriu d'adjunts.**

- **a)** $A$ és una matriu d'ordre $3$ amb $\lvert A\rvert=5$. Quant valen $\lvert A^{-1}\rvert$ i $\lvert\operatorname{Adj}(A)\rvert$?
- **b)** $B$ és una matriu d'ordre $2$ amb $\lvert B\rvert=3$. Quant val $\lvert5\cdot B^{-1}\rvert$?

??? note "Mostra la solució"

    **a)** $\lvert A^{-1}\rvert=\dfrac{1}{\lvert A\rvert}=\dfrac15$.

    De la fórmula de la inversa, $\left(\operatorname{Adj}(A)\right)^t=\lvert A\rvert\cdot A^{-1}=5A^{-1}$. Com que transposar no canvia el determinant i la matriu és d'ordre $3$:

    $$\lvert\operatorname{Adj}(A)\rvert=\lvert5A^{-1}\rvert=5^3\cdot\frac15=25$$

    **b)** $\lvert5B^{-1}\rvert=5^2\cdot\lvert B^{-1}\rvert=25\cdot\dfrac13=\dfrac{25}{3}\approx8{,}33$.

### Exercici 31

**Determinants i inverses.** $A$ i $B$ són matrius d'ordre $3$ amb $\lvert A\rvert=2$ i $\lvert B\rvert=-1$. Calcula:

| | |
|:--|:--|
| **a)** $\lvert(A\cdot B)^{-1}\rvert$ | **b)** $\lvert(2A)^{-1}\rvert$ |
| **c)** $\lvert A^t\cdot\left(B^{-1}\right)^2\rvert$ | |

??? note "Mostra la solució"

    **a)** $\lvert(AB)^{-1}\rvert=\dfrac{1}{\lvert A\rvert\cdot\lvert B\rvert}=\dfrac{1}{2\cdot(-1)}=-\dfrac12$.

    **b)** $\lvert2A\rvert=2^3\cdot2=16$, i per tant $\lvert(2A)^{-1}\rvert=\dfrac{1}{16}$.

    **c)** $\lvert A^t\rvert\cdot\lvert B^{-1}\rvert^2=2\cdot(-1)^2=2$.

### Exercici 32

**Una expressió amb inversa i transposada.** $A$ és una matriu d'ordre $3$ amb $\lvert A\rvert=\dfrac12$. Calcula $\lvert2A^{-1}\cdot A^t\rvert$.

??? note "Mostra la solució"

    $$\lvert2A^{-1}\cdot A^t\rvert=2^3\cdot\lvert A^{-1}\rvert\cdot\lvert A^t\rvert=8\cdot2\cdot\frac12=8$$

### Exercici 33

**Recuperar la matriu.** $A$ és una matriu invertible i la inversa de la seva transposada és $\left(A^t\right)^{-1}=\begin{pmatrix}1&2\\0&3\end{pmatrix}$. Troba $A$ i digues quines propietats fas servir.

??? note "Mostra la solució"

    Per la propietat $\left(A^{-1}\right)^{-1}=A$ aplicada a $A^t$, tenim $A^t=\begin{pmatrix}1&2\\0&3\end{pmatrix}^{-1}$. Amb la fórmula per a ordre $2$ (el determinant val $3$):

    $$A^t=\frac13\begin{pmatrix}3&-2\\0&1\end{pmatrix}$$

    Transposant, i fent servir $\left(A^t\right)^t=A$:

    $$A=\frac13\begin{pmatrix}3&0\\-2&1\end{pmatrix}=\begin{pmatrix}1&0\\-\frac23&\frac13\end{pmatrix}$$

### Exercici 34

**Inversa d'un múltiple.** Una matriu $M$ té inversa $M^{-1}=\begin{pmatrix}2&1\\5&3\end{pmatrix}$. Calcula la inversa de $2M$.

??? note "Mostra la solució"

    Per la propietat $(kM)^{-1}=\dfrac1k M^{-1}$:

    $$(2M)^{-1}=\frac12\begin{pmatrix}2&1\\5&3\end{pmatrix}=\begin{pmatrix}1&\frac12\\\frac52&\frac32\end{pmatrix}$$

    No cal calcular $M$.
