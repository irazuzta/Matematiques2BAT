# La matriu inversa

Amb els nombres reals, l'equació $3x=6$ es resol multiplicant els dos membres per l'invers de $3$: $x=3^{-1}\cdot6=2$. L'invers de $p$ és el nombre $p^{-1}=\dfrac1p$, que compleix $p\cdot p^{-1}=1$, i existeix per a tots els nombres excepte el $0$. Amb les matrius quadrades, la matriu identitat fa el paper del $1$: $A\cdot I=I\cdot A=A$. Ens preguntem, doncs, si per a una matriu $A$ hi ha una matriu que multiplicada per $A$ doni $I$. Veurem que de vegades sí i de vegades no, i que el determinant és qui ho decideix.

## Definició i existència

!!! abstract "Definició: matriu inversa"
    Una matriu quadrada $A$ d'ordre $n$ és **invertible** (o **regular**) si existeix una matriu $A^{-1}$, també d'ordre $n$, tal que

    $$A\cdot A^{-1}=A^{-1}\cdot A=I_n$$

    La matriu $A^{-1}$ és la **inversa** d'$A$. Si $A$ no té inversa, diem que és **singular**.

Si una matriu té inversa, aquesta és única. Per comprovar que una matriu $B$ és la inversa d'$A$, n'hi ha prou de comprovar que $A\cdot B=I$: per a matrius quadrades, aleshores també es compleix $B\cdot A=I$.

!!! example "**Exemple 1:** comprovar una inversa"
    Comprova que $B=\begin{pmatrix}3&-5\\-1&2\end{pmatrix}$ és la inversa d'$A=\begin{pmatrix}2&5\\1&3\end{pmatrix}$.

    $$A\cdot B=\begin{pmatrix}6-5&-10+10\\3-3&-5+6\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}=I$$

    **Per tant, $B=A^{-1}$.**

No totes les matrius no nul·les tenen inversa. Si $A\cdot A^{-1}=I$, per la propietat del determinant d'un producte, $\lvert A\rvert\cdot\lvert A^{-1}\rvert=\lvert I\rvert=1$, i això és impossible si $\lvert A\rvert=0$. El recíproc també és cert, i ho veurem en construir la inversa amb la fórmula dels adjunts.

!!! tip "Teorema: existència de la matriu inversa"
    Una matriu quadrada $A$ té inversa si i només si el seu determinant és diferent de zero:

    $$A\ \text{és invertible}\ \Leftrightarrow\ \lvert A\rvert\neq0$$

    A més, en aquest cas, $\lvert A^{-1}\rvert=\dfrac{1}{\lvert A\rvert}$.

!!! example "**Exemple 2:** inversa amb un paràmetre"
    Per a quins valors de $k$ és invertible la matriu $M=\begin{pmatrix}1&0&k\\0&1&0\\1&0&2\end{pmatrix}$?

    * Per Sarrus: $\lvert M\rvert=(2+0+0)-(k+0+0)=2-k$.
    * $\lvert M\rvert=0\ \Leftrightarrow\ k=2$.

    **$M$ és invertible per a tot $k\neq2$**; per a $k=2$ és singular.

## Càlcul per un sistema d'equacions

La manera més directa de trobar la inversa és escriure-la amb incògnites i imposar la definició $A\cdot A^{-1}=I$.

!!! example "**Exemple 3:** inversa per un sistema"
    Troba la inversa d'$A=\begin{pmatrix}1&2\\0&1\end{pmatrix}$.

    * Escrivim $A^{-1}=\begin{pmatrix}x&y\\z&t\end{pmatrix}$ i imposem $A\cdot A^{-1}=I$:

    $$\begin{pmatrix}1&2\\0&1\end{pmatrix}\begin{pmatrix}x&y\\z&t\end{pmatrix}=\begin{pmatrix}x+2z&y+2t\\z&t\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

    * Igualant elements: $z=0$, $t=1$, $x+2z=1$ i $y+2t=0$. Per tant, $x=1$ i $y=-2$.

    $$A^{-1}=\begin{pmatrix}1&-2\\0&1\end{pmatrix}$$

Aquest mètode és còmode per a matrius d'ordre $2$, però per a una d'ordre $3$ caldria resoldre un sistema de $9$ equacions amb $9$ incògnites. Per a aquests casos fem servir un mètode més mecànic, basat en els determinants.

## Càlcul per adjunts

