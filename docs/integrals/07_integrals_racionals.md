# Integrals racionals

Una **funció racional** és un quocient de polinomis, $\dfrac{P(x)}{Q(x)}$. Algunes ja les sabem integrar: si el numerador és la derivada del denominador, la integral és un logaritme. Però $\displaystyle\int\frac{1}{x^2-1}\,dx$ o $\displaystyle\int\frac{x^2+1}{x-1}\,dx$ no són quasi immediates. En aquest **apartat extra** veurem com integrar-les quan el denominador és de grau $1$ o $2$ i té arrels reals. La idea és descompondre la fracció en una suma de fraccions més senzilles que sí que són immediates.

## Pas previ: és logarítmica?

Abans de començar qualsevol càlcul, convé mirar si el numerador és, llevat d'una constant, la derivada del denominador. En aquest cas, la integral és de tipus logarítmic i no cal fer res més.

!!! example "**Exemple 1:** una racional que és logarítmica"
    Calcula $\displaystyle\int\frac{2x+1}{x^2+x-6}\,dx$ i $\displaystyle\int\frac{x}{x^2-1}\,dx$.

    * La derivada de $x^2+x-6$ és $2x+1$: $\displaystyle\int\frac{2x+1}{x^2+x-6}\,dx=\ln\left\lvert x^2+x-6\right\rvert+C$.
    * La derivada de $x^2-1$ és $2x$, i al numerador hi ha $x$:

    $$\begin{aligned}\int\frac{x}{x^2-1}\,dx&=\frac12\int\frac{2x}{x^2-1}\,dx\\[6pt]&=\frac12\ln\left\lvert x^2-1\right\rvert+C\end{aligned}$$

## Numerador de grau més gran o igual: divisió

Si el grau del numerador és **més gran o igual** que el del denominador, primer fem la divisió de polinomis. Si $C(x)$ és el quocient i $R(x)$ el residu,

$$\begin{gathered}P(x)=Q(x)\cdot C(x)+R(x)\\[6pt]\Longrightarrow\quad \frac{P(x)}{Q(x)}=C(x)+\frac{R(x)}{Q(x)}\end{gathered}$$

El quocient és un polinomi, que s'integra directament, i la fracció que queda té el numerador de grau més petit que el denominador.

!!! example "**Exemple 2:** denominador de grau 1"
    Calcula $\displaystyle\int\frac{x^2+1}{x-1}\,dx$.

    Dividim $x^2+1$ entre $x-1$ (per exemple, amb la regla de Ruffini): el quocient és $x+1$ i el residu, $2$. Per tant,

    $$\frac{x^2+1}{x-1}=x+1+\frac{2}{x-1}$$

    $$\begin{aligned}\int\frac{x^2+1}{x-1}\,dx&=\int\left(x+1+\frac{2}{x-1}\right)dx\\[6pt]&=\frac{x^2}{2}+x+2\ln\lvert x-1\rvert+C\end{aligned}$$

Quan el denominador és de grau $1$, la fracció que queda després de dividir sempre és del tipus $\dfrac{A}{x-a}$, que s'integra amb un logaritme:

$$\int\frac{A}{x-a}\,dx=A\ln\lvert x-a\rvert+C$$

## Denominador de grau 2 amb dues arrels reals diferents

Suposem que el numerador ja és de grau més petit que el denominador, i que el denominador té dues arrels reals diferents $a$ i $b$, de manera que $Q(x)=(x-a)(x-b)$. Llavors la fracció es pot escriure com una suma de dues fraccions **simples**:

$$\frac{P(x)}{(x-a)(x-b)}=\frac{A}{x-a}+\frac{B}{x-b}$$

on $A$ i $B$ són nombres. Cadascuna de les fraccions simples dona un logaritme.

!!! tip "Propietat: descomposició en fraccions simples (arrels simples)"
    Per trobar $A$ i $B$:

    1. Factoritzem el denominador: $Q(x)=(x-a)(x-b)$. Si el coeficient principal no és $1$, el traiem fora de la integral.
    2. Escrivim la igualtat $\dfrac{P(x)}{(x-a)(x-b)}=\dfrac{A}{x-a}+\dfrac{B}{x-b}$ i fem comú denominador: $P(x)=A(x-b)+B(x-a)$.
    3. Donem a $x$ els valors de les arrels: amb $x=a$ s'anul·la el terme de $B$ i trobem $A$; amb $x=b$ trobem $B$.

!!! example "**Exemple 3:** dues arrels simples"
    Calcula $\displaystyle\int\frac{x+5}{x^2+x-2}\,dx$.

    * El numerador no és la derivada del denominador ($2x+1$), i el seu grau és més petit. Factoritzem: $x^2+x-2=0\ \Leftrightarrow\ x=1,\ x=-2$, i per tant $x^2+x-2=(x-1)(x+2)$.
    * Descomposició:

    $$\begin{gathered}\frac{x+5}{(x-1)(x+2)}=\frac{A}{x-1}+\frac{B}{x+2}\\[6pt]\Rightarrow\quad  x+5=A(x+2)+B(x-1)\end{gathered}$$

    * Per a $x=1$: $6=3A\ \Rightarrow\ A=2$. Per a $x=-2$: $3=-3B\ \Rightarrow\ B=-1$.
    * Integrem:

    $$\begin{aligned}\int\frac{x+5}{x^2+x-2}\,dx&=\int\left(\frac{2}{x-1}-\frac{1}{x+2}\right)dx\\[6pt]&=2\ln\lvert x-1\rvert-\ln\lvert x+2\rvert+C\end{aligned}$$

