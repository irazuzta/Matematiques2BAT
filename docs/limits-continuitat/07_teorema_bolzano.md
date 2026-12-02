# El teorema de Bolzano

Moltes equacions no es poden resoldre amb les eines algebraiques que coneixem: $x^3-3x-1=0$, $e^x=3-x$ o $\cos x=x$, per exemple. Però sovint no ens cal el valor exacte de la solució: n'hi ha prou de saber que **existeix** i, si de cas, d'aproximar-la. El **teorema de Bolzano** fa exactament això, i és la primera gran conseqüència de la continuïtat que hem estudiat a l'apartat anterior.

## Enunciat

La idea és molt intuïtiva. Si una funció contínua és negativa en un punt i positiva en un altre, la seva gràfica ha de passar de sota l'eix $X$ a sobre sense fer cap salt: per força ha de tallar l'eix pel camí.

!!! abstract "Definició: zero d'una funció"
    Un nombre $c$ és un **zero** (o una **arrel**) de la funció $f$ si $f(c)=0$. Gràficament, és un punt on la gràfica talla l'eix $X$.

!!! tip "Teorema de Bolzano"
    Sigui $f$ una funció **contínua** en l'interval tancat $[a,b]$. Si $f(a)$ i $f(b)$ tenen **signes diferents**, és a dir, $f(a)\cdot f(b)<0$, aleshores existeix **almenys un** punt $c\in(a,b)$ tal que

    $$f(c)=0.$$

