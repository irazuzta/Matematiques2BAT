# Operacions amb matrius

A l'apartat anterior hem vist que una matriu és una taula de nombres. Ara aprendrem a operar-hi. La suma i el producte per un nombre es fan element a element, com era d'esperar. El producte de dues matrius, en canvi, es fa d'una manera menys evident, que respon a una necessitat pràctica: combinar quantitats amb preus, o aplicar una transformació darrere d'una altra. És l'operació més important del tema.

## Suma i resta de matrius

Si l'endemà les dues botigues de l'apartat anterior venen $W$ unitats, el total dels dos dies s'obté sumant les vendes de cada botiga i cada producte: posició a posició.

!!! abstract "Definició: suma i resta"
    Siguin $A=\left(a_{ij}\right)$ i $B=\left(b_{ij}\right)$ dues matrius de la **mateixa dimensió** $m\times n$. La seva **suma** és la matriu $A+B$, també de dimensió $m\times n$, que s'obté sumant els elements homòlegs:

    $$A+B=\left(a_{ij}+b_{ij}\right)$$

    De la mateixa manera, la **resta** és $A-B=\left(a_{ij}-b_{ij}\right)$.

Dues matrius de dimensions diferents no es poden sumar ni restar.

!!! example "**Exemple 1:** suma de dues matrius"
    $$\begin{aligned}&\begin{pmatrix}2&-1\\3&0\end{pmatrix}+\begin{pmatrix}5&4\\-1&2\end{pmatrix}\\[6pt]&\quad=\begin{pmatrix}2+5&-1+4\\3+(-1)&0+2\end{pmatrix}=\begin{pmatrix}7&3\\2&2\end{pmatrix}\end{aligned}$$

Com que es fa element a element, la suma de matrius hereta les propietats de la suma de nombres.

!!! tip "Propietat: propietats de la suma"
    Per a matrius $A$, $B$ i $C$ de la mateixa dimensió:

    * **Commutativa:** $A+B=B+A$.
    * **Associativa:** $(A+B)+C=A+(B+C)$.
    * **Element neutre:** la matriu nul·la compleix $A+O=A$.
    * **Element oposat:** la matriu $-A=\left(-a_{ij}\right)$ compleix $A+(-A)=O$.

## Producte per un nombre

Si una botiga ven exactament el triple que un altre dia, totes les quantitats de la taula es multipliquen per $3$.

!!! abstract "Definició: producte per un nombre"
    El producte d'un nombre real $k$ per una matriu $A=\left(a_{ij}\right)$ és la matriu $k\cdot A$, de la mateixa dimensió, que s'obté multiplicant cada element d'$A$ per $k$:

    $$k\cdot A=\left(k\cdot a_{ij}\right)$$

En aquest context, el nombre $k$ s'anomena **escalar**.

!!! example "**Exemple 2:** una combinació de matrius"
    Siguin $A=\begin{pmatrix}1&-2\\0&5\end{pmatrix}$ i $B=\begin{pmatrix}3&0\\-1&2\end{pmatrix}$. Calcula $2A-3B$.

    $$\begin{aligned}2A-3B&=\begin{pmatrix}2&-4\\0&10\end{pmatrix}-\begin{pmatrix}9&0\\-3&6\end{pmatrix}\\[6pt]&=\begin{pmatrix}-7&-4\\3&4\end{pmatrix}\end{aligned}$$

!!! tip "Propietat: propietats del producte per un nombre"
    Per a nombres reals $k$, $h$ i matrius $A$, $B$ de la mateixa dimensió:

    * $k\cdot(A+B)=k\cdot A+k\cdot B$ i $(k+h)\cdot A=k\cdot A+h\cdot A$.
    * $k\cdot(h\cdot A)=(k\cdot h)\cdot A$.
    * $1\cdot A=A$.

Amb aquestes propietats, una igualtat com $2X+A=B$ es resol igual que una equació de primer grau: $X=\dfrac12(B-A)$.

## Producte de matrius

Tornem a la matriu de vendes $V$ i suposem que una samarreta val $15$ €, uns pantalons $30$ € i una jaqueta $60$ €. Quant ha ingressat cada botiga? La botiga 1 ha ingressat

$$10\cdot15+5\cdot30+2\cdot60=420\ \text{€}$$

Hem multiplicat **la fila** de la botiga per **la columna** de preus, element a element, i hem sumat els resultats. Aquesta és exactament la regla del producte de matrius.

!!! abstract "Definició: producte de matrius"
    Siguin $A$ una matriu de dimensió $m\times n$ i $B$ una matriu de dimensió $n\times p$. El **producte** $A\cdot B$ és la matriu $C$ de dimensió $m\times p$ en què l'element $c_{ij}$ s'obté multiplicant la **fila $i$** d'$A$ per la **columna $j$** de $B$:

    $$c_{ij}=a_{i1}b_{1j}+a_{i2}b_{2j}+\dots+a_{in}b_{nj}$$

Perquè es pugui fer el producte, cada fila d'$A$ ha de tenir tants elements com cada columna de $B$: el **nombre de columnes d'$A$** ha de coincidir amb el **nombre de files de $B$**. Una manera de recordar-ho és escriure les dimensions una al costat de l'altra:

$$\underset{m\times \boxed{n}}{A}\ \cdot\ \underset{\boxed{n}\times p}{B}\ =\ \underset{m\times p}{C}$$

Els dos nombres del mig han de ser iguals, i els dels extrems donen la dimensió del resultat.

