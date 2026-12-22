# Determinants

Exercicis 18–23. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Recorda que les propietats dels determinants valen tant per a files com per a columnes, i que si $A$ és d'ordre $n$, $\lvert k\cdot A\rvert=k^n\cdot\lvert A\rvert$.

### Exercici 18

**Determinants d'ordre 2 i 3.** Calcula els determinants de les matrius següents:

- **a)** $A=\begin{pmatrix}5&-2\\3&4\end{pmatrix}$
- **b)** $B=\begin{pmatrix}\frac12&4\\-1&6\end{pmatrix}$
- **c)** $C=\begin{pmatrix}1&2&1\\0&3&-1\\2&1&1\end{pmatrix}$

??? note "Mostra la solució"

    **a)** $\lvert A\rvert=5\cdot4-(-2)\cdot3=20+6=26$.

    **b)** $\lvert B\rvert=\dfrac12\cdot6-4\cdot(-1)=3+4=7$.

    **c)** Per Sarrus:

    * Productes amb signe $+$: $\ 1\cdot3\cdot1+2\cdot(-1)\cdot2+1\cdot0\cdot1=3-4+0=-1$.
    * Productes amb signe $-$: $\ 1\cdot3\cdot2+1\cdot(-1)\cdot1+2\cdot0\cdot1=6-1+0=5$.
    * $\lvert C\rvert=-1-5=-6$.

### Exercici 19

**Determinants nuls.** Sense calcular-los, justifica per què aquests determinants valen $0$:

- **a)** $\begin{vmatrix}1&2&3\\4&5&6\\0&0&0\end{vmatrix}$
- **b)** $\begin{vmatrix}2&-1&4\\3&0&1\\4&-2&8\end{vmatrix}$
- **c)** $\begin{vmatrix}1&3&1\\2&0&2\\5&-1&5\end{vmatrix}$

??? note "Mostra la solució"

    **a)** La tercera fila és tota de zeros.

    **b)** La tercera fila és el doble de la primera: $(4,-2,8)=2\cdot(2,-1,4)$. Dues files proporcionals fan que el determinant sigui $0$.

    **c)** La primera i la tercera **columnes** són iguals.

### Exercici 20

**Propietats i operacions.** $M$ és una matriu d'ordre $3$ amb $\lvert M\rvert=-2$. Calcula:

| | |
|:--|:--|
| **a)** $\lvert M^t\rvert$ | **b)** $\lvert3\cdot M\rvert$ |
| **c)** $\lvert M^2\rvert$ | **d)** el determinant de la matriu que s'obté intercanviant la primera i la tercera fila de $M$ |

??? note "Mostra la solució"

    **a)** $\lvert M^t\rvert=\lvert M\rvert=-2$.

    **b)** Es multipliquen les tres files per $3$: $\lvert3M\rvert=3^3\cdot(-2)=-54$.

    **c)** $\lvert M^2\rvert=\lvert M\cdot M\rvert=\lvert M\rvert\cdot\lvert M\rvert=(-2)^2=4$.

    **d)** Intercanviar dues files canvia el signe: el determinant val $2$.

### Exercici 21

**Raonament amb determinants.** $A$ i $B$ són matrius d'ordre $2$ amb $\lvert A\rvert=3$ i $\lvert B\rvert=-1$.

- **a)** Pot ser que $A\cdot B=O$? Justifica-ho calculant $\lvert A\cdot B\rvert$.
- **b)** Si sabem que $\lvert A+B\rvert=0$, podem afirmar que $A=-B$?

??? note "Mostra la solució"

    **a)** $\lvert A\cdot B\rvert=\lvert A\rvert\cdot\lvert B\rvert=3\cdot(-1)=-3$. Com que el determinant de la matriu nul·la és $0$, **$A\cdot B$ no pot ser la matriu nul·la**.

    **b)** No. Per exemple, les matrius

    $$A=\begin{pmatrix}3&0\\0&1\end{pmatrix},\qquad B=\begin{pmatrix}-3&0\\0&\frac13\end{pmatrix}$$

    compleixen $\lvert A\rvert=3$ i $\lvert B\rvert=-1$, i $A+B=\begin{pmatrix}0&0\\0&\frac43\end{pmatrix}$ té determinant $0$. En canvi, $A\neq-B$. Recorda que el determinant de la suma no té cap relació simple amb els determinants dels sumands.

### Exercici 22

**Una incògnita en un determinant.** Troba el valor d'$x$ que compleix

$$\begin{vmatrix}1&0&1\\x&2&4\\1&1&0\end{vmatrix}=5$$

??? note "Mostra la solució"

    Per Sarrus:

    * Productes amb signe $+$: $\ 1\cdot2\cdot0+0\cdot4\cdot1+1\cdot x\cdot1=x$.
    * Productes amb signe $-$: $\ 1\cdot2\cdot1+1\cdot4\cdot1+0\cdot x\cdot0=6$.

    El determinant val $x-6$. Per tant, $x-6=5$ i **$x=11$**.

### Exercici 23

**Determinants relacionats.** Sabent que

$$\begin{vmatrix}x&y&z\\1&0&2\\1&1&1\end{vmatrix}=4$$

calcula, sense fer servir Sarrus:

- **a)** $\begin{vmatrix}x&y&z\\2&0&4\\3&3&3\end{vmatrix}$
- **b)** $\begin{vmatrix}1&1&1\\1&0&2\\x&y&z\end{vmatrix}$

??? note "Mostra la solució"

    **a)** La segona fila està multiplicada per $2$ i la tercera per $3$. El determinant queda multiplicat per $2\cdot3=6$: val $6\cdot4=24$.

    **b)** S'han intercanviat la primera i la tercera fila. El determinant canvia de signe: val $-4$.
