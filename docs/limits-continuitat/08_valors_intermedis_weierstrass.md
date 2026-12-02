# Valors intermedis i teorema de Weierstrass

El teorema de Bolzano diu que una funció contínua que passa de negativa a positiva ha de passar pel valor $0$. Però el valor $0$ no té res d'especial: el mateix raonament val per a **qualsevol valor** comprès entre $f(a)$ i $f(b)$. Aquest és el **teorema dels valors intermedis**. En aquest apartat extra el veurem juntament amb el **teorema de Weierstrass**, que garanteix que una funció contínua en un interval tancat té un valor màxim i un valor mínim.

## Teorema dels valors intermedis

!!! tip "Teorema dels valors intermedis"
    Sigui $f$ una funció **contínua** en l'interval tancat $[a,b]$ amb $f(a)\neq f(b)$. Aleshores $f$ pren **tots els valors** compresos entre $f(a)$ i $f(b)$: per a cada nombre $k$ entre $f(a)$ i $f(b)$ existeix almenys un $c\in(a,b)$ tal que

    $$f(c)=k.$$

Gràficament: qualsevol recta horitzontal $y=k$ situada entre les altures $f(a)$ i $f(b)$ talla la gràfica de $f$ almenys una vegada entre $a$ i $b$. Com passava amb Bolzano, el teorema garanteix que el punt $c$ existeix, però no diu quant val ni si n'hi ha només un.

