# Monotonia i extrems relatius

A l'apartat anterior hem vist que la derivada és el pendent de la recta tangent. Si el pendent és positiu, la tangent puja i, a prop del punt, la gràfica també; si és negatiu, baixa. Per tant, el **signe de la derivada** ens ha de dir on creix i on decreix una funció. I els punts on la gràfica passa de pujar a baixar, o al revés, són els seus **màxims i mínims**. En aquest apartat convertirem aquesta idea en un mètode per estudiar qualsevol funció derivable.

## Creixement i decreixement

!!! abstract "Definició: funció creixent i decreixent"
    Sigui $f$ una funció definida en un interval $I$. Per a qualssevol $x_1<x_2$ de l'interval:

    * $f$ és **estrictament creixent** en $I$ si $f(x_1)<f(x_2)$;
    * $f$ és **estrictament decreixent** en $I$ si $f(x_1)>f(x_2)$.

    Si les desigualtats no són estrictes ($\le$ o $\ge$), diem simplement que $f$ és **creixent** o **decreixent**. Una funció creixent o decreixent en $I$ s'anomena **monòtona** en $I$.

És a dir, una funció creixent conserva l'ordre: com més gran és $x$, més gran és $f(x)$. Fixa't que la definició no fa servir derivades; de fet, ni tan sols cal que la funció sigui contínua.

La propietat següent és la que farem servir a la pràctica: per saber si una funció creix, n'hi ha prou de mirar el signe de la seva derivada.

!!! tip "Propietat: signe de la derivada i monotonia"
    Sigui $f$ una funció derivable en un interval obert $I$.

    * Si $f'(x)>0$ per a tot $x\in I$, aleshores $f$ és **estrictament creixent** en $I$.
    * Si $f'(x)<0$ per a tot $x\in I$, aleshores $f$ és **estrictament decreixent** en $I$.

!!! example "**Exemple 1:** la funció exponencial"
    Comprova que $f(x)=e^x$ és estrictament creixent en tot $\mathbb{R}$.

    La derivada és $f'(x)=e^x$, que és **positiva** per a tot $x$. Per tant, $f$ és estrictament creixent en tot $\mathbb{R}$, com ja sabíem per la seva gràfica.

## Extrems relatius

!!! abstract "Definició: màxim i mínim relatiu"
    * $f$ té un **màxim relatiu** en $x=a$ si hi ha un interval obert al voltant d'$a$ on $f(x)\le f(a)$.
    * $f$ té un **mínim relatiu** en $x=a$ si hi ha un interval obert al voltant d'$a$ on $f(x)\ge f(a)$.

    Els màxims i mínims relatius s'anomenen **extrems relatius**. El punt de la gràfica és $\big(a,f(a)\big)$.

La paraula «relatiu» (o «local») vol dir que $f(a)$ és el valor més gran, o més petit, **a prop d'$a$**, però potser no a tot el domini. Al final de l'apartat veurem els extrems **absoluts**.

Si en un màxim la funció és derivable, la tangent no pot ser inclinada: si pugés, a la dreta hi hauria valors més grans; si baixés, n'hi hauria a l'esquerra. Ha de ser horitzontal.

!!! tip "Propietat: condició necessària d'extrem"
    Si $f$ té un extrem relatiu en $x=a$ i és derivable en $a$, aleshores $f'(a)=0$.

??? note "Demostració"
    Suposem que $f$ té un màxim relatiu en $a$. Aleshores, per a $h$ prou petit, $f(a+h)-f(a)\le0$.

    * Si $h>0$, el quocient $\dfrac{f(a+h)-f(a)}{h}$ és $\le0$; per tant, la derivada per la dreta és $f'(a^+)\le0$.
    * Si $h<0$, el quocient és $\ge0$; per tant, la derivada per l'esquerra és $f'(a^-)\ge0$.

    Com que $f$ és derivable en $a$, les dues derivades laterals coincideixen amb $f'(a)$, que ha de ser alhora $\le0$ i $\ge0$. Per tant, $f'(a)=0$. Per a un mínim, el raonament és el mateix amb les desigualtats girades.

Aquest resultat redueix molt la feina: els extrems només es poden trobar entre uns quants punts.

!!! abstract "Definició: punt crític"
    Un **punt crític** de $f$ és un punt $a$ del domini en què $f'(a)=0$ o bé $f$ no és derivable.

Si $f$ té un extrem relatiu en $a$, aleshores $a$ és un punt crític. El recíproc, però, no és cert.

!!! warning "Compte: $f'(a)=0$ no assegura que hi hagi un extrem"
    La funció $f(x)=x^3+3x^2+3x+2$ té derivada $f'(x)=3x^2+6x+3=3\,(x+1)^2$, que només s'anul·la en $x=-1$. Però $f'(x)>0$ a banda i banda de $-1$: la funció és creixent abans i després, i en $x=-1$ **no** hi ha cap extrem. Hi ha una tangent horitzontal que la gràfica travessa: és un **punt d'inflexió** amb tangent horitzontal, com el de $y=x^3$ a l'origen.

