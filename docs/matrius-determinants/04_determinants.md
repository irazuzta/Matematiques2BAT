# Determinants

Si resolem el sistema general de dues equacions amb dues incògnites

$$\left\{\begin{aligned}ax+by&=e\\cx+dy&=f\end{aligned}\right.$$

per reducció, obtenim $x=\dfrac{ed-bf}{ad-bc}$ i $y=\dfrac{af-ec}{ad-bc}$. El nombre $ad-bc$, que només depèn dels coeficients, decideix si el sistema té solució única: cal que sigui diferent de zero. Aquest nombre és el **determinant** de la matriu de coeficients $\begin{pmatrix}a&b\\c&d\end{pmatrix}$. En aquest apartat el definirem per a matrius d'ordre $2$ i $3$, n'estudiarem les propietats i, a l'apartat següent, veurem que ens diu si una matriu té inversa.

## Determinants d'ordre 2 i 3

!!! info "Notació: determinant"
    El **determinant** és un nombre real associat a una matriu **quadrada** $A$. S'escriu $\lvert A\rvert$ o $\det(A)$, o bé posant els elements de la matriu entre dues barres verticals.

!!! abstract "Definició: determinant d'ordre 2"
    El determinant d'una matriu d'ordre $2$ és el producte dels elements de la diagonal principal menys el producte dels de la diagonal secundària:

    $$\begin{vmatrix}a_{11}&a_{12}\\a_{21}&a_{22}\end{vmatrix}=a_{11}a_{22}-a_{12}a_{21}$$

!!! example "**Exemple 1:** un determinant d'ordre 2"
    $$\begin{vmatrix}3&-1\\4&2\end{vmatrix}=3\cdot2-(-1)\cdot4=6+4=10$$

!!! warning "Compte: les barres no són un valor absolut"
    Un determinant pot ser negatiu: $\begin{vmatrix}1&2\\3&4\end{vmatrix}=4-6=-2$. En una matriu d'ordre $1$, $A=(a)$, el determinant és el mateix element: si $A=(-5)$, $\lvert A\rvert=-5$.

Per a matrius d'ordre $3$, el determinant és una suma de sis productes de tres elements, un de cada fila i un de cada columna. Tres porten signe $+$ i tres porten signe $-$.

!!! abstract "Definició: determinant d'ordre 3 (regla de Sarrus)"
    $$\begin{aligned}\begin{vmatrix}a_{11}&a_{12}&a_{13}\\a_{21}&a_{22}&a_{23}\\a_{31}&a_{32}&a_{33}\end{vmatrix}={}&a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}\\[3pt]&+a_{13}a_{21}a_{32}-a_{13}a_{22}a_{31}\\[3pt]&-a_{11}a_{23}a_{32}-a_{12}a_{21}a_{33}\end{aligned}$$

No cal memoritzar la fórmula: la **regla de Sarrus** la dona amb un esquema. Els productes amb signe $+$ són la diagonal principal i els dos «triangles» que tenen un costat paral·lel a aquesta diagonal. Els productes amb signe $-$ són la diagonal secundària i els dos triangles paral·lels a ella.