??? note "Demostració"
    Suposem $f(a)<k<f(b)$ (l'altre cas és anàleg) i considerem la funció auxiliar $g(x)=f(x)-k$.

    * $g$ és contínua a $[a,b]$, perquè és la diferència de dues funcions contínues.
    * $g(a)=f(a)-k<0$ i $g(b)=f(b)-k>0$.

    Pel teorema de Bolzano, existeix $c\in(a,b)$ amb $g(c)=0$, és a dir, $f(c)=k$.

!!! example "**Exemple 1:** una funció que pren un valor concret"
    Justifica que existeix un $c\in(1,2)$ tal que $c^3+c=5$.

    * $f(x)=x^3+x$ és polinòmica, i per tant contínua a $[1,2]$.
    * $f(1)=2$ i $f(2)=10$.

    Com que $2<5<10$, pel teorema dels valors intermedis existeix $c\in(1,2)$ amb $f(c)=5$, és a dir, $c^3+c=5$.

!!! example "**Exemple 2:** comprovem el resultat amb una funció que sabem invertir"
    Justifica que $f(x)=2^x$ pren el valor $5$ en algun punt de l'interval $(0,3)$ i troba'l.

    * $f$ és exponencial, i per tant contínua a tot $\mathbb{R}$.
    * $f(0)=1$ i $f(3)=8$, i $1<5<8$.

    Pel teorema dels valors intermedis, existeix $c\in(0,3)$ amb $2^c=5$. En aquest cas el podem calcular amb logaritmes:

    $$c=\log_2 5=\frac{\ln 5}{\ln 2}\approx2{,}32,$$

    que, efectivament, és dins de l'interval $(0,3)$.

## Teorema de Weierstrass

Ara ens preguntem una altra cosa: una funció contínua en un interval, arriba a tenir un valor més gran que tots els altres? I un de més petit?

!!! abstract "Definició: màxim i mínim absoluts"
    Sigui $f$ una funció definida en un interval $I$.

    * $f$ té un **màxim absolut** en $x_1\in I$ si $f(x)\leq f(x_1)$ per a tot $x\in I$. El valor $M=f(x_1)$ és el valor màxim.
    * $f$ té un **mínim absolut** en $x_2\in I$ si $f(x)\geq f(x_2)$ per a tot $x\in I$. El valor $m=f(x_2)$ és el valor mínim.

!!! tip "Teorema de Weierstrass"
    Si $f$ és **contínua** en l'interval **tancat** $[a,b]$, aleshores $f$ assoleix un **màxim absolut** i un **mínim absolut** en $[a,b]$: existeixen $x_1,x_2\in[a,b]$ tals que

    $$f(x_2)\leq f(x)\leq f(x_1)\quad\text{per a tot }x\in[a,b].$$

<div class="figura" markdown="1">
![Funció contínua a l'interval [a,b] amb el valor màxim M i el valor mínim m; una recta horitzontal y = k entre m i M talla la gràfica](../img/limits-continuitat/weierstrass.svg)
</div>

A la figura, la funció assoleix el màxim $M$ i el mínim $m$ en punts interiors de l'interval, però també els podria assolir als extrems $a$ o $b$. La recta $y=k$ il·lustra el teorema dels valors intermedis: com que $k$ és entre $m$ i $M$, la gràfica la talla (en aquest cas, dues vegades).

El teorema de Weierstrass també és un teorema d'existència: assegura que el màxim i el mínim hi són, però no diu on. Per trobar-los en general necessitarem les **derivades**, que estudiarem al tema següent.

!!! example "**Exemple 3:** màxim i mínim d'una paràbola en un interval tancat"
    Troba el màxim i el mínim absoluts de $f(x)=x^2-2x$ a l'interval $[0,3]$.

    * $f$ és polinòmica, i per tant contínua a $[0,3]$. Pel teorema de Weierstrass, el màxim i el mínim absoluts existeixen.
    * La gràfica és una paràbola oberta cap amunt amb el vèrtex en $x=-\dfrac{b}{2a}=1$, que és dins de l'interval: $f(1)=-1$.
    * Als extrems: $f(0)=0$ i $f(3)=3$.

    El **mínim absolut** és $m=-1$, en $x=1$ (el vèrtex), i el **màxim absolut** és $M=3$, en $x=3$ (un extrem de l'interval).

Si ajuntem els dos teoremes, obtenim una descripció completa del conjunt de valors que pren una funció contínua en un interval tancat: no hi ha valors per sobre de $M$ ni per sota de $m$, i pel teorema dels valors intermedis es prenen tots els valors entre $m$ i $M$.

!!! tip "Propietat: imatge d'un interval tancat"
    Si $f$ és contínua a $[a,b]$ i $m$ i $M$ són els seus valors mínim i màxim, aleshores la funció pren exactament tots els valors de l'interval $[m,M]$:

    $$f\big([a,b]\big)=[m,M].$$

A l'exemple 3, per tant, $f(x)=x^2-2x$ pren a $[0,3]$ exactament tots els valors de l'interval $[-1,3]$.

### Les hipòtesis són necessàries

!!! example "**Exemple 4:** què passa si l'interval no és tancat o la funció no és contínua"
    * $f(x)=\dfrac1x$ és contínua a l'interval $(0,1]$, però **no té màxim**: quan $x\to0^+$, els valors creixen sense límit. L'interval no és tancat.
    * $g(x)=x$ és contínua a $(0,1)$ i **no té ni màxim ni mínim**: s'acosta tant com vulguem a $0$ i a $1$, però no els arriba a prendre.
    * La funció definida a trossos

        $$h(x)=\begin{cases} x & \text{si } 0\leq x<1\\ 0 & \text{si } x=1\end{cases}$$

        està definida a l'interval tancat $[0,1]$, però **no té màxim**: pren valors tan a prop d'$1$ com vulguem, però mai el valor $1$. Falla la continuïtat en $x=1$.

!!! warning "Compte: Weierstrass no diu res si falla alguna hipòtesi"
    Si la funció no és contínua o l'interval no és tancat, el teorema no s'aplica, però això no vol dir que no hi hagi màxim o mínim. Per exemple, $f(x)=x^2$ a l'interval obert $(-1,1)$ té un mínim absolut en $x=0$, tot i que no té màxim.

## Taula resum

| Teorema | Hipòtesis | Conclusió |
|:--|:--|:--|
| Bolzano | $f$ contínua a $[a,b]$ i $f(a)\cdot f(b)<0$ | existeix $c\in(a,b)$ amb $f(c)=0$ |
| Valors intermedis | $f$ contínua a $[a,b]$ i $k$ entre $f(a)$ i $f(b)$ | existeix $c\in(a,b)$ amb $f(c)=k$ |
| Weierstrass | $f$ contínua a $[a,b]$ | $f$ té màxim i mínim absoluts a $[a,b]$ |

Tots tres són teoremes d'**existència** i tots tres necessiten que $f$ sigui **contínua en un interval tancat**. Amb això acabem la teoria del tema; a la nota històrica veurem com es va arribar a aquestes idees.