Per decidir si un punt crític és un màxim, un mínim o cap de les dues coses, mirem com canvia el signe de $f'$ al seu voltant:

!!! tip "Propietat: classificació dels punts crítics"
    Sigui $a$ un punt crític d'una funció contínua $f$.

    * Si $f'$ passa de **positiva a negativa** ($\nearrow$ a $\searrow$), en $a$ hi ha un **màxim relatiu**.
    * Si $f'$ passa de **negativa a positiva** ($\searrow$ a $\nearrow$), en $a$ hi ha un **mínim relatiu**.
    * Si $f'$ **no canvia de signe**, en $a$ no hi ha extrem.

## Guió per estudiar la monotonia i els extrems

1. **Domini** de $f$. Els punts que en queden fora també separen intervals.
2. **Derivada** $f'(x)$, simplificada i, si pot ser, factoritzada.
3. **Punts crítics**: solucions de $f'(x)=0$ i punts del domini on $f$ no és derivable.
4. Marquem a la recta real els punts crítics i els punts que no són del domini. La recta queda dividida en intervals.
5. **Signe de $f'$** en cada interval: n'hi ha prou de provar un valor qualsevol de l'interval, perquè dins de l'interval el signe no pot canviar. Si el denominador de $f'$ és sempre positiu, només cal mirar el numerador.
6. **Classificació** de cada punt crític segons el canvi de signe.
7. **Resposta**: intervals de creixement i de decreixement, i coordenades dels extrems.

!!! example "**Exemple 2:** una funció polinòmica"
    Estudia la monotonia i els extrems relatius de $f(x)=x^3-3x$.

    * Domini: $\mathbb{R}$.
    * Derivada: $f'(x)=3x^2-3=3\,(x-1)(x+1)$.
    * Punts crítics: $f'(x)=0\ \Leftrightarrow\ x=-1$ o $x=1$.
    * Signe de $f'$:

    | Interval | Signe de $f'$ | $f$ |
    |:--|:--|:--|
    | $(-\infty,-1)$ | $f'(-2)=9>0$ | creixent $\nearrow$ |
    | $(-1,1)$ | $f'(0)=-3<0$ | decreixent $\searrow$ |
    | $(1,+\infty)$ | $f'(2)=9>0$ | creixent $\nearrow$ |

    **Resposta:** $f$ és creixent en $(-\infty,-1)\cup(1,+\infty)$ i decreixent en $(-1,1)$. Té un **màxim relatiu** en $(-1,2)$ i un **mínim relatiu** en $(1,-2)$.

<div class="figura" markdown="1">
![Gràfica de y = x³ − 3x amb el màxim relatiu a (−1, 2) i el mínim relatiu a (1, −2), on la tangent és horitzontal](../img/derivades/extrems_cubica.svg)
</div>

!!! example "**Exemple 3:** una funció racional"
    Estudia la monotonia i els extrems relatius de $f(x)=\dfrac{x^2}{x^2-1}$.

    * Domini: $\mathbb{R}\setminus\{-1,1\}$.
    * Derivada:

    $$f'(x)=\frac{2x\left(x^2-1\right)-x^2\cdot2x}{\left(x^2-1\right)^2}=\frac{-2x}{\left(x^2-1\right)^2}$$

    * Punts crítics: $f'(x)=0\ \Leftrightarrow\ x=0$. Els punts $x=\pm1$ no són del domini, però també cal marcar-los.
    * El denominador de $f'$ és sempre positiu: el signe de $f'$ és el de $-2x$.

    | Interval | Signe de $f'$ | $f$ |
    |:--|:--|:--|
    | $(-\infty,-1)$ | $+$ | creixent $\nearrow$ |
    | $(-1,0)$ | $+$ | creixent $\nearrow$ |
    | $(0,1)$ | $-$ | decreixent $\searrow$ |
    | $(1,+\infty)$ | $-$ | decreixent $\searrow$ |

    **Resposta:** $f$ és creixent en $(-\infty,-1)\cup(-1,0)$ i decreixent en $(0,1)\cup(1,+\infty)$. Té un **màxim relatiu** en $(0,0)$ i cap mínim. En $x=\pm1$ hi ha asímptotes verticals, no extrems.

