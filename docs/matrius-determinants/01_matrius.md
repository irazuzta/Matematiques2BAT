# Matrius

Moltes dades s'organitzen de manera natural en files i columnes: les notes d'un grup d'alumnes en diverses matèries, els horaris d'un tren o les vendes de diversos productes en diverses botigues. Les **matrius** són la manera matemàtica de treballar amb aquestes taules com si fossin un sol objecte. Van néixer com una eina per resoldre sistemes d'equacions lineals, però avui són el llenguatge de camps molt diversos: els gràfics per ordinador (girar un objecte en 3D és multiplicar per una matriu), l'economia, la física o la intel·ligència artificial.

## Definició i notació

Imaginem una empresa que té dues botigues i ven tres productes: samarretes, pantalons i jaquetes. Les unitats venudes en un dia es poden recollir en una taula:

| | Samarretes | Pantalons | Jaquetes |
|:--|:--:|:--:|:--:|
| Botiga 1 | $10$ | $5$ | $2$ |
| Botiga 2 | $8$ | $6$ | $4$ |

Si traiem els rètols i ens quedem amb els nombres, obtenim una matriu:

$$V=\begin{pmatrix}10&5&2\\8&6&4\end{pmatrix}$$

!!! abstract "Definició: matriu"
    Una **matriu** de dimensió $m\times n$ és una disposició rectangular de nombres reals en $m$ **files** i $n$ **columnes**, tancada entre parèntesis:

    $$A=\begin{pmatrix}a_{11}&a_{12}&\cdots&a_{1n}\\a_{21}&a_{22}&\cdots&a_{2n}\\\vdots&\vdots&\ddots&\vdots\\a_{m1}&a_{m2}&\cdots&a_{mn}\end{pmatrix}$$

    Les matrius es designen amb lletres majúscules ($A$, $B$, $C$…) i els seus **elements** amb la mateixa lletra en minúscula i dos subíndexs: $a_{ij}$ és l'element de la **fila** $i$ i la **columna** $j$. De manera abreujada, escrivim $A=\left(a_{ij}\right)$.

!!! info "Notació: dimensió"
    La **dimensió** d'una matriu és el nombre de files per el nombre de columnes, $m\times n$, sempre en aquest ordre. El conjunt de totes les matrius reals de dimensió $m\times n$ es designa per $\mathcal{M}_{m\times n}$.

!!! example "**Exemple 1:** dimensió i elements"
    Considerem la matriu

    $$A=\begin{pmatrix}2&0&-1\\5&\pi&8\end{pmatrix}$$

    * Té $2$ files i $3$ columnes: és de dimensió $2\times3$.
    * $a_{11}=2$, $a_{13}=-1$ i $a_{22}=\pi$.
    * L'element $a_{31}$ no existeix: la matriu no té tercera fila.

    A la matriu de vendes $V$, l'element $v_{23}=4$ vol dir que la botiga 2 ha venut $4$ jaquetes.

!!! warning "Compte: primer la fila, després la columna"
    Tant a la dimensió com als subíndexs, el primer nombre és sempre la **fila** (horitzontal) i el segon, la **columna** (vertical). Una matriu $2\times3$ i una de $3\times2$ són diferents.

Quan dues matrius representen la mateixa informació, han de tenir la mateixa forma i els mateixos nombres a cada lloc.

!!! abstract "Definició: igualtat de matrius"
    Dues matrius $A$ i $B$ són **iguals** si tenen la mateixa dimensió i els elements que ocupen la mateixa posició (els elements **homòlegs**) són iguals: $a_{ij}=b_{ij}$ per a tots els valors d'$i$ i de $j$.

Una igualtat entre matrius equival, doncs, a tantes igualtats entre nombres com elements tenen.

!!! example "**Exemple 2:** incògnites en una igualtat"
    Troba $x$ i $y$ perquè es compleixi

    $$\begin{pmatrix}x&2y\\3&x-y\end{pmatrix}=\begin{pmatrix}4&6\\3&1\end{pmatrix}$$

    * Igualem els elements homòlegs: $x=4$, $2y=6$ i $x-y=1$.
    * De les dues primeres, $x=4$ i $y=3$. La tercera també es compleix: $4-3=1$.

    **Solució:** $x=4$, $y=3$. Si la tercera igualtat hagués fallat, no hi hauria cap solució.

## Tipus de matrius

Segons la seva forma o els valors que contenen, algunes matrius reben un nom propi. Els farem servir constantment a la resta del tema.

### Segons la forma

!!! abstract "Definició: matriu fila, matriu columna i matriu quadrada"
    * Una **matriu fila** té una sola fila (dimensió $1\times n$), i una **matriu columna** té una sola columna (dimensió $m\times1$). També s'anomenen **vector fila** i **vector columna**.
    * Una **matriu quadrada** té el mateix nombre de files que de columnes. Si és de dimensió $n\times n$, diem que és d'**ordre** $n$.
    * La **matriu nul·la** té tots els elements iguals a zero. Es designa per $O$ (o $O_{m\times n}$ si cal indicar-ne la dimensió).

