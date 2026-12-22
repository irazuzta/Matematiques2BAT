# Equacions matricials

Exercicis 35–41. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Per aïllar $X$ en $AX=B$, multiplica per $A^{-1}$ **per l'esquerra**: $X=A^{-1}B$. En $XA=B$, multiplica **per la dreta**: $X=BA^{-1}$.

### Exercici 35

**Equacions elementals.** Resol les equacions matricials següents:

- **a)** $2X+\begin{pmatrix}1&0\\4&2\end{pmatrix}=\begin{pmatrix}5&2\\0&6\end{pmatrix}$
- **b)** $\begin{pmatrix}1&2\\3&4\end{pmatrix}X=\begin{pmatrix}1&0\\0&1\end{pmatrix}$

??? note "Mostra la solució"

    **a)** Aïllem com en una equació de primer grau:

    $$\begin{aligned}X&=\frac12\left[\begin{pmatrix}5&2\\0&6\end{pmatrix}-\begin{pmatrix}1&0\\4&2\end{pmatrix}\right]\\[6pt]&=\frac12\begin{pmatrix}4&2\\-4&4\end{pmatrix}=\begin{pmatrix}2&1\\-2&2\end{pmatrix}\end{aligned}$$

    **b)** L'equació és $AX=I$, i per tant $X=A^{-1}$. Com que $\lvert A\rvert=4-6=-2$:

    $$X=-\frac12\begin{pmatrix}4&-2\\-3&1\end{pmatrix}=\begin{pmatrix}-2&1\\\frac32&-\frac12\end{pmatrix}$$

### Exercici 36

**Una equació amb transposada.** Troba la matriu $X$ d'ordre $2$ que compleix

$$X\begin{pmatrix}1&1\\0&1\end{pmatrix}-\begin{pmatrix}2&1\\3&0\end{pmatrix}^t=I$$

??? note "Mostra la solució"

    * Anomenem $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ i aïllem el terme amb $X$:

    $$XA=I+\begin{pmatrix}2&3\\1&0\end{pmatrix}=\begin{pmatrix}3&3\\1&1\end{pmatrix}$$

    * La $X$ és a l'esquerra d'$A$: multipliquem per $A^{-1}$ per la dreta. Com que $\lvert A\rvert=1$, $A^{-1}=\begin{pmatrix}1&-1\\0&1\end{pmatrix}$, i

    $$X=\begin{pmatrix}3&3\\1&1\end{pmatrix}\begin{pmatrix}1&-1\\0&1\end{pmatrix}=\begin{pmatrix}3&0\\1&0\end{pmatrix}$$

### Exercici 37

**Un sistema d'equacions matricials.** Troba les matrius $X$ i $Y$ d'ordre $2$ que compleixen

$$\left\{\begin{aligned}X+Y&=\begin{pmatrix}2&1\\3&0\end{pmatrix}\\[3pt]X-Y&=\begin{pmatrix}0&3\\-1&2\end{pmatrix}\end{aligned}\right.$$

??? note "Mostra la solució"

    * Sumant les dues equacions:

    $$2X=\begin{pmatrix}2&4\\2&2\end{pmatrix}\ \Rightarrow\ X=\begin{pmatrix}1&2\\1&1\end{pmatrix}$$

    * De la primera equació:

    $$Y=\begin{pmatrix}2&1\\3&0\end{pmatrix}-X=\begin{pmatrix}1&-1\\2&-1\end{pmatrix}$$

### Exercici 38

**Una equació d'ordre 3.** Siguin les matrius

$$A=\begin{pmatrix}1&0&0\\1&1&0\\1&1&1\end{pmatrix},\qquad B=\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix}$$

Resol l'equació matricial $AX+B=I$.

