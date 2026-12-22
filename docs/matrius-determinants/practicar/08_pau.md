# Exercicis inspirats en les PAU

Exercicis 52–63. Són qüestions de les proves d'accés a la universitat de Catalunya, copiades literalment. Sota el títol de cada exercici hi ha la convocatòria i la puntuació. Intenta resoldre'ls abans de desplegar-ne la solució.

### Exercici 52

*PAU 2021, juny, sèrie 2, qüestió 5* · [2,5 punts]

- **a)** Donada la matriu $A=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix}$, resoleu l'equació matricial $A^2X=A-3I$, en què $I$ és la matriu identitat. [1,25 punts]
- **b)** Una matriu quadrada $M$ satisfà que $M^3-3M^2+3M-I=0$, en què $I$ és la matriu identitat. Justifiqueu que $M$ és invertible i expresseu la inversa de $M$ en funció de les matrius $M$ i $I$. [1,25 punts]

??? note "Mostra la solució"

    **a)** Calculem les primeres potències d'$A$:

    $$A^2=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix},\qquad A^3=A^2\cdot A=I$$

    Com que $A^2\cdot A=I$, la inversa d'$A^2$ és $A$. Multiplicant l'equació per $A$ per l'esquerra:

    $$X=A(A-3I)=A^2-3A=\begin{pmatrix}0&1&-3\\-3&0&1\\1&-3&0\end{pmatrix}$$

    També es pot fer calculant $\left(A^2\right)^{-1}$ pel mètode dels adjunts ($\lvert A^2\rvert=1$), però l'observació $A^3=I$ estalvia els càlculs.

    **b)** Aïllem la identitat i traiem factor comú $M$:

    $$\begin{gathered}M^3-3M^2+3M=I\\[3pt]\Rightarrow\ M\left(M^2-3M+3I\right)=I\end{gathered}$$

    El factor també es pot treure per la dreta, $\left(M^2-3M+3I\right)M=I$. Per tant, **$M$ és invertible i $M^{-1}=M^2-3M+3I$**.

### Exercici 53

*PAU 2021, juny, sèrie 5, qüestió 1* · [2,5 punts]

Considereu les matrius $A=\begin{pmatrix}2&1\\-3&4\end{pmatrix}$, $B=\begin{pmatrix}1&1\\1&0\end{pmatrix}$ i $C=\begin{pmatrix}5&1\\0&7\end{pmatrix}$.

- **a)** Raoneu que la matriu $B$ és invertible i després calculeu $B^{-1}$. [1,25 punts]
- **b)** Calculeu la matriu $X$ que satisfà la igualtat $A+B\cdot X=C\cdot A$. [1,25 punts]

??? note "Mostra la solució"

    **a)** $\lvert B\rvert=0-1=-1\neq0$, i per tant $B$ és invertible. Amb la fórmula per a ordre $2$:

    $$B^{-1}=\frac{1}{-1}\begin{pmatrix}0&-1\\-1&1\end{pmatrix}=\begin{pmatrix}0&1\\1&-1\end{pmatrix}$$

    **b)** Aïllem: $BX=CA-A$, i multiplicant per $B^{-1}$ per l'esquerra, $X=B^{-1}(CA-A)$.

    $$CA=\begin{pmatrix}5&1\\0&7\end{pmatrix}\begin{pmatrix}2&1\\-3&4\end{pmatrix}=\begin{pmatrix}7&9\\-21&28\end{pmatrix}$$

    $$CA-A=\begin{pmatrix}5&8\\-18&24\end{pmatrix}$$

    $$X=\begin{pmatrix}0&1\\1&-1\end{pmatrix}\begin{pmatrix}5&8\\-18&24\end{pmatrix}=\begin{pmatrix}-18&24\\23&-16\end{pmatrix}$$

### Exercici 54

*PAU 2021, setembre, sèrie 1, qüestió 5* · [2,5 punts]

Sigui la matriu $A=\begin{pmatrix}a&a&0\\2&a+1&a-1\\2a+1&0&-a-3\end{pmatrix}$, en què $a$ és un paràmetre real.

