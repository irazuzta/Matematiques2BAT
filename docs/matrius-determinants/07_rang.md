# El rang d'una matriu

El determinant només té sentit per a matrius quadrades, i només ens dona una resposta de sí o no: és zero o no ho és. Però sovint volem saber més: en una matriu de qualsevol dimensió, **quantes files aporten informació nova** i quantes es poden obtenir a partir de les altres? Aquest nombre és el **rang**. És la clau per discutir sistemes d'equacions lineals, i també per estudiar la posició relativa de rectes i plans a la geometria de l'espai.

## Files dependents i independents

Considerem la matriu

$$A=\begin{pmatrix}1&0&1\\0&1&1\\1&1&2\end{pmatrix}$$

La tercera fila és la suma de les dues primeres: $(1,1,2)=(1,0,1)+(0,1,1)$. La matriu té tres files, però només dues aporten informació; la tercera és **redundant**.

!!! abstract "Definició: combinació lineal i dependència"
    Una fila és **combinació lineal** d'unes altres si s'obté multiplicant-les per nombres i sumant els resultats. Unes files són **linealment dependents** si alguna d'elles és combinació lineal de les altres, i **linealment independents** si cap no ho és. El mateix es diu de les columnes.

A la matriu $A$, la tercera fila és $1\cdot F_1+1\cdot F_2$: les tres files són dependents. Per la propietat 8 dels determinants, això fa que $\lvert A\rvert=0$. En canvi, les dues primeres files són independents: cap no és múltiple de l'altra.

## Definició de rang

Per comptar les files independents sense haver de buscar combinacions lineals, fem servir determinants. Si en una matriu triem unes quantes files i el mateix nombre de columnes, els elements on es creuen formen una matriu quadrada; el seu determinant s'anomena **menor** de la matriu. Per exemple, triant les files $1$ i $2$ i les columnes $1$ i $3$ d'$A$, obtenim el menor d'ordre $2$

$$\begin{vmatrix}1&1\\0&1\end{vmatrix}=1$$

!!! abstract "Definició: rang"
    El **rang** d'una matriu $A$, $\operatorname{rang}(A)$, és l'ordre del menor no nul més gran que es pot trobar a $A$. La matriu nul·la té rang $0$.

!!! tip "Teorema: rang i línies independents"
    El rang d'una matriu és igual al nombre màxim de files linealment independents, i també al nombre màxim de columnes linealment independents.

A la matriu $A$ hi ha un menor d'ordre $2$ no nul, i l'únic menor d'ordre $3$ és $\lvert A\rvert=0$. Per tant, $\operatorname{rang}(A)=2$: dues files independents, com havíem vist.

Del teorema se'n dedueixen algunes conseqüències immediates.

!!! tip "Propietat: propietats del rang"
    1. $\operatorname{rang}\left(A^t\right)=\operatorname{rang}(A)$, perquè el nombre de files independents i el de columnes independents coincideixen.
    2. Si $A$ és de dimensió $m\times n$, $\operatorname{rang}(A)\leq\min\{m,n\}$: no hi ha menors més grans que la dimensió més petita.
    3. Una matriu quadrada d'ordre $n$ té rang $n$ (**rang màxim**) si i només si $\lvert A\rvert\neq0$, és a dir, si i només si és invertible.
    4. Si se suprimeix una línia de zeros, o una línia que és combinació lineal de les altres, el rang no canvia.

## Càlcul del rang per menors

Per trobar el rang, busquem menors no nuls cada vegada més grans:

1. Si la matriu té algun element no nul, el rang és almenys $1$.
2. Busquem un menor d'ordre $2$ no nul. Si n'hi ha, el rang és almenys $2$.
3. Per passar a ordre $3$, només cal estudiar els menors d'ordre $3$ que **contenen** el menor d'ordre $2$ no nul que hem trobat, és a dir, els que s'obtenen afegint-hi una fila i una columna més. Diem que **orlem** el menor. Si tots aquests menors són nuls, el rang és $2$.
4. Continuem així fins que no es pugui augmentar l'ordre.

!!! example "**Exemple 1:** una matriu d'ordre 2"
    Calcula el rang d'$A=\begin{pmatrix}1&-2\\-3&6\end{pmatrix}$.

    * $a_{11}=1\neq0$: $\operatorname{rang}(A)\geq1$.
    * L'únic menor d'ordre $2$ és $\lvert A\rvert=6-6=0$.

    **$\operatorname{rang}(A)=1$.** De fet, la segona fila és $-3$ vegades la primera.