<div class="figura" markdown="1">
![Teorema de Bolzano: una funció contínua amb f(a) < 0 i f(b) > 0 talla l'eix X en un punt c entre a i b](../img/limits-continuitat/bolzano.svg)
</div>

Cal tenir clar què diu i què no diu el teorema:

* La **continuïtat en tot $[a,b]$** és imprescindible. Si la funció fa un salt, pot canviar de signe sense passar per zero.
* És un teorema d'**existència**: garanteix que hi ha almenys un zero, però n'hi pot haver més d'un.
* **No dona el valor** de $c$; només el localitza dins de l'interval $(a,b)$.

## Com s'aplica

!!! tip "Guió per aplicar el teorema de Bolzano"
    1. **Continuïtat.** Comprovem que $f$ és contínua en tot l'interval tancat $[a,b]$.
    2. **Signes.** Calculem $f(a)$ i $f(b)$ i comprovem que tenen signes contraris.
    3. **Conclusió.** Pel teorema de Bolzano, existeix almenys un $c\in(a,b)$ amb $f(c)=0$.

!!! example "**Exemple 1:** existència d'un zero"
    Demostra que $f(x)=x^3-3x-1$ té almenys un zero a l'interval $[1,2]$.

    * **Continuïtat:** $f$ és polinòmica, i per tant contínua a tot $\mathbb{R}$; en particular, a $[1,2]$.
    * **Signes:**

        $$\begin{gathered}
        f(1)=1-3-1=-3<0,\\[5pt]
        f(2)=8-6-1=1>0.
        \end{gathered}$$

    * **Conclusió:** pel teorema de Bolzano, existeix almenys un $c\in(1,2)$ tal que $f(c)=0$.

    És la funció de la figura anterior, amb $a=1$ i $b=2$.

### Solucions d'equacions

El teorema parla de zeros d'una funció, però el podem fer servir per a qualsevol equació $g(x)=h(x)$. N'hi ha prou de passar-ho tot a un costat i definir la **funció auxiliar** $f(x)=g(x)-h(x)$: les solucions de l'equació són exactament els zeros de $f$.

!!! example "**Exemple 2:** una equació amb una funció auxiliar"
    Comprova que l'equació $x^3=2x+2$ té almenys una solució a l'interval $[1,2]$.

    Definim $f(x)=x^3-2x-2$, de manera que $f(x)=0 \Leftrightarrow x^3=2x+2$.

    * $f$ és polinòmica, i per tant contínua a $[1,2]$.
    * $f(1)=1-2-2=-3<0$ i $f(2)=8-4-2=2>0$.

    Pel teorema de Bolzano, existeix $c\in(1,2)$ amb $f(c)=0$, és a dir, $c^3=2c+2$: **l'equació té almenys una solució a $(1,2)$**.

Si l'enunciat no dona l'interval, el busquem **per tempteig**: avaluem la funció en uns quants enters fins que trobem dos valors consecutius amb signe diferent.

### Quan no es pot aplicar

!!! example "**Exemple 3:** la continuïtat és necessària"
    Es pot aplicar el teorema de Bolzano a $h(x)=\dfrac{1}{x}$ a l'interval $[-1,1]$?

    Hi ha canvi de signe: $h(-1)=-1<0$ i $h(1)=1>0$. Però $h$ **no és contínua** a $[-1,1]$, perquè té una discontinuïtat de salt infinit en $x=0$, que és dins de l'interval. Per tant, el teorema **no es pot aplicar**. I, de fet, la conclusió és falsa: $\dfrac1x$ no s'anul·la mai.

!!! warning "Compte: si no es compleixen les hipòtesis, el teorema no diu res"
    Quan falla alguna hipòtesi, no podem concloure ni que hi ha zero ni que no n'hi ha. Per exemple, $f(x)=x^2$ a $[-1,1]$ no canvia de signe als extrems ($f(-1)=f(1)=1>0$) i, tot i així, té un zero en $x=0$.

## Conservació del signe

Del teorema de Bolzano se'n dedueix una conseqüència molt útil. Si una funció contínua canviés de signe dins d'un interval, hi hauria d'haver un zero. Per tant:

!!! tip "Propietat: conservació del signe"
    Si $f$ és contínua en un interval $I$ i **no s'anul·la** en cap punt d'$I$, aleshores $f$ té el **mateix signe** a tot $I$.

A la pràctica, això vol dir que per conèixer el signe d'una funció contínua entre dos zeros consecutius n'hi ha prou d'avaluar-la en **un sol punt** de l'interval.

!!! example "**Exemple 4:** una funció sempre positiva"
    Justifica que $f(x)=x^2+2x+3$ és positiva per a tot $x\in\mathbb{R}$.

    * $f$ és polinòmica, i per tant contínua a tot $\mathbb{R}$.
    * $f$ no té zeros: el discriminant de $x^2+2x+3=0$ és $4-12=-8<0$.
    * Per la conservació del signe, $f$ té el mateix signe a tot $\mathbb{R}$. Com que $f(0)=3>0$, **$f(x)>0$ per a tot $x$**.

## Aproximació d'arrels: el mètode de bisecció

El teorema de Bolzano no calcula l'arrel, però el podem aplicar **repetidament** per acorralar-la tant com vulguem. És el **mètode de bisecció**:

!!! tip "Mètode de bisecció"
    Partim d'un interval $[a_0,b_0]$ on $f$ és contínua i $f(a_0)\cdot f(b_0)<0$.

    1. Calculem el punt mig $m_0=\dfrac{a_0+b_0}{2}$ i avaluem $f(m_0)$.
    2. Si $f(m_0)=0$, ja tenim l'arrel.
    3. Si no, ens quedem amb la meitat, $[a_0,m_0]$ o $[m_0,b_0]$, on hi ha **canvi de signe**. És el nou interval $[a_1,b_1]$.
    4. Repetim el procés fins que l'interval sigui prou petit.

Cada pas divideix la longitud de l'interval entre $2$. Després de $k$ passos l'arrel és dins d'un interval de longitud $\dfrac{b_0-a_0}{2^k}$, i si prenem el seu punt mig com a aproximació, l'error és com a molt la meitat:

$$\text{error}\leq\frac{b_0-a_0}{2^{k+1}}.$$

!!! example "**Exemple 5:** aproximar una arrel amb un error menor que $0{,}1$"
    Aproxima l'arrel de $f(x)=x^3-3x-1$ a l'interval $[1,2]$ amb un error menor que $0{,}1$.

    **Nombre de passos.** Volem $\dfrac{1}{2^{k+1}}<0{,}1$, és a dir, $2^{k+1}>10$. Amb $k=3$ passos, $2^4=16>10$.

    **Iteracions.** Sabem que $f(1)<0$ i $f(2)>0$. A cada pas mirem el signe al punt mig:

    | $k$ | $[a_k,b_k]$ | $m_k$ | $f(m_k)$ |
    |:-:|:-:|:-:|:-:|
    | $0$ | $[1,\,2]$ | $1{,}5$ | $-2{,}125<0$ |
    | $1$ | $[1{,}5,\,2]$ | $1{,}75$ | $-0{,}89<0$ |
    | $2$ | $[1{,}75,\,2]$ | $1{,}875$ | $-0{,}03<0$ |
    | $3$ | $[1{,}875,\,2]$ | $1{,}9375$ | |

    Com que $f(m_k)$ ha sortit negatiu cada vegada, l'arrel sempre és a la meitat de la dreta. Després de tres passos l'arrel és dins de $[1{,}875,\,2]$, que té longitud $0{,}125$. Prenem el punt mig com a aproximació:

    $$\begin{gathered}
    c\approx1{,}94,\\[5pt]
    \text{amb error}\leq\frac{0{,}125}{2}=0{,}0625<0{,}1.
    \end{gathered}$$

    El valor real és $c\approx1{,}88$, i efectivament la diferència és més petita que $0{,}0625$.

## Taula resum

| Pregunta | Eina |
|:--|:--|
| Té $f$ algun zero a $[a,b]$? | Bolzano: $f$ contínua a $[a,b]$ i $f(a)\cdot f(b)<0$ |
| Té solució l'equació $g(x)=h(x)$? | Bolzano aplicat a $f(x)=g(x)-h(x)$ |
| Quin signe té $f$ en un interval sense zeros? | conservació del signe: avaluem en un punt |
| Quant val, aproximadament, el zero? | mètode de bisecció, amb error $\leq\dfrac{b_0-a_0}{2^{k+1}}$ |

El teorema de Bolzano té dos germans que també depenen només de la continuïtat: el teorema dels **valors intermedis** i el teorema de **Weierstrass**. Els veurem a l'apartat següent.