- **a)** Trobeu per a quins valors de $a$ la matriu $A$ és invertible. [1 punt]
- **b)** Comproveu que, per al cas $a=3$, la matriu $A$ és invertible i resoleu l'equació matricial $AX=B-3I$, en què $B$ és la matriu $B=\begin{pmatrix}6&3&3\\2&5&2\\1&1&4\end{pmatrix}$. [1,5 punts]

??? note "Mostra la solució"

    **a)** Per Sarrus:

    * Productes amb signe $+$: $\ a(a+1)(-a-3)+a(a-1)(2a+1)+0=-a^3-4a^2-3a+2a^3-a^2-a$.
    * Productes amb signe $-$: $\ 0+0+2a(-a-3)=-2a^2-6a$.

    $$\begin{aligned}\lvert A\rvert&=a^3-5a^2-4a+2a^2+6a\\[3pt]&=a^3-3a^2+2a=a(a-1)(a-2)\end{aligned}$$

    **$A$ és invertible si i només si $a\neq0$, $a\neq1$ i $a\neq2$.**

    **b)** Per a $a=3$, $\lvert A\rvert=3\cdot2\cdot1=6\neq0$, i per tant $A$ és invertible. La matriu i el segon membre són

    $$A=\begin{pmatrix}3&3&0\\2&4&2\\7&0&-6\end{pmatrix},\qquad B-3I=\begin{pmatrix}3&3&3\\2&2&2\\1&1&1\end{pmatrix}$$

    $X=A^{-1}(B-3I)$. Calculant els adjunts:

    $$A^{-1}=\frac16\begin{pmatrix}-24&18&6\\26&-18&-6\\-28&21&6\end{pmatrix}$$

    Les tres columnes de $B-3I$ són iguals, $(3,2,1)$, i per tant les tres columnes d'$X$ també ho seran:

    $$\frac16\begin{pmatrix}-72+36+6\\78-36-6\\-84+42+6\end{pmatrix}=\frac16\begin{pmatrix}-30\\36\\-36\end{pmatrix}=\begin{pmatrix}-5\\6\\-6\end{pmatrix}$$

    $$X=\begin{pmatrix}-5&-5&-5\\6&6&6\\-6&-6&-6\end{pmatrix}$$

### Exercici 55

*PAU 2022, juny, sèrie 2, qüestió 5* · [2,5 punts]

Sigui la matriu $X=\begin{pmatrix}a&1&0\\0&b&1\\0&0&c\end{pmatrix}$, que depèn dels paràmetres $a$, $b$ i $c$.

- **a)** Calculeu les matrius $X$ tals que $X^2=\begin{pmatrix}1&0&1\\0&1&0\\0&0&1\end{pmatrix}$. [1,5 punts]
- **b)** Determineu els valors de $a$, $b$ i $c$ perquè la matriu inversa de $X$ sigui $X^{-1}=\begin{pmatrix}\frac12&-\frac12&-\frac12\\0&1&1\\0&0&-1\end{pmatrix}$. [1 punt]

??? note "Mostra la solució"

    **a)** Calculem $X^2$:

    $$X^2=\begin{pmatrix}a^2&a+b&1\\0&b^2&b+c\\0&0&c^2\end{pmatrix}$$

    Igualant amb la matriu donada: $a^2=b^2=c^2=1$, $a+b=0$ i $b+c=0$. Per tant, $b=-a$ i $c=-b=a$, amb $a=\pm1$:

    $$X=\begin{pmatrix}1&1&0\\0&-1&1\\0&0&1\end{pmatrix}\quad\text{o}\quad X=\begin{pmatrix}-1&1&0\\0&1&1\\0&0&-1\end{pmatrix}$$

    **b)** Imposem $X\cdot X^{-1}=I$:

    $$\begin{gathered}X\cdot X^{-1}=\begin{pmatrix}\frac a2&-\frac a2+1&-\frac a2+1\\0&b&b-1\\0&0&-c\end{pmatrix}\\[6pt]=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}\end{gathered}$$

    D'aquí, $a=2$, $b=1$ i $c=-1$, que també fan zero els elements de fora de la diagonal. **$a=2$, $b=1$, $c=-1$.**