!!! abstract "Definició: menor complementari i adjunt"
    Sigui $A$ una matriu quadrada.

    * El **menor complementari** de l'element $a_{ij}$, $M_{ij}$, és el determinant de la matriu que queda en suprimir la fila $i$ i la columna $j$ d'$A$.
    * L'**adjunt** de l'element $a_{ij}$ és el menor complementari amb un signe que depèn de la posició:

    $$A_{ij}=(-1)^{i+j}\cdot M_{ij}$$

    * La **matriu d'adjunts**, $\operatorname{Adj}(A)$, és la matriu que té a cada posició l'adjunt de l'element corresponent.

El signe $(-1)^{i+j}$ és $+$ quan $i+j$ és parell i $-$ quan és senar. Forma un tauler d'escacs que comença amb $+$:

$$\begin{pmatrix}+&-\\-&+\end{pmatrix}\qquad\begin{pmatrix}+&-&+\\-&+&-\\+&-&+\end{pmatrix}$$

!!! tip "Teorema: fórmula de la matriu inversa"
    Si $\lvert A\rvert\neq0$, la inversa d'$A$ és

    $$A^{-1}=\frac{1}{\lvert A\rvert}\cdot\left(\operatorname{Adj}(A)\right)^t$$

    És a dir: es calcula la matriu d'adjunts, es **transposa** i es divideix cada element pel determinant.

La fórmula mostra per què cal que el determinant sigui diferent de zero: si $\lvert A\rvert=0$, no podem dividir.