!!! example "**Exemple 3:** fila, columna, quadrada i nul·la"
    $$\begin{gathered}\begin{pmatrix}2&-3&5\end{pmatrix}\quad\begin{pmatrix}4\\0\\-1\end{pmatrix}\quad\begin{pmatrix}1&-2\\4&5\end{pmatrix}\quad\begin{pmatrix}0&0&0\\0&0&0\end{pmatrix}\end{gathered}$$

    Són, per ordre, una matriu fila $1\times3$, una matriu columna $3\times1$, una matriu quadrada d'ordre $2$ i la matriu nul·la $O_{2\times3}$.

### Matrius quadrades

En una matriu quadrada, els elements $a_{11},a_{22},\dots,a_{nn}$, que tenen igual el número de fila i el de columna, formen la **diagonal principal**. L'altra diagonal, de dalt a la dreta a baix a l'esquerra, és la **diagonal secundària**. Molts tipus de matrius quadrades es defineixen segons què hi ha a banda i banda de la diagonal principal.

!!! abstract "Definició: matrius triangulars, diagonal i identitat"
    Sigui $A$ una matriu quadrada.

    * $A$ és **triangular superior** si tots els elements per sota de la diagonal principal són zero ($a_{ij}=0$ si $i>j$).
    * $A$ és **triangular inferior** si tots els elements per sobre de la diagonal principal són zero ($a_{ij}=0$ si $i<j$).
    * $A$ és **diagonal** si tots els elements de fora de la diagonal principal són zero.
    * La **matriu identitat** d'ordre $n$, $I_n$ (o simplement $I$), és la matriu diagonal amb tots els elements de la diagonal iguals a $1$.

!!! example "**Exemple 4:** matrius quadrades especials"
    $$\begin{gathered}U=\begin{pmatrix}2&-1&5\\0&3&4\\0&0&-2\end{pmatrix}\qquad L=\begin{pmatrix}1&0&0\\4&5&0\\7&8&9\end{pmatrix}\\[6pt]D=\begin{pmatrix}3&0&0\\0&-1&0\\0&0&2\end{pmatrix}\qquad I_3=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}\end{gathered}$$

    $U$ és triangular superior, $L$ és triangular inferior, $D$ és diagonal i $I_3$ és la identitat d'ordre $3$. Una matriu diagonal és alhora triangular superior i inferior.

### Transposada i simetria

!!! abstract "Definició: matriu transposada"
    La **transposada** d'una matriu $A$ de dimensió $m\times n$ és la matriu $A^t$, de dimensió $n\times m$, que s'obté canviant les files per les columnes: la primera fila d'$A$ és la primera columna d'$A^t$, i així successivament. És a dir, l'element $(i,j)$ d'$A^t$ és $a_{ji}$.

!!! example "**Exemple 5:** transposar una matriu"
    $$A=\begin{pmatrix}1&2\\3&4\\5&6\end{pmatrix}\ \Rightarrow\ A^t=\begin{pmatrix}1&3&5\\2&4&6\end{pmatrix}$$

    $A$ és de dimensió $3\times2$ i $A^t$, de dimensió $2\times3$. Si tornem a transposar, recuperem la matriu inicial: $\left(A^t\right)^t=A$.

Quan una matriu quadrada és «simètrica» respecte de la diagonal principal, transposar-la no la canvia.

!!! abstract "Definició: matriu simètrica i antisimètrica"
    Sigui $A$ una matriu quadrada.

    * $A$ és **simètrica** si $A^t=A$, és a dir, si $a_{ij}=a_{ji}$: els elements situats simètricament respecte de la diagonal principal són iguals.
    * $A$ és **antisimètrica** si $A^t=-A$, és a dir, si $a_{ij}=-a_{ji}$. En particular, $a_{ii}=-a_{ii}$, i per tant la diagonal principal és de zeros.

!!! example "**Exemple 6:** simètrica i antisimètrica"
    $$S=\begin{pmatrix}1&5&0\\5&2&3\\0&3&4\end{pmatrix}\qquad T=\begin{pmatrix}0&2&-1\\-2&0&4\\1&-4&0\end{pmatrix}$$

    $S$ és simètrica: $s_{12}=s_{21}=5$, $s_{13}=s_{31}=0$ i $s_{23}=s_{32}=3$. $T$ és antisimètrica: té la diagonal de zeros i cada element és l'oposat del seu simètric, per exemple $t_{12}=2$ i $t_{21}=-2$.

!!! note "Simetria només en matrius quadrades"
    Una matriu de dimensió $m\times n$ amb $m\neq n$ no pot ser simètrica: la seva transposada és de dimensió $n\times m$, i dues matrius de dimensions diferents no poden ser iguals.

## Taula resum

| Tipus | Condició |
|:--|:--|
| Fila / columna | una sola fila / una sola columna |
| Quadrada d'ordre $n$ | $n$ files i $n$ columnes |
| Nul·la $O$ | tots els elements són $0$ |
| Triangular superior | zeros per sota de la diagonal |
| Triangular inferior | zeros per sobre de la diagonal |
| Diagonal | zeros fora de la diagonal |
| Identitat $I_n$ | diagonal amb uns a la diagonal |
| Simètrica | $A^t=A$ |
| Antisimètrica | $A^t=-A$ |

A l'apartat següent veurem com es fan operacions amb matrius: sumar-les, multiplicar-les per un nombre i, sobretot, multiplicar-les entre si.
