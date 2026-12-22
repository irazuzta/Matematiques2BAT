# Potències de matrius

Amb els nombres, $a^n$ és el producte de $n$ factors iguals a $a$. Amb les matrius podem fer el mateix, però només si la matriu es pot multiplicar per ella mateixa: cal que tingui tantes columnes com files, és a dir, que sigui **quadrada**. En aquest apartat veurem com calcular potències de matrius i, sobretot, com trobar $A^n$ per a qualsevol $n$, o una potència molt gran com $A^{2027}$, sense haver de fer milers de productes.

## Definició

!!! abstract "Definició: potència d'una matriu"
    Sigui $A$ una matriu quadrada i $n$ un nombre natural. La **potència** $n$-èsima d'$A$ és el producte

    $$A^n=\underbrace{A\cdot A\cdot\ldots\cdot A}_{n\ \text{factors}}$$

    Per conveni, $A^1=A$ i $A^0=I$.

Com que el producte és associatiu, les potències es poden calcular aprofitant les anteriors: $A^3=A^2\cdot A$, $A^4=A^3\cdot A$ o també $A^4=A^2\cdot A^2$. A més, es compleixen les regles $A^p\cdot A^q=A^{p+q}$ i $\left(A^p\right)^q=A^{pq}$.

!!! warning "Compte: la potència d'un producte"
    Amb nombres, $(ab)^2=a^2b^2$. Amb matrius, $(AB)^2=ABAB$, que en general **no** és $A^2B^2=AABB$, perquè no podem canviar l'ordre de $B$ i $A$ al mig. Tampoc s'eleva element a element: $A^2$ no és la matriu dels quadrats dels elements.

## Potència n-èsima per inducció

Hi ha matrius en què les potències successives segueixen un patró. Per trobar $A^n$, calculem les primeres potències, observem com canvien els elements i en deduïm una fórmula general.

!!! example "**Exemple 1:** un patró en un element"
    Calcula $A^n$ si $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$.

    $$\begin{aligned}A^2&=\begin{pmatrix}1&1\\0&1\end{pmatrix}\begin{pmatrix}1&1\\0&1\end{pmatrix}=\begin{pmatrix}1&2\\0&1\end{pmatrix}\\[6pt]A^3&=A^2\cdot A=\begin{pmatrix}1&2\\0&1\end{pmatrix}\begin{pmatrix}1&1\\0&1\end{pmatrix}=\begin{pmatrix}1&3\\0&1\end{pmatrix}\end{aligned}$$

    Cada vegada que multipliquem per $A$, l'element de dalt a la dreta augmenta en $1$ i la resta no canvia. Per tant,

    $$A^n=\begin{pmatrix}1&n\\0&1\end{pmatrix}$$

    Per exemple, $A^{50}=\begin{pmatrix}1&50\\0&1\end{pmatrix}$.

??? note "Demostració (per inducció)"
    La fórmula és certa per a $n=1$. Suposem que és certa per a un cert $n$, és a dir, $A^n=\begin{pmatrix}1&n\\0&1\end{pmatrix}$. Aleshores

    $$\begin{aligned}A^{n+1}&=A^n\cdot A=\begin{pmatrix}1&n\\0&1\end{pmatrix}\begin{pmatrix}1&1\\0&1\end{pmatrix}\\[6pt]&=\begin{pmatrix}1&n+1\\0&1\end{pmatrix}\end{aligned}$$

    que és la fórmula per a $n+1$. Per tant, és certa per a tots els naturals.

En els exercicis de Batxillerat n'hi ha prou de calcular les primeres potències i justificar el patró; la demostració per inducció completa la idea, però no se sol demanar.

Les matrius diagonals són el cas més senzill: el producte de dues matrius diagonals és la matriu diagonal dels productes.

!!! example "**Exemple 2:** potències d'una matriu diagonal"
    Si $D=\begin{pmatrix}2&0\\0&3\end{pmatrix}$:

    $$\begin{gathered}D^2=\begin{pmatrix}4&0\\0&9\end{pmatrix},\quad D^3=\begin{pmatrix}8&0\\0&27\end{pmatrix},\quad\dots\\[6pt]D^n=\begin{pmatrix}2^n&0\\0&3^n\end{pmatrix}\end{gathered}$$

    **Només en les matrius diagonals** les potències es calculen elevant cada element.

## Matrius cícliques

En algunes matrius, en calcular les potències, s'arriba a la identitat. A partir d'aquí, les potències es repeteixen.