??? note "Mostra la solució"

    * Aïllem: $AX=I-B$, i per tant $X=A^{-1}(I-B)$.
    * $A$ és triangular: $\lvert A\rvert=1\cdot1\cdot1=1\neq0$. Calculant els adjunts:

    $$\begin{gathered}\operatorname{Adj}(A)=\begin{pmatrix}1&-1&0\\0&1&-1\\0&0&1\end{pmatrix}\\[6pt]\Rightarrow\ A^{-1}=\begin{pmatrix}1&0&0\\-1&1&0\\0&-1&1\end{pmatrix}\end{gathered}$$

    * Finalment:

    $$\begin{aligned}X&=\begin{pmatrix}1&0&0\\-1&1&0\\0&-1&1\end{pmatrix}\begin{pmatrix}1&-1&-1\\-1&1&-1\\-1&-1&1\end{pmatrix}\\[6pt]&=\begin{pmatrix}1&-1&-1\\-2&2&0\\0&-2&2\end{pmatrix}\end{aligned}$$

### Exercici 39

**La inversa a partir d'una igualtat.** Demostra que, si una matriu quadrada $A$ compleix $A^2-A-I=O$, aleshores és invertible i $A^{-1}=A-I$.

??? note "Mostra la solució"

    * Aïllem la identitat: $A^2-A=I$.
    * Traiem factor comú $A$ per l'esquerra: $A(A-I)=I$.
    * També podem treure'l per la dreta: $(A-I)A=A^2-A=I$.

    Com que $A(A-I)=(A-I)A=I$, **$A$ és invertible i $A^{-1}=A-I$**.

### Exercici 40

**Una propietat de la inversa.** $A$ i $B$ són matrius quadrades d'ordre $n$ amb $A\cdot B=I$. Demostra que, si $A$ és simètrica, aleshores $\left(B^t\right)^{-1}=A$.

??? note "Mostra la solució"

    * Com que $A\cdot B=I$, $B=A^{-1}$.
    * Per la propietat de la inversa de la transposada, $B^t=\left(A^{-1}\right)^t=\left(A^t\right)^{-1}$.
    * Com que $A$ és simètrica, $A^t=A$, i per tant $B^t=A^{-1}$.
    * Invertint, $\left(B^t\right)^{-1}=\left(A^{-1}\right)^{-1}=A$.

### Exercici 41

**Dimensions i solucions.** Considera la matriu

$$M=\begin{pmatrix}1&0&-1\\0&m&3\\4&1&-m\end{pmatrix}$$

- **a)** A l'equació $MX=O$, si $X$ és una matriu $3\times2$, quina dimensió ha de tenir la matriu nul·la $O$?
- **b)** En general, quines dimensions poden tenir $X$ i $O$ perquè l'equació tingui sentit?
- **c)** Ara $X$ i $O$ són d'ordre $3$. Per a quins valors de $m$ l'única solució de $MX=O$ és $X=O$?

??? note "Mostra la solució"

    **a)** El producte d'una $3\times\boxed3$ per una $\boxed3\times2$ és $3\times2$: $O$ ha de ser $O_{3\times2}$.

    **b)** $X$ ha de tenir $3$ files i un nombre qualsevol $p$ de columnes; aleshores $O$ és de dimensió $3\times p$.

    **c)** Calculem el determinant per Sarrus:

    $$\begin{aligned}\lvert M\rvert&=\left(-m^2+0+0\right)-(-4m+3+0)\\[3pt]&=-m^2+4m-3=-(m-1)(m-3)\end{aligned}$$

    * **Si $m\neq1$ i $m\neq3$:** $M$ és invertible i $X=M^{-1}\cdot O=O$. L'única solució és la nul·la.
    * **Si $m=1$:** hi ha solucions no nul·les. Per exemple, $M\begin{pmatrix}1\\-3\\1\end{pmatrix}=\begin{pmatrix}0\\0\\0\end{pmatrix}$, i la matriu $X$ que té aquesta columna tres vegades compleix $MX=O$.
    * **Si $m=3$:** de la mateixa manera, $M\begin{pmatrix}1\\-1\\1\end{pmatrix}=\begin{pmatrix}0\\0\\0\end{pmatrix}$.

    **L'única solució és $X=O$ si i només si $m\neq1$ i $m\neq3$.**