<div class="figura" markdown="1">
![Regla de Sarrus: a l'esquerra, en blau, els tres productes amb signe més, la diagonal principal i dos triangles; a la dreta, en vermell, els tres productes amb signe menys, la diagonal secundària i dos triangles](../img/matrius-determinants/sarrus.svg)
</div>

!!! example "**Exemple 2:** la regla de Sarrus"
    Calcula el determinant de $M=\begin{pmatrix}1&2&0\\0&-1&3\\4&0&1\end{pmatrix}$.

    * Productes amb signe $+$: $\ 1\cdot(-1)\cdot1+2\cdot3\cdot4+0\cdot0\cdot0=-1+24+0=23$.
    * Productes amb signe $-$: $\ 0\cdot(-1)\cdot4+1\cdot3\cdot0+2\cdot0\cdot1=0$.
    * $\lvert M\rvert=23-0=23$.

!!! note "Una altra manera de recordar Sarrus"
    També es pot copiar les dues primeres files sota la matriu. Aleshores els tres productes positius són les tres diagonals completes que baixen cap a la dreta, i els tres negatius, les tres que baixen cap a l'esquerra.

Els determinants amb un paràmetre donen una equació.

!!! example "**Exemple 3:** quan s'anul·la un determinant?"
    Troba els valors d'$a$ per als quals $\begin{vmatrix}a&1&0\\1&a&1\\0&1&a\end{vmatrix}=0$.

    * Per Sarrus: positius $a^3+0+0$; negatius $0+a+a$. El determinant és $a^3-2a$.
    * $a^3-2a=a\left(a^2-2\right)=0\ \Leftrightarrow\ a=0,\ a=\sqrt2,\ a=-\sqrt2$.

## Propietats dels determinants

Les propietats següents permeten calcular alguns determinants sense desenvolupar-los i, sobretot, saber com canvia un determinant quan modifiquem la matriu. Totes es refereixen a **línies**, que poden ser files o columnes. Les enunciem per a matrius quadrades d'ordre $n$.

!!! tip "Propietat: propietats dels determinants"
    1. **Transposada:** $\lvert A^t\rvert=\lvert A\rvert$. Per tant, tot el que es digui de les files val també per a les columnes.
    2. **Línia de zeros:** si una línia és tota de zeros, el determinant val $0$.
    3. **Intercanvi:** si s'intercanvien dues línies paral·leles, el determinant canvia de signe.
    4. **Línies iguals o proporcionals:** si dues línies paral·leles són iguals o proporcionals, el determinant val $0$.
    5. **Una línia per un nombre:** si es multiplica una línia per $k$, el determinant queda multiplicat per $k$.
    6. **Matriu per un nombre:** $\lvert k\cdot A\rvert=k^n\cdot\lvert A\rvert$, perquè es multipliquen les $n$ files per $k$.
    7. **Suma en una línia:** si una línia és la suma de dues, el determinant és la suma dels dos determinants que tenen, en aquella línia, cadascun dels sumands, i la resta igual.
    8. **Combinació lineal:** si a una línia se li suma un múltiple d'una altra (o una combinació de les altres), el determinant no varia. En particular, si una línia és combinació lineal de les altres, el determinant val $0$.
    9. **Producte:** $\lvert A\cdot B\rvert=\lvert A\rvert\cdot\lvert B\rvert$.

Per exemple, per les propietats 3, 4 i 5:

$$\begin{gathered}\begin{vmatrix}3&4\\1&2\end{vmatrix}=-\begin{vmatrix}1&2\\3&4\end{vmatrix}=2\qquad\begin{vmatrix}1&3\\2&6\end{vmatrix}=0\\[6pt]\begin{vmatrix}5&10\\3&4\end{vmatrix}=5\begin{vmatrix}1&2\\3&4\end{vmatrix}=-10\end{gathered}$$

!!! warning "Compte: $\lvert kA\rvert$ no és $k\lvert A\rvert$"
    Multiplicar **una** línia per $k$ multiplica el determinant per $k$, però multiplicar **la matriu** per $k$ multiplica totes les files: si $A$ és d'ordre $3$, $\lvert2A\rvert=2^3\lvert A\rvert=8\lvert A\rvert$. Tampoc hi ha una regla per a la suma: en general, $\lvert A+B\rvert\neq\lvert A\rvert+\lvert B\rvert$.

!!! example "**Exemple 4:** aplicar les propietats"
    Sabent que $\begin{vmatrix}a&b&c\\d&e&f\\g&h&i\end{vmatrix}=5$, calcula $\begin{vmatrix}d&e&f\\a&b&c\\2g&2h&2i\end{vmatrix}$.

    * S'han intercanviat les dues primeres files: el determinant canvia de signe i passa a valer $-5$.
    * La tercera fila està multiplicada per $2$: el determinant queda multiplicat per $2$.
    * **El determinant val $-5\cdot2=-10$.**

!!! example "**Exemple 5:** un determinant nul sense calcular"
    Justifica que $\begin{vmatrix}1&2&3\\4&5&6\\5&7&9\end{vmatrix}=0$.

    La tercera fila és la suma de les dues primeres: $(5,7,9)=(1,2,3)+(4,5,6)$. Per la propietat 8, **el determinant val $0$**. Ho podem comprovar amb Sarrus: $(45+60+84)-(75+42+72)=189-189=0$.

!!! example "**Exemple 6:** determinants de matrius relacionades"
    $A$ és una matriu d'ordre $3$ amb $\lvert A\rvert=4$. Calcula $\lvert2A\rvert$ i $\lvert A\cdot A^t\rvert$.

    * $\lvert2A\rvert=2^3\cdot\lvert A\rvert=8\cdot4=32$.
    * $\lvert A\cdot A^t\rvert=\lvert A\rvert\cdot\lvert A^t\rvert=4\cdot4=16$.

## Taula resum

| Operació sobre la matriu | Efecte sobre el determinant |
|:--|:--|
| Transposar | no canvia |
| Intercanviar dues línies | canvia de signe |
| Multiplicar una línia per $k$ | queda multiplicat per $k$ |
| Multiplicar la matriu d'ordre $n$ per $k$ | queda multiplicat per $k^n$ |
| Sumar a una línia un múltiple d'una altra | no canvia |
| Línia de zeros, o dues línies proporcionals | val $0$ |
| Multiplicar dues matrius | es multipliquen els determinants |

A l'apartat següent farem servir el determinant per decidir si una matriu té inversa i per calcular-la.