### Exercici 56

*PAU 2022, juny, sèrie 5, qüestió 1* · [2,5 punts]

Siguin les matrius $C=\begin{pmatrix}-1&1\\-1&0\end{pmatrix}$ i $A=\begin{pmatrix}2&0\\3&-1\end{pmatrix}$.

- **a)** Comproveu que $C^3=I_2$, en què $I_2$ és la matriu identitat d'ordre $2$, i deduïu que la matriu $C$ és invertible i que $C^{-1}=C^2$. Calculeu $C^{2022}$. [1,5 punts]
- **b)** Resoleu l'equació matricial $C\cdot X=A-2I_2$. [1 punt]

??? note "Mostra la solució"

    **a)** Calculem les potències:

    $$\begin{aligned}C^2&=\begin{pmatrix}-1&1\\-1&0\end{pmatrix}\begin{pmatrix}-1&1\\-1&0\end{pmatrix}=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}\\[6pt]C^3&=C^2\cdot C=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}\begin{pmatrix}-1&1\\-1&0\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}\end{aligned}$$

    Com que $C\cdot C^2=C^2\cdot C=C^3=I_2$, $C$ és invertible i $C^{-1}=C^2$. Com que $2022=3\cdot674$:

    $$C^{2022}=\left(C^3\right)^{674}=I_2$$

    **b)** $X=C^{-1}\left(A-2I_2\right)=C^2\left(A-2I_2\right)$:

    $$X=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}\begin{pmatrix}0&0\\3&-3\end{pmatrix}=\begin{pmatrix}-3&3\\-3&3\end{pmatrix}$$

### Exercici 57

*PAU 2022, setembre, sèrie 3, qüestió 3a* · [1,25 punts]

Considereu la matriu $A=\begin{pmatrix}1&a&3\\2a&5&3a\\7&4a&9\end{pmatrix}$, que depèn del paràmetre $a$. Calculeu el rang de la matriu $A$ per als diferents valors del paràmetre $a$.

??? note "Mostra la solució"

    * Per Sarrus:

    $$\begin{aligned}\lvert A\rvert&=\left(45+21a^2+24a^2\right)-\left(105+12a^2+18a^2\right)\\[6pt]&=15a^2-60=15(a-2)(a+2)\end{aligned}$$

    * **Si $a\neq\pm2$:** $\lvert A\rvert\neq0$ i $\operatorname{rang}(A)=3$.
    * **Si $a=2$:** $A=\begin{pmatrix}1&2&3\\4&5&6\\7&8&9\end{pmatrix}$, amb $\lvert A\rvert=0$ i el menor $\begin{vmatrix}1&2\\4&5\end{vmatrix}=-3\neq0$: $\operatorname{rang}(A)=2$.
    * **Si $a=-2$:** $A=\begin{pmatrix}1&-2&3\\-4&5&-6\\7&-8&9\end{pmatrix}$, amb $\lvert A\rvert=0$ i el menor $\begin{vmatrix}1&-2\\-4&5\end{vmatrix}=-3\neq0$: $\operatorname{rang}(A)=2$.

### Exercici 58

*PAU 2023, juny, sèrie 1, qüestió 2* · [2,5 punts]

Considereu les dues matrius següents:

$$A=\begin{pmatrix}2&-3&-5\\-1&4&5\\1&-3&-4\end{pmatrix}\qquad B=\begin{pmatrix}2&2&0\\-1&-1&0\\1&2&1\end{pmatrix}$$

- **a)** Calculeu les matrius $A\cdot B$ i $B\cdot A$. [1,5 punts]
- **b)** Siguin $C$ i $D$ dues matrius quadrades del mateix ordre que satisfan $C\cdot D=C$ i $D\cdot C=D$. Comproveu que les dues matrius, $C$ i $D$, són idempotents. [1 punt]

