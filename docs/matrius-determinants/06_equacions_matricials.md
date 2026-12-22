# Equacions matricials

Una **equació matricial** és una igualtat entre matrius en què la incògnita és una matriu, que normalment s'anomena $X$. Les resolem com les equacions de primer grau: aïllant la incògnita. Però hi ha dues diferències importants amb els nombres: no podem dividir per una matriu, sinó que multipliquem per la seva inversa, i com que el producte no és commutatiu, cal vigilar si multipliquem per l'esquerra o per la dreta. És un dels tipus d'exercici més habituals de les PAU.

## Equacions del tipus AX = B i XA = B

Si $A$ és invertible, multipliquem els dos membres d'$AX=B$ **per l'esquerra** per $A^{-1}$:

$$A^{-1}AX=A^{-1}B\ \Rightarrow\ IX=A^{-1}B\ \Rightarrow\ X=A^{-1}B$$

Si l'equació és $XA=B$, la $A$ és a la dreta de la $X$, i per eliminar-la hem de multiplicar **per la dreta**:

$$XAA^{-1}=BA^{-1}\ \Rightarrow\ X=BA^{-1}$$

!!! tip "Propietat: resolució d'AX = B i XA = B"
    Si $A$ és una matriu quadrada invertible:

    $$\begin{gathered}AX=B\ \Leftrightarrow\ X=A^{-1}B\\[6pt]XA=B\ \Leftrightarrow\ X=BA^{-1}\end{gathered}$$

    La inversa es col·loca **al mateix costat** on era $A$ respecte de la $X$.

!!! warning "Compte: no es pot «passar dividint»"
    Escriure $X=\dfrac BA$ no té sentit, i $A^{-1}B$ i $BA^{-1}$ són, en general, matrius diferents. A més, quan es multiplica un membre per una matriu, cal multiplicar l'altre membre **pel mateix costat**.

!!! example "**Exemple 1:** una equació AX = B"
    Resol $AX=B$ amb $A=\begin{pmatrix}2&1\\3&2\end{pmatrix}$ i $B=\begin{pmatrix}1&0\\2&1\end{pmatrix}$.

    * $\lvert A\rvert=4-3=1\neq0$, i per la fórmula de les matrius d'ordre $2$, $A^{-1}=\begin{pmatrix}2&-1\\-3&2\end{pmatrix}$.
    * $X=A^{-1}B$:

    $$X=\begin{pmatrix}2&-1\\-3&2\end{pmatrix}\begin{pmatrix}1&0\\2&1\end{pmatrix}=\begin{pmatrix}0&-1\\1&2\end{pmatrix}$$

!!! example "**Exemple 2:** la mateixa equació amb la X a l'altre costat"
    Resol $XA=B$ amb les mateixes matrius.

    $$X=BA^{-1}=\begin{pmatrix}1&0\\2&1\end{pmatrix}\begin{pmatrix}2&-1\\-3&2\end{pmatrix}=\begin{pmatrix}2&-1\\1&0\end{pmatrix}$$

    **La solució és diferent de la de l'exemple 1**: canviar la $X$ de costat canvia l'equació.

Abans de resoldre, convé comprovar que les dimensions quadren. Si $A$ és d'ordre $n$ i $B$ és de dimensió $n\times p$, l'equació $AX=B$ té sentit, i $X=A^{-1}B$ és de dimensió $n\times p$. En canvi, $XA=B$ necessitaria que $B$ tingués $n$ columnes.

## Equacions més complicades

Quan l'equació té més termes, primer **agrupem** els termes amb $X$ en un membre i la resta a l'altre, com en una equació de primer grau. Després **traiem factor comú** la $X$, pel costat on és, i finalment multipliquem per la inversa.

!!! warning "Compte: el factor comú amb la identitat"
    $AX+X=AX+IX=(A+I)X$. **No** és $(A+1)X$: no es pot sumar un nombre a una matriu. I si la $X$ és a l'esquerra, el factor comú també: $XA+X=X(A+I)$.

!!! example "**Exemple 3:** treure factor comú"
    Resol $AX+2X=C$ amb $A=\begin{pmatrix}1&1\\2&0\end{pmatrix}$ i $C=\begin{pmatrix}4&0\\8&4\end{pmatrix}$.

    * Traiem factor comú per l'esquerra: $(A+2I)X=C$, amb

    $$A+2I=\begin{pmatrix}3&1\\2&2\end{pmatrix},\qquad\lvert A+2I\rvert=6-2=4\neq0$$

    * $(A+2I)^{-1}=\dfrac14\begin{pmatrix}2&-1\\-2&3\end{pmatrix}$, i per tant

    $$\begin{aligned}X&=\frac14\begin{pmatrix}2&-1\\-2&3\end{pmatrix}\begin{pmatrix}4&0\\8&4\end{pmatrix}\\[6pt]&=\frac14\begin{pmatrix}0&-4\\16&12\end{pmatrix}=\begin{pmatrix}0&-1\\4&3\end{pmatrix}\end{aligned}$$

