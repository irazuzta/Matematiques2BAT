# Determinants d'ordre n

Exercicis 48–51. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Desenvolupa sempre per la línia que té **més zeros**. Si no n'hi ha cap de bona, fes zeros amb operacions de Gauss: sumar a una fila un múltiple d'una altra no canvia el determinant.

### Exercici 48

**Desenvolupament per una línia.** Calcula els determinants següents triant la fila o la columna més adequada:

- **a)** $\begin{vmatrix}2&0&3&1\\0&1&0&0\\4&-1&2&0\\1&0&1&5\end{vmatrix}$
- **b)** $\begin{vmatrix}1&2&3&4\\0&0&2&0\\1&0&0&1\\3&1&1&2\end{vmatrix}$

??? note "Mostra la solució"

    **a)** La segona fila només té un element no nul, $a_{22}=1$, amb signe $(-1)^{2+2}=+1$. Suprimint la fila $2$ i la columna $2$:

    $$\begin{vmatrix}2&3&1\\4&2&0\\1&1&5\end{vmatrix}=(20+0+4)-(2+0+60)=-38$$

    El determinant val **$-38$**.

    **b)** La segona fila només té un element no nul, $a_{23}=2$, amb signe $(-1)^{2+3}=-1$. Suprimint la fila $2$ i la columna $3$:

    $$\begin{aligned}-2\cdot\begin{vmatrix}1&2&4\\1&0&1\\3&1&2\end{vmatrix}&=-2\cdot\big[(0+6+4)-(0+1+4)\big]\\[6pt]&=-2\cdot5\end{aligned}$$

    El determinant val **$-10$**.

### Exercici 49

**Mètode de Gauss.** Calcula els determinants següents transformant la matriu en una de triangular superior:

| | |
|:--|:--|
| **a)** $\begin{vmatrix}1&1&1\\1&2&2\\1&2&3\end{vmatrix}$ | **b)** $\begin{vmatrix}2&4&-2\\1&3&2\\-1&-2&6\end{vmatrix}$ |

??? note "Mostra la solució"

    **a)** Amb $F_2\to F_2-F_1$ i $F_3\to F_3-F_1$, i després $F_3\to F_3-F_2$:

    $$\begin{vmatrix}1&1&1\\0&1&1\\0&1&2\end{vmatrix}=\begin{vmatrix}1&1&1\\0&1&1\\0&0&1\end{vmatrix}=1\cdot1\cdot1=1$$

    **b)** Traiem factor comú $2$ de la primera fila (propietat 5) i després fem zeros amb $F_2\to F_2-F_1$ i $F_3\to F_3+F_1$:

    $$\begin{aligned}2\begin{vmatrix}1&2&-1\\1&3&2\\-1&-2&6\end{vmatrix}&=2\begin{vmatrix}1&2&-1\\0&1&3\\0&0&5\end{vmatrix}\\[6pt]&=2\cdot1\cdot1\cdot5=10\end{aligned}$$

### Exercici 50

**El mètode combinat.** Calcula el determinant següent fent zeros a la primera columna i desenvolupant per ella:

$$\begin{vmatrix}1&1&1&1\\1&2&3&4\\1&3&6&10\\1&4&10&20\end{vmatrix}$$

??? note "Mostra la solució"

    * Fem zeros a la primera columna restant la fila anterior a cada fila, de baix a dalt: $F_4\to F_4-F_3$, $F_3\to F_3-F_2$, $F_2\to F_2-F_1$:

    $$\begin{vmatrix}1&1&1&1\\0&1&2&3\\0&1&3&6\\0&1&4&10\end{vmatrix}$$

    * Desenvolupem per la primera columna; només queda l'$1$ de dalt:

    $$\begin{vmatrix}1&2&3\\1&3&6\\1&4&10\end{vmatrix}$$

    * Repetim la idea: $F_3\to F_3-F_2$ i $F_2\to F_2-F_1$ donen $\begin{vmatrix}1&2&3\\0&1&3\\0&1&4\end{vmatrix}=1\cdot(4-3)=1$.

    El determinant val **$1$**. La matriu està formada per nombres del triangle de Pascal, i el seu determinant és $1$ sigui quin sigui l'ordre.

### Exercici 51

**La identitat d'ordre n.** Sense fer cap càlcul, digues quant val el determinant de la matriu identitat d'ordre $n$.

??? note "Mostra la solució"

    $I_n$ és triangular (de fet, diagonal), i el seu determinant és el producte dels elements de la diagonal: $\lvert I_n\rvert=1\cdot1\cdots1=1$.