*Nota: Una matriu quadrada s'anomena idempotent si coincideix amb el seu quadrat.*

??? note "Mostra la solució"

    **a)** Multiplicant fila per columna:

    $$A\cdot B=\begin{pmatrix}2&-3&-5\\-1&4&5\\1&-3&-4\end{pmatrix}=A$$

    $$B\cdot A=\begin{pmatrix}2&2&0\\-1&-1&0\\1&2&1\end{pmatrix}=B$$

    Per exemple, l'element $(1,1)$ d'$A\cdot B$ és $2\cdot2+(-3)\cdot(-1)+(-5)\cdot1=4+3-5=2$. Fixa't que $A$ i $B$ compleixen les condicions de l'apartat b.

    **b)** Fem servir les dues igualtats i l'associativitat:

    $$\begin{aligned}C^2&=C\cdot C=(C\cdot D)\cdot C\\[3pt]&=C\cdot(D\cdot C)=C\cdot D=C\\[9pt]D^2&=D\cdot D=(D\cdot C)\cdot D\\[3pt]&=D\cdot(C\cdot D)=D\cdot C=D\end{aligned}$$

    **Totes dues són idempotents.** En particular, les matrius $A$ i $B$ de l'apartat a ho són.

### Exercici 59

*PAU 2023, juny, sèrie 5, qüestió 5* · [2,5 punts]

Considereu la família $S$ de matrius de la forma $\begin{pmatrix}a&b\\b&a\end{pmatrix}$, en què $a,b\in\mathbb{R}$.

- **a)** Calculeu $\begin{pmatrix}2&3\\3&2\end{pmatrix}\cdot\begin{pmatrix}2&1\\1&2\end{pmatrix}^{-1}$. [1,25 punts]
- **b)** Trobeu totes les matrius de la família $S$, és a dir, de la forma $A=\begin{pmatrix}a&b\\b&a\end{pmatrix}$, que verifiquin la igualtat $A^2=I$, en què $I$ és la matriu identitat d'ordre $2$. [1,25 punts]

??? note "Mostra la solució"

    **a)** El determinant de la segona matriu és $4-1=3$, i per tant

    $$\begin{pmatrix}2&1\\1&2\end{pmatrix}^{-1}=\frac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$$

    $$\begin{pmatrix}2&3\\3&2\end{pmatrix}\cdot\frac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}=\frac13\begin{pmatrix}1&4\\4&1\end{pmatrix}$$

    El resultat també és de la família $S$.

    **b)** Calculem el quadrat d'una matriu de la família:

    $$A^2=\begin{pmatrix}a&b\\b&a\end{pmatrix}\begin{pmatrix}a&b\\b&a\end{pmatrix}=\begin{pmatrix}a^2+b^2&2ab\\2ab&a^2+b^2\end{pmatrix}$$

    Igualant amb $I$: $a^2+b^2=1$ i $2ab=0$. De la segona, $a=0$ o $b=0$. Si $a=0$, $b=\pm1$; si $b=0$, $a=\pm1$. Hi ha **quatre matrius**:

    $$\begin{gathered}\begin{pmatrix}1&0\\0&1\end{pmatrix},\quad\begin{pmatrix}-1&0\\0&-1\end{pmatrix},\\[6pt]\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad\begin{pmatrix}0&-1\\-1&0\end{pmatrix}\end{gathered}$$

### Exercici 60

*PAU 2023, setembre, sèrie 2, qüestió 1* · [2,5 punts]

Siguin $A=\begin{pmatrix}2&1\\3&2\end{pmatrix}$, $B=\begin{pmatrix}2&-1\\-3&2\end{pmatrix}$ i la matriu identitat d'ordre dos $I=\begin{pmatrix}1&0\\0&1\end{pmatrix}$.

- **a)** Comproveu que $(A-2I)^2=3I$. [0,5 punts]
- **b)** Utilitzant la igualtat de l'apartat anterior, trobeu la matriu inversa de la matriu $A$ en funció de les matrius $A$ i $I$, i comproveu que coincideix amb la matriu $B$. [1,25 punts]
- **c)** Calculeu la matriu $X$ que satisfà la igualtat $A\cdot X=B$. [0,75 punts]