!!! example "**Exemple 2:** una matriu d'ordre 3"
    Calcula el rang de $B=\begin{pmatrix}1&0&2\\2&1&0\\3&1&2\end{pmatrix}$.

    * Hi ha un menor d'ordre $2$ no nul: $\begin{vmatrix}1&0\\2&1\end{vmatrix}=1\neq0$. Per tant, $\operatorname{rang}(B)\geq2$.
    * L'únic menor d'ordre $3$ és $\lvert B\rvert=(2+0+4)-(6+0+0)=0$.

    **$\operatorname{rang}(B)=2$.** Efectivament, la tercera fila és la suma de les dues primeres.

!!! example "**Exemple 3:** una matriu que no és quadrada"
    Calcula el rang de $C=\begin{pmatrix}1&2&0&1\\2&4&1&3\\3&6&1&4\end{pmatrix}$.

    * El rang és com a molt $3$, perquè la matriu té $3$ files.
    * Hi ha un menor d'ordre $2$ no nul a les files $1$ i $2$ i les columnes $2$ i $3$: $\begin{vmatrix}2&0\\4&1\end{vmatrix}=2\neq0$.
    * L'orlem amb la fila $3$ i cadascuna de les columnes que falten, la $1$ i la $4$:

    $$\begin{vmatrix}1&2&0\\2&4&1\\3&6&1\end{vmatrix}=0\qquad\begin{vmatrix}2&0&1\\4&1&3\\6&1&4\end{vmatrix}=0$$

    El primer és zero perquè té les dues primeres columnes proporcionals; el segon, per Sarrus: $(8+0+4)-(6+6+0)=0$.

    **$\operatorname{rang}(C)=2$.** La tercera fila és la suma de les dues primeres.

!!! note "Per què n'hi ha prou d'orlar"
    Hi ha quatre menors d'ordre $3$ a la matriu $C$, i a l'exemple només n'hem calculat dos. Es pot demostrar que, si tots els menors que orlen un menor no nul són zero, també ho són tots els altres del mateix ordre. Això estalvia molts càlculs.

## Rang d'una matriu amb un paràmetre

Quan la matriu depèn d'un paràmetre, el rang pot canviar segons el valor que pren. Si la matriu és quadrada, l'estratègia és:

1. Calcular el determinant i trobar els valors del paràmetre que l'anul·len.
2. Per a la resta de valors, el determinant no és zero i el rang és màxim.
3. Per a cada valor que anul·la el determinant, substituir-lo a la matriu i calcular-ne el rang.

!!! example "**Exemple 4:** rang segons un paràmetre"
    Estudia el rang de $M=\begin{pmatrix}k&1&1\\1&k&1\\1&1&k\end{pmatrix}$ segons els valors de $k$.

    * Per Sarrus: $\lvert M\rvert=\left(k^3+1+1\right)-(k+k+k)=k^3-3k+2$.
    * Busquem les arrels. $k=1$ ho és, i per Ruffini, $k^3-3k+2=(k-1)\left(k^2+k-2\right)=(k-1)^2(k+2)$. Per tant, $\lvert M\rvert=0\ \Leftrightarrow\ k=1$ o $k=-2$.

    Analitzem els casos:

    * **Si $k\neq1$ i $k\neq-2$:** $\lvert M\rvert\neq0$, i $\operatorname{rang}(M)=3$.
    * **Si $k=1$:** totes les files són $(1,1,1)$. Hi ha elements no nuls, però tots els menors d'ordre $2$ tenen dues files iguals i valen $0$: $\operatorname{rang}(M)=1$.
    * **Si $k=-2$:** $M=\begin{pmatrix}-2&1&1\\1&-2&1\\1&1&-2\end{pmatrix}$. El menor $\begin{vmatrix}-2&1\\1&-2\end{vmatrix}=3\neq0$ i $\lvert M\rvert=0$, de manera que $\operatorname{rang}(M)=2$.

## Taula resum

| Situació | Rang |
|:--|:--|
| Matriu nul·la | $0$ |
| Dimensió $m\times n$ | com a molt $\min\{m,n\}$ |
| Quadrada d'ordre $n$ amb $\lvert A\rvert\neq0$ | $n$ (rang màxim) |
| Quadrada d'ordre $n$ amb $\lvert A\rvert=0$ | menor que $n$: cal buscar menors més petits |
| Hi ha un menor d'ordre $r$ no nul i tots els que l'orlen són nuls | $r$ |

Al tema de sistemes d'equacions lineals farem servir el rang per discutir-los amb el teorema de Rouché–Frobenius.