??? note "Per què funciona la fórmula"
    L'element $(i,i)$ del producte $A\cdot\left(\operatorname{Adj}(A)\right)^t$ és $a_{i1}A_{i1}+a_{i2}A_{i2}+\dots+a_{in}A_{in}$: la suma dels elements de la fila $i$ multiplicats pels seus adjunts. Aquesta suma és el desenvolupament del determinant per la fila $i$ (ho veurem a l'apartat [Determinants d'ordre n](08_determinants_ordre_n.md)) i val $\lvert A\rvert$.

    L'element $(i,j)$ amb $i\neq j$ és $a_{i1}A_{j1}+\dots+a_{in}A_{jn}$: els elements de la fila $i$ multiplicats pels adjunts de la fila $j$. És el desenvolupament d'un determinant que té la fila $i$ repetida al lloc de la fila $j$; com que té dues files iguals, val $0$. Per tant,

    $$A\cdot\left(\operatorname{Adj}(A)\right)^t=\lvert A\rvert\cdot I$$

    i, dividint per $\lvert A\rvert$, obtenim la fórmula.

!!! example "**Exemple 4:** inversa d'una matriu d'ordre 3"
    Calcula la inversa de $C=\begin{pmatrix}1&0&3\\2&1&0\\0&1&1\end{pmatrix}$.

    **1. Determinant.** Per Sarrus, $\lvert C\rvert=(1+0+6)-(0+0+0)=7\neq0$: la matriu és invertible.

    **2. Matriu d'adjunts.** Per a cada element, suprimim la seva fila i la seva columna, calculem el determinant d'ordre $2$ que queda i hi posem el signe del tauler:

    * Fila 1: $C_{11}=+\begin{vmatrix}1&0\\1&1\end{vmatrix}=1$, $\ C_{12}=-\begin{vmatrix}2&0\\0&1\end{vmatrix}=-2$, $\ C_{13}=+\begin{vmatrix}2&1\\0&1\end{vmatrix}=2$.
    * Fila 2: $C_{21}=-\begin{vmatrix}0&3\\1&1\end{vmatrix}=3$, $\ C_{22}=+\begin{vmatrix}1&3\\0&1\end{vmatrix}=1$, $\ C_{23}=-\begin{vmatrix}1&0\\0&1\end{vmatrix}=-1$.
    * Fila 3: $C_{31}=+\begin{vmatrix}0&3\\1&0\end{vmatrix}=-3$, $\ C_{32}=-\begin{vmatrix}1&3\\2&0\end{vmatrix}=6$, $\ C_{33}=+\begin{vmatrix}1&0\\2&1\end{vmatrix}=1$.

    $$\operatorname{Adj}(C)=\begin{pmatrix}1&-2&2\\3&1&-1\\-3&6&1\end{pmatrix}$$

    **3. Transposada.** Les files passen a ser columnes:

    $$\left(\operatorname{Adj}(C)\right)^t=\begin{pmatrix}1&3&-3\\-2&1&6\\2&-1&1\end{pmatrix}$$

    **4. Dividim pel determinant.**

    $$C^{-1}=\frac17\begin{pmatrix}1&3&-3\\-2&1&6\\2&-1&1\end{pmatrix}$$

    **Comprovació:** la primera fila de $C$ per la primera columna de la matriu és $1\cdot1+0\cdot(-2)+3\cdot2=7$, i dividit per $7$ dona $1$. Fent la resta de productes, s'obté $C\cdot C^{-1}=I$.

!!! note "Deixa el factor fora"
    Quan el determinant no és $\pm1$, és més clar deixar la inversa com $\frac{1}{\lvert A\rvert}$ per una matriu d'enters, com a l'exemple anterior, que escriure-la amb fraccions a cada element. Els càlculs posteriors (com multiplicar-la per una altra matriu) també són més fàcils.

### La fórmula ràpida per a matrius d'ordre 2

Si apliquem el mètode dels adjunts a una matriu d'ordre $2$, $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, cada menor complementari és un sol element: $A_{11}=d$, $A_{12}=-c$, $A_{21}=-b$ i $A_{22}=a$. Transposant i dividint pel determinant:

!!! tip "Propietat: inversa d'una matriu d'ordre 2"
    Si $ad-bc\neq0$,

    $$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$$

    És a dir: s'intercanvien els elements de la diagonal principal, es canvia el signe dels de la diagonal secundària i es divideix pel determinant.

!!! example "**Exemple 5:** la fórmula ràpida"
    Calcula la inversa d'$A=\begin{pmatrix}4&3\\2&2\end{pmatrix}$.

    $\lvert A\rvert=8-6=2$, i per tant

    $$A^{-1}=\frac12\begin{pmatrix}2&-3\\-2&4\end{pmatrix}=\begin{pmatrix}1&-\frac32\\-1&2\end{pmatrix}$$

## Propietats de la inversa

!!! tip "Propietat: propietats de la matriu inversa"
    Siguin $A$ i $B$ matrius invertibles del mateix ordre i $k\neq0$ un nombre real.

    1. $\left(A^{-1}\right)^{-1}=A$.
    2. $(A\cdot B)^{-1}=B^{-1}\cdot A^{-1}$ (l'ordre s'inverteix).
    3. $\left(A^t\right)^{-1}=\left(A^{-1}\right)^t$.
    4. $(k\cdot A)^{-1}=\dfrac1k\cdot A^{-1}$.
    5. $\lvert A^{-1}\rvert=\dfrac{1}{\lvert A\rvert}$.

La propietat 2 es comprova directament: $(A\cdot B)\cdot\left(B^{-1}\cdot A^{-1}\right)=A\cdot\left(B\cdot B^{-1}\right)\cdot A^{-1}=A\cdot I\cdot A^{-1}=I$. És com posar-se i treure's els mitjons i les sabates: per desfer-ho, es treu primer el que s'ha posat últim.

!!! warning "Compte: no hi ha inversa de la suma"
    En general, $(A+B)^{-1}\neq A^{-1}+B^{-1}$. Fins i tot pot passar que $A$ i $B$ siguin invertibles i $A+B$ no ho sigui: per exemple, $I+(-I)=O$.

!!! example "**Exemple 6:** determinants i inverses"
    $A$ i $B$ són matrius d'ordre $3$ amb $\lvert A\rvert=5$ i $\lvert B\rvert=-2$. Calcula $\lvert A^{-1}\rvert$ i $\lvert(A\cdot B)^{-1}\rvert$.

    * $\lvert A^{-1}\rvert=\dfrac{1}{\lvert A\rvert}=\dfrac15=0{,}2$.
    * $\lvert(A\cdot B)^{-1}\rvert=\dfrac{1}{\lvert A\rvert\cdot\lvert B\rvert}=\dfrac{1}{5\cdot(-2)}=-\dfrac{1}{10}$.

    No cal calcular cap inversa: n'hi ha prou amb les propietats.

## Taula resum

| Pas | Què es fa |
|:--|:--|
| 1. Determinant | si $\lvert A\rvert=0$, no hi ha inversa |
| 2. Adjunts | $A_{ij}=(-1)^{i+j}M_{ij}$, amb el tauler de signes |
| 3. Transposar | $\left(\operatorname{Adj}(A)\right)^t$ |
| 4. Dividir | $A^{-1}=\dfrac{1}{\lvert A\rvert}\left(\operatorname{Adj}(A)\right)^t$ |
| Comprovar | $A\cdot A^{-1}=I$ |

Amb la matriu inversa podrem aïllar la incògnita en equacions en què la incògnita és una matriu. És el que farem a l'apartat següent.