??? note "Mostra la solució"

    **a)** $A-2I=\begin{pmatrix}0&1\\3&0\end{pmatrix}$, i

    $$(A-2I)^2=\begin{pmatrix}0&1\\3&0\end{pmatrix}\begin{pmatrix}0&1\\3&0\end{pmatrix}=\begin{pmatrix}3&0\\0&3\end{pmatrix}=3I$$

    **b)** Desenvolupem el quadrat; $A$ i $I$ commuten, i per tant $(A-2I)^2=A^2-4A+4I$:

    $$\begin{gathered}A^2-4A+4I=3I\\[3pt]\Rightarrow\ A^2-4A=-I\ \Rightarrow\ A(4I-A)=I\end{gathered}$$

    Per tant, $A^{-1}=4I-A=\begin{pmatrix}4-2&-1\\-3&4-2\end{pmatrix}=\begin{pmatrix}2&-1\\-3&2\end{pmatrix}=B$.

    **c)** $X=A^{-1}B=B\cdot B$:

    $$X=\begin{pmatrix}2&-1\\-3&2\end{pmatrix}\begin{pmatrix}2&-1\\-3&2\end{pmatrix}=\begin{pmatrix}7&-4\\-12&7\end{pmatrix}$$

### Exercici 61

*PAU 2024, juny, sèrie 5, qüestió 2* · [2,5 punts]

Considereu les matrius $P=\begin{pmatrix}2&1&-1\\2&1&0\\1&0&1\end{pmatrix}$, $Q=\begin{pmatrix}2&2&2\\2&2&2\\2&2&2\end{pmatrix}$ i $R=\begin{pmatrix}1&2&3\\1&1&1\\3&2&1\end{pmatrix}$.

- **a)** Decidiu si la matriu $P$ és invertible i, en cas de ser-ho, calculeu la seva inversa. Expliqueu detalladament el procediment seguit. [1,25 punts]
- **b)** Calculeu una matriu $X$ de $3$ files i $3$ columnes que compleixi $PX+Q=2R$. [1,25 punts]

??? note "Mostra la solució"

    **a)** Per Sarrus, $\lvert P\rvert=(2+0+0)-(-1+0+2)=1\neq0$: $P$ és invertible. Calculem els adjunts:

    * Fila 1: $P_{11}=+\begin{vmatrix}1&0\\0&1\end{vmatrix}=1$, $\ P_{12}=-\begin{vmatrix}2&0\\1&1\end{vmatrix}=-2$, $\ P_{13}=+\begin{vmatrix}2&1\\1&0\end{vmatrix}=-1$.
    * Fila 2: $P_{21}=-\begin{vmatrix}1&-1\\0&1\end{vmatrix}=-1$, $\ P_{22}=+\begin{vmatrix}2&-1\\1&1\end{vmatrix}=3$, $\ P_{23}=-\begin{vmatrix}2&1\\1&0\end{vmatrix}=1$.
    * Fila 3: $P_{31}=+\begin{vmatrix}1&-1\\1&0\end{vmatrix}=1$, $\ P_{32}=-\begin{vmatrix}2&-1\\2&0\end{vmatrix}=-2$, $\ P_{33}=+\begin{vmatrix}2&1\\2&1\end{vmatrix}=0$.

    Transposant la matriu d'adjunts i dividint per $\lvert P\rvert=1$:

    $$P^{-1}=\begin{pmatrix}1&-1&1\\-2&3&-2\\-1&1&0\end{pmatrix}$$

    **b)** Aïllem: $PX=2R-Q$, i per tant $X=P^{-1}(2R-Q)$.

    $$2R-Q=\begin{pmatrix}0&2&4\\0&0&0\\4&2&0\end{pmatrix}$$

    $$\begin{aligned}X&=\begin{pmatrix}1&-1&1\\-2&3&-2\\-1&1&0\end{pmatrix}\begin{pmatrix}0&2&4\\0&0&0\\4&2&0\end{pmatrix}\\[6pt]&=\begin{pmatrix}4&4&4\\-8&-8&-8\\0&-2&-4\end{pmatrix}\end{aligned}$$

