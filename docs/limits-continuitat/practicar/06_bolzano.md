# Teorema de Bolzano

Exercicis 43–53. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Per aplicar el teorema de Bolzano a $[a,b]$ cal comprovar dues hipòtesis: que $f$ és **contínua** a tot l'interval tancat i que $f(a)$ i $f(b)$ tenen **signes contraris**. Aleshores existeix almenys un $c\in(a,b)$ amb $f(c)=0$.

### Exercici 43

Comprova que les funcions següents compleixen les hipòtesis del teorema de Bolzano a l'interval indicat i justifica que hi tenen almenys una arrel:

- **a)** $f(x)=x^3-4x+1$ a $[0,1]$
- **b)** $g(x)=e^x-3x$ a $[0,1]$
- **c)** $h(x)=\ln x+x-2$ a $[1,e]$

??? note "Mostra la solució"

    **a)** $f$ és polinòmica, contínua a $[0,1]$. A més, $f(0)=1>0$ i $f(1)=1-4+1=-2<0$. **Resposta:** pel teorema de Bolzano, existeix $c\in(0,1)$ amb $f(c)=0$.

    **b)** $g$ és diferència d'una exponencial i un polinomi, contínua a $\mathbb{R}$. A més, $g(0)=1>0$ i $g(1)=e-3\approx-0{,}28<0$. **Resposta:** existeix $c\in(0,1)$ amb $g(c)=0$.

    **c)** $\ln x$ és contínua per a $x>0$, i per tant $h$ és contínua a $[1,e]$. A més, $h(1)=0+1-2=-1<0$ i $h(e)=1+e-2=e-1\approx1{,}72>0$. **Resposta:** existeix $c\in(1,e)$ amb $h(c)=0$.

### Exercici 44

Troba un interval de la forma $[k,k+1]$, amb $k\in\mathbb{Z}$, on es pugui assegurar que $f(x)=x^3+2x-5$ té almenys una arrel.

??? note "Mostra la solució"

    $f$ és polinòmica, i per tant contínua a tot $\mathbb{R}$. Busquem **per tempteig** dos enters consecutius amb valors de signe contrari:

    | $x$ | $0$ | $1$ | $2$ |
    |:-:|:-:|:-:|:-:|
    | $f(x)$ | $-5$ | $-2$ | $7$ |

    Hi ha canvi de signe entre $x=1$ i $x=2$. **Resposta:** pel teorema de Bolzano, $f$ té almenys una arrel a $[1,2]$.

### Exercici 45

Demostra que les gràfiques de $f(x)=\cos x$ i $g(x)=x$ es tallen en almenys un punt de l'interval $\left[0,\dfrac\pi2\right]$.

*Indicació:* fes servir la funció auxiliar $h(x)=f(x)-g(x)$.

??? note "Mostra la solució"

    Les gràfiques es tallen on $\cos x=x$, és a dir, on $h(x)=\cos x-x$ s'anul·la.

    * $h$ és contínua a $\mathbb{R}$ (diferència de funcions contínues).
    * $h(0)=\cos0-0=1>0$ i $h\left(\dfrac\pi2\right)=0-\dfrac\pi2\approx-1{,}57<0$.

    **Resposta:** pel teorema de Bolzano, existeix $c\in\left(0,\dfrac\pi2\right)$ amb $\cos c=c$: les gràfiques es tallen en el punt $(c,c)$.

### Exercici 46

Respon de manera raonada:

- **a)** Una funció compleix $f(-2)=-3$ i $f(2)=5$. Podem afirmar amb certesa que existeix $c\in(-2,2)$ amb $f(c)=0$?
- **b)** La funció $f(x)=x^2$ compleix $f(-1)=f(1)=1>0$. Vol dir això que no té cap zero a $(-1,1)$?
- **c)** Es pot aplicar el teorema de Bolzano a $f(x)=\dfrac{2x-1}{x-2}$ a l'interval $[1,3]$?

??? note "Mostra la solució"

    **a)** No. Hi ha canvi de signe, però no sabem si $f$ és contínua a $[-2,2]$. Si fa un salt, pot passar de negativa a positiva sense valer mai $0$.

    **b)** No. Si no hi ha canvi de signe, el teorema no diu res, ni que hi hagi zeros ni que no n'hi hagi. En aquest cas, de fet, $f(0)=0$.

    **c)** Hi ha canvi de signe: $f(1)=\dfrac{1}{-1}=-1$ i $f(3)=\dfrac51=5$. Però $f$ no és contínua en $x=2$, que és dins de l'interval. **Resposta:** no es pot aplicar. I, de fet, l'únic zero de $f$ és $x=\dfrac12$, que és fora de $[1,3]$.

### Exercici 47

Fes servir la propietat de **conservació del signe**:

- **a)** Demostra que $f(x)=\dfrac{1}{x^2+1}$ és positiva per a tot $x\in\mathbb{R}$.
- **b)** Justifica que $g(x)=x^4-4x^2+5$ no té cap arrel real i dedueix-ne el signe a tot $\mathbb{R}$.

??? note "Mostra la solució"

    Si una funció contínua en un interval no s'anul·la mai, té el mateix signe a tot l'interval. N'hi ha prou d'avaluar-la en un punt.

    **a)** $f$ és contínua a $\mathbb{R}$ (el denominador no s'anul·la mai) i no té zeros, perquè el numerador és $1$. Com que $f(0)=1>0$, **$f(x)>0$ per a tot $x$**.

    **b)** Fem el canvi $t=x^2$: $t^2-4t+5=0$ té discriminant $16-20=-4<0$, i per tant no té solucions. Així, $g$ no té arrels reals. És polinòmica (contínua) i $g(0)=5>0$. **Resposta:** $g(x)>0$ per a tot $x\in\mathbb{R}$.

### Exercici 48

Volem aproximar la solució real de l'equació $x^3-3=0$ a l'interval $[1,2]$.

- **a)** Comprova que $p(x)=x^3-3$ compleix les hipòtesis de Bolzano a $[1,2]$.
- **b)** Fes tres iteracions del **mètode de bisecció** i resumeix-les en una taula.
- **c)** Indica l'interval final i dona una aproximació de l'arrel amb una fita de l'error.
- **d)** Sense fer els càlculs, quantes iteracions caldrien com a mínim per garantir un error menor que $0{,}0001$?

??? note "Mostra la solució"

    **a)** $p$ és polinòmica (contínua), $p(1)=-2<0$ i $p(2)=5>0$.

    **b)** A cada pas avaluem el punt mig i ens quedem amb la meitat on hi ha canvi de signe. Cada fila comença amb l'interval que ha triat la fila anterior:

    | $k$ | $[a_k,b_k]$ | $m_k$ | $p(m_k)$ |
    |:-:|:-:|:-:|:-:|
    | $0$ | $[1,\,2]$ | $1{,}5$ | $0{,}38>0$ |
    | $1$ | $[1,\,1{,}5]$ | $1{,}25$ | $-1{,}05<0$ |
    | $2$ | $[1{,}25,\,1{,}5]$ | $1{,}375$ | $-0{,}40<0$ |
    | $3$ | $[1{,}375,\,1{,}5]$ | | |

    **c)** L'arrel és a $[1{,}375,\,1{,}5]$, de longitud $0{,}125$. Prenem el punt mig com a aproximació:

    $$c\approx1{,}4375,\qquad\text{error}\leq\frac{0{,}125}{2}=0{,}0625.$$

    El valor exacte és $\sqrt[3]{3}\approx1{,}4422$, i efectivament la diferència és més petita que la fita.

    **d)** Després de $k$ iteracions, prenent el punt mig, l'error és com a molt $\dfrac{b_0-a_0}{2^{k+1}}=\dfrac{1}{2^{k+1}}$. Volem $\dfrac{1}{2^{k+1}}<0{,}0001$, és a dir, $2^{k+1}>10\,000$. Com que $2^{13}=8192$ i $2^{14}=16\,384$, cal $k+1=14$. **Resposta:** $13$ iteracions.

### Exercici 49

Justifica que les funcions següents tenen almenys una arrel a l'interval indicat, o troba'n un d'amplitud $1$ i extrems enters. Si el teorema de Bolzano no es pot aplicar, explica per què.

- **a)** $g(x)=x^4-4x-1$ (troba un interval d'amplitud $1$)
- **b)** $h(x)=\dfrac{x}{x-1}-e^{-x}$ a $[2,3]$

??? note "Mostra la solució"

    **a)** $g$ és polinòmica. Fem tempteig:

    | $x$ | $-1$ | $0$ | $1$ | $2$ |
    |:-:|:-:|:-:|:-:|:-:|
    | $g(x)$ | $4$ | $-1$ | $-4$ | $7$ |

    **Resposta:** hi ha canvi de signe a $[-1,0]$ i a $[1,2]$, de manera que $g$ té almenys una arrel a cadascun d'aquests intervals.

    **b)** $h$ és contínua a $[2,3]$, perquè l'únic punt problemàtic és $x=1$. Però $h(2)=2-e^{-2}\approx1{,}86$ i $h(3)=\dfrac32-e^{-3}\approx1{,}45$ són tots dos positius. **Resposta:** no hi ha canvi de signe i el teorema **no es pot aplicar**. De fet, per a $x>1$ es compleix $\dfrac{x}{x-1}>1>e^{-x}$, i $h$ no s'anul·la mai.

### Exercici 50

Comprova que les equacions següents tenen almenys una solució real:

- **a)** $e^x=3-x$
- **b)** $x^3=3x-1$

??? note "Mostra la solució"

    Passem-ho tot a un costat i apliquem Bolzano a la funció auxiliar.

    **a)** $f(x)=e^x+x-3$, contínua a $\mathbb{R}$. $f(0)=-2<0$ i $f(1)=e-2\approx0{,}72>0$. **Resposta:** hi ha una solució a $(0,1)$.

    **b)** $f(x)=x^3-3x+1$, polinòmica. $f(0)=1>0$ i $f(1)=-1<0$. **Resposta:** hi ha una solució a $(0,1)$.

    Si continuem el tempteig de l'apartat b), $f(-2)=-1$, $f(-1)=3$ i $f(2)=3$: hi ha canvis de signe a $[-2,-1]$, $[0,1]$ i $[1,2]$. Com que un polinomi de grau $3$ té com a molt tres arrels, en té exactament **tres**, una a cada interval.

### Exercici 51

Demostra que qualsevol polinomi de grau $3$, $P(x)=a_3x^3+a_2x^2+a_1x+a_0$ amb $a_3\neq0$, té almenys una arrel real.

*Indicació:* estudia els límits de $P(x)$ quan $x\to\pm\infty$.

??? note "Mostra la solució"

    Suposem $a_3>0$ (l'altre cas és igual, amb els signes canviats). A l'infinit, $P$ es comporta com $a_3x^3$:

    $$\lim_{x\to-\infty}P(x)=-\infty,\qquad\lim_{x\to+\infty}P(x)=+\infty.$$

    Per tant, existeix un nombre $a$ prou negatiu amb $P(a)<0$ i un nombre $b$ prou gran amb $P(b)>0$. $P$ és contínua a $[a,b]$, i pel teorema de Bolzano existeix $c\in(a,b)$ amb $P(c)=0$.

    El mateix raonament val per a qualsevol polinomi de **grau senar**. Amb grau parell no funciona: per exemple, $x^2+1$ no té arrels reals.

### Exercici 52

Respon de manera raonada:

- **a)** Demostra que, si $f$ és contínua a $[a,b]$ i no té cap zero en aquest interval, aleshores $f$ té el mateix signe a tot l'interval.
- **b)** Considera $f(x)=\begin{cases} -1 & \text{si } x<0\\ 1 & \text{si } x\geq0\end{cases}$ a l'interval $[-1,1]$. Comprova que $f(-1)\cdot f(1)<0$, però que $f$ no té cap zero. Contradiu el teorema de Bolzano?

??? note "Mostra la solució"

    **a)** Ho fem per reducció a l'absurd. Si $f$ canviés de signe, hi hauria dos punts $p,q\in[a,b]$ amb $f(p)<0$ i $f(q)>0$. Com que $f$ és contínua a l'interval entre $p$ i $q$, pel teorema de Bolzano s'hi anul·laria en algun punt, i això contradiu que $f$ no té zeros. Per tant, el signe és el mateix a tot $[a,b]$.

    **b)** $f(-1)\cdot f(1)=(-1)\cdot1=-1<0$, i $f$ només pren els valors $-1$ i $1$: no s'anul·la mai. No contradiu el teorema perquè $f$ **no és contínua** en $x=0$ (hi té un salt finit), i per tant no compleix les hipòtesis.

### Exercici 53

**Valors intermedis i Weierstrass.**

- **a)** Justifica que $f(x)=x^3-x+1$ pren el valor $5$ en algun punt de l'interval $(1,2)$.
- **b)** Justifica que $g(x)=\dfrac{1}{x-2}$ té màxim i mínim absoluts a l'interval $[0,1]$, i calcula'ls sabent que $g$ és decreixent en aquest interval.
- **c)** Es pot aplicar el teorema de Weierstrass a la mateixa funció $g$ a l'interval $[1,3]$?

??? note "Mostra la solució"

    **a)** $f$ és polinòmica (contínua), $f(1)=1$ i $f(2)=7$. Com que $1<5<7$, pel teorema dels valors intermedis existeix $c\in(1,2)$ amb $f(c)=5$.

    **b)** $g$ només és discontínua en $x=2$, que és fora de $[0,1]$. Per tant, és contínua a l'interval tancat $[0,1]$, i pel teorema de Weierstrass hi té màxim i mínim absoluts. Com que és decreixent, el màxim és a l'extrem esquerre i el mínim al dret:

    $$g(0)=-\frac12\ \ (\text{màxim}),\qquad g(1)=-1\ \ (\text{mínim}).$$

    **c)** No: $x=2$ és dins de $[1,3]$ i $g$ no hi és contínua. De fet, quan $x\to2^-$, $g(x)\to-\infty$, i quan $x\to2^+$, $g(x)\to+\infty$: a $[1,3]$ la funció no té ni màxim ni mínim.