!!! example "**Exemple 4:** la integral de la introducció"
    Calcula $\displaystyle\int\frac{1}{x^2-1}\,dx$.

    $$\begin{gathered}\frac{1}{(x-1)(x+1)}=\frac{A}{x-1}+\frac{B}{x+1}\\[6pt]\Rightarrow\quad 1=A(x+1)+B(x-1)\end{gathered}$$

    Per a $x=1$: $A=\dfrac12$. Per a $x=-1$: $B=-\dfrac12$. Per tant,

    $$\begin{aligned}\int\frac{1}{x^2-1}\,dx&=\frac12\ln\lvert x-1\rvert-\frac12\ln\lvert x+1\rvert+C\\[6pt]&=\frac12\ln\left\lvert\frac{x-1}{x+1}\right\rvert+C\end{aligned}$$

## Denominador de grau 2 amb una arrel doble

Si el denominador té una arrel doble, $Q(x)=(x-a)^2$, la descomposició és diferent: les dues fraccions simples tenen el mateix factor, una amb exponent $1$ i l'altra amb exponent $2$.

$$\frac{P(x)}{(x-a)^2}=\frac{A}{x-a}+\frac{B}{(x-a)^2}$$

La primera dona un logaritme, i la segona, una potència:

$$\int\frac{B}{(x-a)^2}\,dx=B\int(x-a)^{-2}\,dx=-\frac{B}{x-a}+C$$

!!! example "**Exemple 5:** una arrel doble"
    Calcula $\displaystyle\int\frac{3x+1}{x^2-2x+1}\,dx$.

    * Factoritzem: $x^2-2x+1=(x-1)^2$.
    * Descomposició: $\dfrac{3x+1}{(x-1)^2}=\dfrac{A}{x-1}+\dfrac{B}{(x-1)^2}\ \Rightarrow\ 3x+1=A(x-1)+B$.
    * Per a $x=1$: $B=4$. Comparant els coeficients de $x$: $A=3$.
    * Integrem:

    $$\begin{aligned}\int\frac{3x+1}{(x-1)^2}\,dx&=\int\left(\frac{3}{x-1}+\frac{4}{(x-1)^2}\right)dx\\[6pt]&=3\ln\lvert x-1\rvert-\frac{4}{x-1}+C\end{aligned}$$

!!! note "I si el denominador no té arrels reals?"
    Si el denominador de grau $2$ no té arrels reals, com $x^2+1$ o $x^2+2x+5$, no es pot factoritzar i la integral sol donar una arc tangent. Per exemple, $\displaystyle\int\frac{1}{1+x^2}\,dx=\arctan x+C$. Els casos generals queden fora d'aquest curs.

## Un exemple complet

!!! example "**Exemple 6:** divisió i logaritme"
    Calcula $\displaystyle\int\frac{x^3}{x^2-1}\,dx$.

    * El grau del numerador és més gran: dividim. $x^3=(x^2-1)\cdot x+x$, i per tant

    $$\frac{x^3}{x^2-1}=x+\frac{x}{x^2-1}$$

    * La fracció que queda és logarítmica (exemple 1):

    $$\int\frac{x^3}{x^2-1}\,dx=\frac{x^2}{2}+\frac12\ln\left\lvert x^2-1\right\rvert+C$$

!!! example "**Exemple 7:** una integral definida"
    Calcula $\displaystyle\int_2^3\frac{1}{x^2-1}\,dx$.

    Amb la primitiva de l'exemple 4:

    $$\begin{aligned}\int_2^3\frac{dx}{x^2-1}&=\left[\frac12\ln\left\lvert\frac{x-1}{x+1}\right\rvert\right]_2^3\\[6pt]&=\frac12\left(\ln\frac12-\ln\frac13\right)=\frac12\ln\frac32\approx0{,}20\end{aligned}$$

## Taula resum

| Cas | Què cal fer |
|:--|:--|
| el numerador és la derivada del denominador (llevat d'una constant) | logaritme directament |
| grau del numerador $\geq$ grau del denominador | dividir: $\dfrac PQ=C+\dfrac RQ$ |
| denominador de grau $1$ | $\int\dfrac{A}{x-a}\,dx=A\ln\lvert x-a\rvert$ |
| dues arrels reals diferents | $\dfrac{A}{x-a}+\dfrac{B}{x-b}$: dos logaritmes |
| una arrel doble | $\dfrac{A}{x-a}+\dfrac{B}{(x-a)^2}$: un logaritme i una potència |

Amb això acabem els mètodes d'integració del tema. A la nota històrica veurem com van anar sorgint aquestes idees, des dels grecs fins a l'actualitat.