!!! example "**Exemple 4:** una equació d'ordre 3"
    Resol $AX+B=I$, amb $A=\begin{pmatrix}1&0&0\\1&1&0\\0&1&1\end{pmatrix}$ i $B=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix}$.

    * Aïllem: $AX=I-B$, i per tant $X=A^{-1}(I-B)$.
    * $A$ és triangular inferior: per Sarrus, $\lvert A\rvert=1$. Els adjunts són

    $$\begin{gathered}\operatorname{Adj}(A)=\begin{pmatrix}1&-1&1\\0&1&-1\\0&0&1\end{pmatrix}\\[6pt]\Rightarrow\ A^{-1}=\begin{pmatrix}1&0&0\\-1&1&0\\1&-1&1\end{pmatrix}\end{gathered}$$

    * Finalment,

    $$\begin{aligned}X&=\begin{pmatrix}1&0&0\\-1&1&0\\1&-1&1\end{pmatrix}\begin{pmatrix}1&0&-1\\-1&1&0\\0&-1&1\end{pmatrix}\\[6pt]&=\begin{pmatrix}1&0&-1\\-2&1&1\\2&-2&0\end{pmatrix}\end{aligned}$$

## Equacions sense inversa

Si la matriu que multiplica la $X$ no és invertible, o si la incògnita apareix pels dos costats (com a $AX=XA$), no podem aïllar-la. Aleshores escrivim la $X$ amb incògnites numèriques, fem les operacions i igualem els elements homòlegs. Obtenim un sistema d'equacions.

!!! example "**Exemple 5:** les matrius que commuten amb una matriu donada"
    Troba totes les matrius $X$ d'ordre $2$ que commuten amb $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$.

    * Escrivim $X=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ i calculem els dos productes:

    $$AX=\begin{pmatrix}a+c&b+d\\c&d\end{pmatrix}\qquad XA=\begin{pmatrix}a&a+b\\c&c+d\end{pmatrix}$$

    * Igualem els elements homòlegs: $a+c=a$, $b+d=a+b$, $c=c$ i $d=c+d$. D'aquí, $c=0$ i $d=a$.

    **Les matrius que commuten amb $A$ són les de la forma $X=\begin{pmatrix}a&b\\0&a\end{pmatrix}$**, amb $a$ i $b$ qualssevol.

## Sistemes d'equacions matricials

Quan hi ha dues incògnites matricials, $X$ i $Y$, i dues equacions, el sistema es resol per reducció o per substitució, com amb nombres. Només cal recordar que els nombres que multipliquen les matrius es poden moure lliurement, però les matrius no.

!!! example "**Exemple 6:** un sistema per reducció"
    Resol el sistema

    $$\left\{\begin{aligned}2X+Y&=\begin{pmatrix}3&0\\6&3\end{pmatrix}\\[3pt]X-Y&=\begin{pmatrix}0&3\\0&0\end{pmatrix}\end{aligned}\right.$$

    * Sumant les dues equacions, la $Y$ desapareix:

    $$3X=\begin{pmatrix}3&3\\6&3\end{pmatrix}\ \Rightarrow\ X=\begin{pmatrix}1&1\\2&1\end{pmatrix}$$

    * De la segona equació, $Y=X-\begin{pmatrix}0&3\\0&0\end{pmatrix}=\begin{pmatrix}1&-2\\2&1\end{pmatrix}$.

## La inversa a partir d'una igualtat

De vegades sabem que una matriu compleix una igualtat amb les seves potències, com $A^2-3A+2I=O$, i volem saber si és invertible sense conèixer-la. La idea és aïllar la identitat i treure factor comú l'$A$.

!!! example "**Exemple 7:** la inversa sense calcular cap determinant"
    Una matriu quadrada $A$ compleix $A^2-3A+2I=O$. Justifica que és invertible i expressa $A^{-1}$ en funció d'$A$ i d'$I$.

    * Aïllem la identitat: $A^2-3A=-2I$.
    * Traiem factor comú $A$: $A(A-3I)=-2I$.
    * Dividim per $-2$:

    $$A\cdot\frac{3I-A}{2}=I$$

    **Per tant, $A$ és invertible i $A^{-1}=\dfrac12(3I-A)$.** També es compleix en l'altre ordre, $\dfrac{3I-A}{2}\cdot A=I$, perquè $A$ commuta amb ella mateixa i amb $I$.

## Taula resum

| Equació | Solució (si les inverses existeixen) |
|:--|:--|
| $AX=B$ | $X=A^{-1}B$ |
| $XA=B$ | $X=BA^{-1}$ |
| $AX+B=C$ | $X=A^{-1}(C-B)$ |
| $AX+kX=C$ | $X=(A+kI)^{-1}C$ |
| $AXB=C$ | $X=A^{-1}CB^{-1}$ |
| Sense inversa, o $AX=XA$ | $X$ amb incògnites i igualar elements |

A l'apartat següent estudiarem el **rang** d'una matriu, que generalitza la idea de determinant no nul a matrius de qualsevol dimensió.
