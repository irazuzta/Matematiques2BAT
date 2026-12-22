# Rang

Exercicis 42–47. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

### Exercici 42

**Càlcul directe.** Troba el rang de les matrius següents:

$$A=\begin{pmatrix}1&2&-1\\2&4&-2\end{pmatrix}\qquad B=\begin{pmatrix}1&0&3\\2&1&1\\3&2&-1\end{pmatrix}$$

$$C=\begin{pmatrix}1&2&3\\0&1&2\\0&0&0\end{pmatrix}$$

??? note "Mostra la solució"

    **$A$:** la segona fila és el doble de la primera, de manera que tots els menors d'ordre $2$ són nuls. Com que hi ha elements no nuls, **$\operatorname{rang}(A)=1$**.

    **$B$:** hi ha un menor d'ordre $2$ no nul, $\begin{vmatrix}1&0\\2&1\end{vmatrix}=1$. El determinant, per Sarrus, és

    $$\lvert B\rvert=(-1+0+12)-(9+2+0)=0$$

    Per tant, **$\operatorname{rang}(B)=2$**.

    **$C$:** la tercera fila és de zeros, i per tant $\lvert C\rvert=0$. El menor $\begin{vmatrix}1&2\\0&1\end{vmatrix}=1\neq0$, de manera que **$\operatorname{rang}(C)=2$**.

### Exercici 43

**Rang i inversa.** Justifica, a partir del rang, quines de les matrius $B$ i $C$ de l'exercici anterior són invertibles.

??? note "Mostra la solució"

    Una matriu quadrada d'ordre $3$ és invertible si i només si té rang $3$ (rang màxim), és a dir, si el seu determinant no és zero. Com que $\operatorname{rang}(B)=\operatorname{rang}(C)=2<3$, **cap de les dues és invertible**. ($A$ no és quadrada, i per tant no té sentit preguntar-se si té inversa.)

### Exercici 44

**Rang amb un paràmetre.** Troba el valor de $k$ per al qual la matriu següent té rang $2$, i digues quin rang té per a la resta de valors:

$$M=\begin{pmatrix}1&1&1\\2&3&4\\3&4&k\end{pmatrix}$$

??? note "Mostra la solució"

    * Per Sarrus, $\lvert M\rvert=(3k+12+8)-(9+16+2k)=k-5$.
    * El menor $\begin{vmatrix}1&1\\2&3\end{vmatrix}=1\neq0$ no depèn de $k$: el rang sempre és almenys $2$.

    **Si $k=5$, $\operatorname{rang}(M)=2$; si $k\neq5$, $\operatorname{rang}(M)=3$.**

### Exercici 45

**Propietats del rang.**

- **a)** Si $A$ és una matriu de dimensió $3\times5$, quin és el rang més gran que pot tenir?
- **b)** I si, a més, sabem que totes les files són iguals i no nul·les?
- **c)** Pot tenir rang $4$ una matriu de dimensió $4\times3$?

??? note "Mostra la solució"

    **a)** $\operatorname{rang}(A)\leq\min\{3,5\}=3$: no hi ha menors d'ordre més gran que $3$.

    **b)** Si totes les files són iguals, només una aporta informació: $\operatorname{rang}(A)=1$. Tots els menors d'ordre $2$ tenen dues files iguals i valen $0$.

    **c)** No. El menor més gran que es pot formar és d'ordre $3$, perquè només hi ha tres columnes: el rang és com a molt $3$.

### Exercici 46

**Discussió del rang.** Estudia el rang de les matrius següents segons els valors d'$a$:

- **a)** $M=\begin{pmatrix}1&a&1\\a&1&a\\0&a&1\end{pmatrix}$
- **b)** $N=\begin{pmatrix}1&1&a\\3&2&0\\1&0&1\end{pmatrix}$

??? note "Mostra la solució"

    **a)** Per Sarrus, $\lvert M\rvert=\left(1+0+a^2\right)-\left(0+a^2+a^2\right)=1-a^2$, que s'anul·la per a $a=1$ i $a=-1$.

    * **Si $a\neq\pm1$:** $\operatorname{rang}(M)=3$.
    * **Si $a=1$:** $M=\begin{pmatrix}1&1&1\\1&1&1\\0&1&1\end{pmatrix}$. El menor $\begin{vmatrix}1&1\\0&1\end{vmatrix}=1\neq0$ (files $2$ i $3$, columnes $1$ i $2$), i $\lvert M\rvert=0$: $\operatorname{rang}(M)=2$.
    * **Si $a=-1$:** $M=\begin{pmatrix}1&-1&1\\-1&1&-1\\0&-1&1\end{pmatrix}$. El menor $\begin{vmatrix}-1&1\\0&-1\end{vmatrix}=1\neq0$ (files $2$ i $3$, columnes $1$ i $2$), i $\lvert M\rvert=0$: $\operatorname{rang}(M)=2$.

    **b)** Per Sarrus, $\lvert N\rvert=(2+0+0)-(2a+0+3)=-1-2a$, que s'anul·la per a $a=-\dfrac12$. El menor $\begin{vmatrix}1&1\\3&2\end{vmatrix}=-1\neq0$ no depèn d'$a$.

    * **Si $a\neq-\dfrac12$:** $\operatorname{rang}(N)=3$.
    * **Si $a=-\dfrac12$:** $\operatorname{rang}(N)=2$.

### Exercici 47

**Rang d'una matriu que no és quadrada.** Troba el rang de la matriu següent segons els valors de $m$:

$$P=\begin{pmatrix}1&m&0&1\\m&1&m&0\\0&m&1&1\end{pmatrix}$$

??? note "Mostra la solució"

    $P$ és de dimensió $3\times4$, i per tant el rang és com a molt $3$. Busquem un menor d'ordre $3$ que no s'anul·li. Provem amb les columnes $1$, $2$ i $4$:

    $$\begin{vmatrix}1&m&1\\m&1&0\\0&m&1\end{vmatrix}=\left(1+0+m^2\right)-\left(0+0+m^2\right)=1$$

    Aquest menor val $1$ sigui quin sigui $m$. **$\operatorname{rang}(P)=3$ per a tots els valors de $m$.**

    Si haguéssim començat per les tres primeres columnes, hauríem obtingut $1-2m^2$, que s'anul·la per a $m=\pm\dfrac{\sqrt2}{2}$. Però això no vol dir que el rang baixi: per a aquests valors cal provar els altres menors d'ordre $3$, i n'hi ha un que no és zero.