<div class="figura" markdown="1">
![Gràfica de y = x²/(x² − 1) amb asímptotes verticals x = −1 i x = 1, asímptota horitzontal y = 1 i un màxim relatiu a l'origen](../img/derivades/extrems_racional.svg)
</div>

!!! warning "Compte: no unifiquis intervals separats per un punt fora del domini"
    A l'exemple 3, $f$ és creixent en $(-\infty,-1)$ i en $(-1,0)$, però **no** en tota la unió: $f(-2)=\dfrac43$ és més gran que $f\left(-\dfrac12\right)=-\dfrac13$. Per això s'escriu la unió d'intervals, i no un sol interval.

Els punts on la funció no és derivable també poden ser extrems. Per això formen part dels punts crítics.

!!! example "**Exemple 4:** extrems on la funció no és derivable"
    Estudia la monotonia i els extrems relatius de $f(x)=\left|x^2-4\right|$.

    * Escrivim $f$ a trossos. Com que $x^2-4<0$ si $-2<x<2$:

    $$f(x)=\begin{cases}x^2-4, & x\le-2\\[4pt] 4-x^2, & -2<x<2\\[4pt] x^2-4, & x\ge2\end{cases}$$

    * Derivem cada tros: $f'(x)=2x$ si $|x|>2$ i $f'(x)=-2x$ si $|x|<2$. En $x=-2$ i en $x=2$ la derivada per l'esquerra val $-4$ i la derivada per la dreta, $4$: hi ha punts angulosos i $f$ no és derivable.
    * Punts crítics: $x=0$ (on $-2x=0$) i $x=\pm2$ (no derivable).

    | Interval | Signe de $f'$ | $f$ |
    |:--|:--|:--|
    | $(-\infty,-2)$ | $2x<0$ | decreixent $\searrow$ |
    | $(-2,0)$ | $-2x>0$ | creixent $\nearrow$ |
    | $(0,2)$ | $-2x<0$ | decreixent $\searrow$ |
    | $(2,+\infty)$ | $2x>0$ | creixent $\nearrow$ |

    **Resposta:** **mínims relatius** en $(-2,0)$ i $(2,0)$, punts angulosos, i **màxim relatiu** en $(0,4)$, amb tangent horitzontal.

<div class="figura" markdown="1">
![Gràfica de y = |x² − 4|, amb mínims angulosos a (−2, 0) i (2, 0) i un màxim amb tangent horitzontal a (0, 4)](../img/derivades/extrems_valor_absolut.svg)
</div>

## Problemes amb paràmetres

Sovint coneixem on és un extrem i hem de trobar els coeficients de la funció. Cada dada es tradueix en una equació:

* «$f$ té un extrem en $x=a$» (amb $f$ derivable) $\ \Rightarrow\ f'(a)=0$.
* «La gràfica passa per $(a,b)$» $\ \Rightarrow\ f(a)=b$.

!!! example "**Exemple 5:** trobar els coeficients"
    Troba $a$ i $b$ perquè $f(x)=x^3+ax^2+b$ tingui un extrem relatiu en el punt $(2,-3)$.

    * Extrem en $x=2$: $f'(x)=3x^2+2ax$, i $f'(2)=12+4a=0\ \Rightarrow\ a=-3$.
    * Passa per $(2,-3)$: $f(2)=8-12+b=-3\ \Rightarrow\ b=1$.

    **Comprovació:** $f(x)=x^3-3x^2+1$ té $f'(x)=3x\,(x-2)$, que passa de negativa a positiva en $x=2$. És un **mínim relatiu**.

## Extrems absoluts en un interval tancat

Un **màxim absolut** de $f$ en un interval és el valor més gran que hi pren la funció, i un **mínim absolut**, el més petit. Al tema anterior vam veure el [teorema de Weierstrass](../limits-continuitat/08_valors_intermedis_weierstrass.md): si $f$ és contínua en $[a,b]$, aquests valors existeixen. Ara ja sabem on buscar-los: o bé són extrems relatius, i per tant en un punt crític, o bé són en un dels **extrems de l'interval**.

!!! tip "Propietat: extrems absoluts en un interval tancat"
    Per trobar el màxim i el mínim absoluts d'una funció contínua $f$ en $[a,b]$:

    1. Trobem els punts crítics de $f$ que són dins de $(a,b)$.
    2. Calculem $f$ en aquests punts i en els extrems $a$ i $b$.
    3. El valor més gran és el màxim absolut, i el més petit, el mínim absolut.

!!! example "**Exemple 6:** màxim i mínim absoluts"
    Troba els extrems absoluts de $f(x)=x^3-3x$ en l'interval $[-2,3]$.

    Els punts crítics són $x=\pm1$, tots dos dins de l'interval. Avaluem:

    | $x$ | $f(x)$ |
    |:--|:--|
    | $-2$ (extrem de l'interval) | $-2$ |
    | $-1$ (punt crític) | $2$ |
    | $1$ (punt crític) | $-2$ |
    | $3$ (extrem de l'interval) | $18$ |

    **Resposta:** el **màxim absolut** és $18$, en $x=3$, i el **mínim absolut** és $-2$, que s'assoleix en $x=-2$ i en $x=1$. Fixa't que el màxim relatiu $(-1,2)$ no és el màxim absolut.

## Taula resum

| Volem… | Fem… |
|:--|:--|
| saber on creix o decreix $f$ | estudiar el signe de $f'$ |
| trobar els candidats a extrem | punts crítics: $f'(x)=0$ o $f$ no derivable |
| classificar un punt crític | canvi de signe de $f'$: $+\to-$ màxim, $-\to+$ mínim |
| fer servir un extrem conegut en $a$ | imposar $f'(a)=0$ |
| extrems absoluts en $[a,b]$ | comparar $f$ als punts crítics i als extrems de l'interval |

La primera derivada ens diu si la gràfica puja o baixa, però no com es corba. Dues funcions creixents poden fer-ho de maneres molt diferents: accelerant, com $e^x$, o frenant, com $\ln x$. A l'apartat següent veurem que la **derivada segona** ens dona aquesta informació.