### Exercici 62

*PAU 2025, juny, sèrie 4, exercici 4 (opció B)* · [2,5 punts]

Considereu les matrius $A=\begin{pmatrix}a&0\\1&a^2\end{pmatrix}$, on $a$ és un paràmetre real, i $B=\begin{pmatrix}2&0\\1&4\end{pmatrix}$.

- **a)** Trobeu els valors de $a$ que fan que les matrius $A$ i $B$ commutin. (Dues matrius $A$ i $B$ commuten si $AB=BA$.) [0,75 punts]
- **b)** Trobeu els valors de $a$ per als quals la matriu $A$ és invertible. [0,75 punts]
- **c)** Trobeu els valors de $a$ per als quals $A^{-1}=A$. [1 punt]

??? note "Mostra la solució"

    **a)** Calculem els dos productes:

    $$AB=\begin{pmatrix}2a&0\\2+a^2&4a^2\end{pmatrix},\qquad BA=\begin{pmatrix}2a&0\\a+4&4a^2\end{pmatrix}$$

    Només difereixen en l'element $(2,1)$. Cal que $2+a^2=a+4$, és a dir, $a^2-a-2=0$: **$a=2$ o $a=-1$**.

    **b)** $\lvert A\rvert=a\cdot a^2-0=a^3$, que només s'anul·la per a $a=0$. **$A$ és invertible si i només si $a\neq0$.**

    **c)** Si $A^{-1}=A$, multiplicant per $A$ obtenim $A^2=I$ (i, recíprocament, si $A^2=I$, aleshores $A^{-1}=A$):

    $$A^2=\begin{pmatrix}a^2&0\\a+a^2&a^4\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

    Cal que $a^2=1$, $a^4=1$ i $a+a^2=a(1+a)=0$. L'única solució comuna és **$a=-1$**.

### Exercici 63

*PAU 2026, juny, sèrie 5, exercicis 2.1 i 2.2* · [0,75 punts + 0,75 punts]

Considereu les matrius $M=\begin{pmatrix}3&3&0\\k-1&-1&-1\end{pmatrix}$ i $N=\begin{pmatrix}3&1\\k-1&0\\0&2\end{pmatrix}$, on $k$ és un nombre real qualsevol.

- **2.1.** Calculeu els valors de $k$ per als quals $MN$ és invertible.
- **2.2.** Calculeu els valors de $k$ per als quals $NM$ és invertible.

??? note "Mostra la solució"

    **2.1.** $M$ és $2\times3$ i $N$ és $3\times2$: $MN$ és una matriu $2\times2$.

    $$\begin{aligned}MN&=\begin{pmatrix}9+3(k-1)&3\\3(k-1)-(k-1)&(k-1)-2\end{pmatrix}\\[6pt]&=\begin{pmatrix}3k+6&3\\2k-2&k-3\end{pmatrix}\end{aligned}$$

    $$\begin{aligned}\lvert MN\rvert&=(3k+6)(k-3)-3(2k-2)\\[3pt]&=3k^2-9k-12=3(k-4)(k+1)\end{aligned}$$

    **$MN$ és invertible si i només si $k\neq4$ i $k\neq-1$.**

    **2.2.** Ara $NM$ és una matriu $3\times3$:

    $$NM=\begin{pmatrix}k+8&8&-1\\3k-3&3k-3&0\\2k-2&-2&-2\end{pmatrix}$$

    Desenvolupant, el determinant val $0$ per a tot $k$. Hi ha una raó general: el rang d'un producte no pot superar el rang de cap dels factors, i $N$ només té $2$ columnes, de manera que $\operatorname{rang}(NM)\leq2<3$. **$NM$ no és invertible per a cap valor de $k$.**