!!! abstract "Definició: matriu cíclica"
    Una matriu quadrada $A$ és **cíclica** de període $k$ si $k$ és el nombre natural més petit tal que $A^k=I$. Aleshores les potències d'$A$ es repeteixen cada $k$ passos: $A^{k+1}=A$, $A^{k+2}=A^2$…

Per calcular una potència molt gran, $A^N$, dividim $N$ entre el període $k$. Si el quocient és $q$ i el residu és $r$, aleshores $N=k\cdot q+r$ i

$$A^N=\left(A^k\right)^q\cdot A^r=I^q\cdot A^r=A^r$$

!!! example "**Exemple 3:** una potència molt gran"
    Calcula $B^{2027}$ si $B=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$.

    * Calculem les primeres potències fins que arribem a la identitat:

    $$\begin{aligned}B^2&=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}0&-1\\1&0\end{pmatrix}=\begin{pmatrix}-1&0\\0&-1\end{pmatrix}=-I\\[6pt]B^4&=B^2\cdot B^2=(-I)(-I)=I\end{aligned}$$

    * El període és $4$. Dividim: $2027=4\cdot506+3$.
    * Per tant,

    $$\begin{aligned}B^{2027}&=\left(B^4\right)^{506}\cdot B^3=B^3\\[3pt]&=B^2\cdot B=-B=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\end{aligned}$$

La matriu $B$ d'aquest exemple, aplicada a un vector del pla, el gira $90^\circ$. Quatre girs de $90^\circ$ fan una volta completa: per això $B^4=I$.

## Matrius idempotents i nilpotents

Hi ha dos casos més en què les potències són molt fàcils de calcular.

!!! abstract "Definició: matriu idempotent i matriu nilpotent"
    Sigui $A$ una matriu quadrada.

    * $A$ és **idempotent** si $A^2=A$. Aleshores $A^3=A^2\cdot A=A\cdot A=A$ i, en general, $A^n=A$ per a tot $n\geq1$.
    * $A$ és **nilpotent** si alguna potència seva és la matriu nul·la. Si $k$ és el nombre natural més petit amb $A^k=O$, diem que $A$ és nilpotent d'**ordre** $k$, i aleshores $A^n=O$ per a tot $n\geq k$.

!!! example "**Exemple 4:** una matriu idempotent"
    Comprova que $A=\begin{pmatrix}2&-1\\2&-1\end{pmatrix}$ és idempotent.

    $$\begin{aligned}A^2&=\begin{pmatrix}2&-1\\2&-1\end{pmatrix}\begin{pmatrix}2&-1\\2&-1\end{pmatrix}\\[6pt]&=\begin{pmatrix}4-2&-2+1\\4-2&-2+1\end{pmatrix}=\begin{pmatrix}2&-1\\2&-1\end{pmatrix}\end{aligned}$$

    **$A^2=A$**, i per tant $A^n=A$ per a tot $n\geq1$.

!!! example "**Exemple 5:** una matriu nilpotent"
    Comprova que $N=\begin{pmatrix}0&1&2\\0&0&3\\0&0&0\end{pmatrix}$ és nilpotent i troba'n l'ordre.

    $$\begin{aligned}N^2&=\begin{pmatrix}0&1&2\\0&0&3\\0&0&0\end{pmatrix}\begin{pmatrix}0&1&2\\0&0&3\\0&0&0\end{pmatrix}=\begin{pmatrix}0&0&3\\0&0&0\\0&0&0\end{pmatrix}\\[6pt]N^3&=N^2\cdot N=\begin{pmatrix}0&0&3\\0&0&0\\0&0&0\end{pmatrix}\begin{pmatrix}0&1&2\\0&0&3\\0&0&0\end{pmatrix}=O\end{aligned}$$

    **$N$ és nilpotent d'ordre $3$**: $N^2\neq O$ però $N^3=O$. A cada potència, els elements no nuls «pugen» una diagonal fins que desapareixen.

## Taula resum

| Cas | Com és $A^n$ |
|:--|:--|
| Patró en els elements | calcular $A^2$, $A^3$… i deduir la fórmula |
| Diagonal | elevar cada element de la diagonal |
| Cíclica ($A^k=I$) | $A^N=A^r$, amb $r$ el residu de $N$ entre $k$ |
| Idempotent ($A^2=A$) | $A^n=A$ |
| Nilpotent ($A^k=O$) | $A^n=O$ per a $n\geq k$ |

A l'apartat següent associarem a cada matriu quadrada un nombre, el **determinant**, que ens dirà, entre altres coses, si la matriu té inversa.
