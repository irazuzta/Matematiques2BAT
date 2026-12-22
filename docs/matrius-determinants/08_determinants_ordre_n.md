# Determinants d'ordre n

La regla de Sarrus només serveix per a determinants d'ordre $3$: per a ordre $4$ o més no hi ha cap esquema semblant. En aquest apartat extra veurem dos mètodes que funcionen per a qualsevol ordre. El primer redueix un determinant d'ordre $n$ a determinants d'ordre $n-1$ fent servir els **adjunts** que ja coneixem de la matriu inversa. El segon fa servir les propietats dels determinants per convertir la matriu en una de **triangular**. Combinats, permeten calcular determinants grans amb pocs càlculs.

## Desenvolupament per una línia

!!! tip "Teorema: desenvolupament per una línia (Laplace)"
    El determinant d'una matriu quadrada és igual a la suma dels elements d'una fila o columna qualsevol multiplicats pels seus adjunts. Per exemple, desenvolupant per la fila $i$:

    $$\lvert A\rvert=a_{i1}A_{i1}+a_{i2}A_{i2}+\dots+a_{in}A_{in}$$

    on $A_{ij}=(-1)^{i+j}M_{ij}$ és l'adjunt de l'element $a_{ij}$.

Recorda que el signe de cada adjunt segueix el tauler d'escacs que comença amb $+$ a dalt a l'esquerra. Com que es pot triar la línia, convé triar la que té **més zeros**: els termes amb $a_{ij}=0$ no cal calcular-los.

!!! example "**Exemple 1:** un determinant d'ordre 3 per adjunts"
    Calcula $\begin{vmatrix}2&0&1\\3&-1&4\\5&0&2\end{vmatrix}$ desenvolupant per la segona columna.

    La segona columna té dos zeros. L'únic terme que queda és el de $a_{22}=-1$, amb signe $+$:

    $$\begin{aligned}\begin{vmatrix}2&0&1\\3&-1&4\\5&0&2\end{vmatrix}&=(-1)\cdot(+1)\cdot\begin{vmatrix}2&1\\5&2\end{vmatrix}\\[6pt]&=(-1)\cdot(4-5)=1\end{aligned}$$

!!! example "**Exemple 2:** un determinant d'ordre 4"
    Calcula $\lvert A\rvert=\begin{vmatrix}1&5&2&1\\3&-1&0&4\\0&0&3&0\\2&4&1&1\end{vmatrix}$.

    * Desenvolupem per la tercera fila, que només té un element no nul, $a_{33}=3$, amb signe $(-1)^{3+3}=+1$.
    * Suprimint la fila $3$ i la columna $3$:

    $$\lvert A\rvert=3\cdot\begin{vmatrix}1&5&1\\3&-1&4\\2&4&1\end{vmatrix}$$

    * Per Sarrus, el determinant d'ordre $3$ val $(-1+40+12)-(-2+16+15)=51-29=22$.

    **$\lvert A\rvert=3\cdot22=66$.**

## Mètode de Gauss

Hi ha un tipus de matriu en què el determinant es calcula immediatament.

!!! tip "Propietat: determinant d'una matriu triangular"
    El determinant d'una matriu triangular (superior o inferior) és el producte dels elements de la diagonal principal:

    $$\lvert A\rvert=a_{11}\cdot a_{22}\cdots a_{nn}$$

Per exemple, desenvolupant una triangular superior per la primera columna, només queda $a_{11}$ per un determinant que també és triangular, i així successivament. En particular, $\lvert I_n\rvert=1$.

El **mètode de Gauss** consisteix a fer zeros per sota de la diagonal fent servir la propietat 8 dels determinants: sumar a una fila un múltiple d'una altra no canvia el determinant. Quan la matriu és triangular, multipliquem la diagonal.

!!! example "**Exemple 3:** el mètode de Gauss"
    Calcula $\begin{vmatrix}1&2&3\\1&5&7\\2&4&10\end{vmatrix}$.

    * Fem zeros a la primera columna amb $F_2\to F_2-F_1$ i $F_3\to F_3-2F_1$:

    $$\begin{vmatrix}1&2&3\\1&5&7\\2&4&10\end{vmatrix}=\begin{vmatrix}1&2&3\\0&3&4\\0&0&4\end{vmatrix}$$

    * La matriu ja és triangular superior: el determinant és $1\cdot3\cdot4=12$.

!!! warning "Compte: quines operacions no canvien el determinant"
    $F_2\to F_2-F_1$ no canvia el determinant, però $F_2\to 2F_2-F_1$ sí, perquè la fila $F_2$ queda multiplicada per $2$ (i el determinant també). Si s'intercanvien dues files per tenir un element no nul a la diagonal, el determinant canvia de signe.

## El mètode combinat

A la pràctica, el més eficient és combinar els dos mètodes: amb operacions de Gauss fem zeros en una columna (o fila) i després desenvolupem per aquesta línia, de manera que l'ordre baixa en una unitat.

!!! example "**Exemple 4:** fer zeros i desenvolupar"
    Calcula $\lvert B\rvert=\begin{vmatrix}1&2&-1&3\\2&5&1&4\\-1&0&3&2\\3&6&-2&10\end{vmatrix}$.

    * Fem zeros a la primera columna amb $F_2\to F_2-2F_1$, $F_3\to F_3+F_1$ i $F_4\to F_4-3F_1$:

    $$\lvert B\rvert=\begin{vmatrix}1&2&-1&3\\0&1&3&-2\\0&2&2&5\\0&0&1&1\end{vmatrix}$$

    * Desenvolupem per la primera columna. Només queda l'$1$ de dalt, amb signe $+$:

    $$\lvert B\rvert=1\cdot\begin{vmatrix}1&3&-2\\2&2&5\\0&1&1\end{vmatrix}$$

    * Per Sarrus: $(2+0-4)-(0+5+6)=-2-11=-13$.

    **$\lvert B\rvert=-13$.**

## Taula resum

| Mètode | Quan convé |
|:--|:--|
| Sarrus | ordre $3$ |
| Desenvolupament per una línia | hi ha una línia amb molts zeros |
| Gauss (fer triangular) | qualsevol ordre; la matriu té nombres petits |
| Combinat | ordre $4$ o més: fer zeros en una línia i desenvolupar |