!!! example "**Exemple 3:** els ingressos de les botigues"
    Amb la matriu de vendes $V$ ($2\times3$) i la matriu columna de preus $P$ ($3\times1$), el producte és una matriu $2\times1$:

    $$\begin{aligned}V\cdot P&=\begin{pmatrix}10&5&2\\8&6&4\end{pmatrix}\begin{pmatrix}15\\30\\60\end{pmatrix}\\[6pt]&=\begin{pmatrix}150+150+120\\120+180+240\end{pmatrix}=\begin{pmatrix}420\\540\end{pmatrix}\end{aligned}$$

    La botiga 1 ha ingressat $420$ € i la botiga 2, $540$ €.

!!! example "**Exemple 4:** producte d'una $2\times2$ per una $2\times3$"
    Siguin $A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$ i $B=\begin{pmatrix}4&1&1\\-2&0&5\end{pmatrix}$. El producte $A\cdot B$ existeix ($2\times\boxed2$ per $\boxed2\times3$) i és de dimensió $2\times3$:

    * Fila 1 d'$A$ per cada columna de $B$: $\ 1\cdot4+2\cdot(-2)=0$, $\ 1\cdot1+2\cdot0=1$, $\ 1\cdot1+2\cdot5=11$.
    * Fila 2 d'$A$ per cada columna de $B$: $\ 0\cdot4+3\cdot(-2)=-6$, $\ 0\cdot1+3\cdot0=0$, $\ 0\cdot1+3\cdot5=15$.

    $$A\cdot B=\begin{pmatrix}0&1&11\\-6&0&15\end{pmatrix}$$

    En canvi, $B\cdot A$ no existeix: $B$ té $3$ columnes i $A$ només té $2$ files.

### El producte no és commutatiu

L'exemple anterior mostra que pot passar que $A\cdot B$ existeixi i $B\cdot A$ no. Però, fins i tot quan existeixen tots dos productes, en general no coincideixen.

!!! example "**Exemple 5:** dues matrius que no commuten"
    Siguin $A=\begin{pmatrix}1&2\\0&1\end{pmatrix}$ i $B=\begin{pmatrix}3&0\\1&1\end{pmatrix}$. Totes dues són quadrades d'ordre $2$ i es poden multiplicar en tots dos ordres:

    $$A\cdot B=\begin{pmatrix}5&2\\1&1\end{pmatrix}\qquad B\cdot A=\begin{pmatrix}3&6\\1&3\end{pmatrix}$$

    **$A\cdot B\neq B\cdot A$.**

Quan $A\cdot B=B\cdot A$, diem que les matrius $A$ i $B$ **commuten**. La matriu identitat commuta amb totes les matrius quadrades del seu ordre: $A\cdot I=I\cdot A=A$. Fa el mateix paper que el nombre $1$ en el producte de nombres.

!!! tip "Propietat: propietats del producte"
    Sempre que les dimensions permetin fer les operacions:

    * **Associativa:** $(A\cdot B)\cdot C=A\cdot(B\cdot C)$.
    * **Distributiva:** $A\cdot(B+C)=A\cdot B+A\cdot C$ i $(B+C)\cdot A=B\cdot A+C\cdot A$.
    * **Element neutre:** si $A$ és de dimensió $m\times n$, $I_m\cdot A=A\cdot I_n=A$.
    * **Transposada d'un producte:** $(A\cdot B)^t=B^t\cdot A^t$ (l'ordre s'inverteix).
    * **No commutativa:** en general, $A\cdot B\neq B\cdot A$.

La manca de commutativitat té conseqüències que cal tenir molt presents en fer càlculs.

!!! warning "Compte: les identitats notables canvien"
    Desenvolupem el quadrat d'una suma amb la propietat distributiva:

    $$\begin{aligned}(A+B)^2&=(A+B)(A+B)\\[3pt]&=A^2+AB+BA+B^2\end{aligned}$$

    Com que en general $AB\neq BA$, **no** podem agrupar $AB+BA$ en $2AB$. La identitat $(A+B)^2=A^2+2AB+B^2$ només és certa si $A$ i $B$ commuten. El mateix passa amb $(A+B)(A-B)$, que en general no és $A^2-B^2$.

Una altra diferència amb els nombres: si el producte de dos nombres és zero, un dels dos ha de ser zero. Amb matrius no és així.

!!! example "**Exemple 6:** un producte nul amb factors no nuls"
    $$\begin{aligned}\begin{pmatrix}1&1\\1&1\end{pmatrix}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}&=\begin{pmatrix}1-1&-1+1\\1-1&-1+1\end{pmatrix}\\[6pt]&=\begin{pmatrix}0&0\\0&0\end{pmatrix}\end{aligned}$$

    **Cap dels dos factors és la matriu nul·la, però el producte sí que ho és.** Per tant, d'$A\cdot B=O$ no podem deduir que $A=O$ o $B=O$.

## Taula resum

| Operació | Condició | Resultat |
|:--|:--|:--|
| $A\pm B$ | mateixa dimensió | element a element |
| $k\cdot A$ | cap | cada element per $k$ |
| $A\cdot B$ | columnes d'$A$ $=$ files de $B$ | fila $i$ d'$A$ per columna $j$ de $B$ |

Si una matriu és quadrada, la podem multiplicar per ella mateixa tantes vegades com vulguem. A l'apartat següent estudiarem aquestes **potències** de matrius.
