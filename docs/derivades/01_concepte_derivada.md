# Concepte de derivada

Al tema anterior hem fet servir els límits per estudiar com es comporta una funció prop d'un punt i a l'infinit. Ara els farem servir per respondre una pregunta diferent: **amb quina rapidesa canvia** una funció. És la pregunta que hi ha darrere de la velocitat d'un mòbil, del ritme de creixement d'una població o del pendent d'una carretera. La resposta és la **derivada**, que ja vas conèixer el curs passat. En aquest apartat en repassem la definició i el significat, i estudiem amb cura una qüestió que surt sovint a les PAU: quan una funció **és derivable** en un punt i quan no ho és.

## Taxa de variació mitjana

Si una funció passa del valor $f(a)$ al valor $f(b)$ quan $x$ passa d'$a$ a $b$, el canvi mitjà per cada unitat d'$x$ és el quocient entre els dos increments.

!!! abstract "Definició: taxa de variació mitjana"
    La **taxa de variació mitjana** de $f$ a l'interval $[a,b]$ és

    $$\text{TVM}_{[a,b]}=\frac{f(b)-f(a)}{b-a}$$

Geomètricament, és el **pendent de la recta secant** que passa pels punts $A\big(a,f(a)\big)$ i $B\big(b,f(b)\big)$ de la gràfica: el quocient entre el desplaçament vertical i l'horitzontal.

<div class="figura" markdown="1">
![La recta secant que passa pels punts A(a, f(a)) i B(b, f(b)) de la gràfica, amb els increments b − a i f(b) − f(a)](../img/derivades/secant.svg)
</div>

Si escrivim $b=a+h$, on $h$ és l'increment de la variable, la taxa queda

$$\text{TVM}_{[a,a+h]}=\frac{f(a+h)-f(a)}{h}$$

Aquesta expressió s'anomena **quocient incremental** i és el punt de partida de la derivada.

!!! example "**Exemple 1:** velocitat mitjana"
    Una pedra que deixem caure recorre $s(t)=5t^2$ metres en $t$ segons. Calcula la velocitat mitjana entre $t=1$ i $t=3$.

    $$\text{TVM}_{[1,3]}=\frac{s(3)-s(1)}{3-1}=\frac{45-5}{2}=20\ \text{m/s}$$

    La pedra recorre, de mitjana, $20$ metres cada segon. Però no va sempre a la mateixa velocitat: cada vegada va més de pressa.

## Derivada en un punt

La velocitat mitjana no diu quina és la velocitat **en un instant** concret. Per saber-ho, fem l'interval cada vegada més petit: és a dir, calculem el límit del quocient incremental quan $h\to0$. Geomètricament, el punt $B$ s'acosta a $A$ i les rectes secants s'acosten a una recta límit, la **recta tangent** a la gràfica en $A$.

<div class="figura" markdown="1">
![Diverses rectes secants que passen per A i per punts cada vegada més propers, i la recta tangent en A a la qual s'acosten](../img/derivades/secants_tangent.svg)
</div>

!!! abstract "Definició: derivada d'una funció en un punt"
    Una funció $f$ és **derivable en el punt** $x=a$ si existeix i és finit el límit

    $$f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}$$

    Aquest límit s'anomena **derivada de $f$ en $a$**.

!!! info "Notació: derivada"
    A més de $f'(a)$, es fan servir les notacions $\left.\dfrac{df}{dx}\right|_{x=a}$, $\left.\dfrac{dy}{dx}\right|_{x=a}$ i $Df(a)$. La notació $\dfrac{dy}{dx}$ és de Leibniz i recorda que la derivada és un quocient d'increments molt petits.

Quan substituïm $h=0$ al quocient incremental surt sempre $\dfrac{0}{0}$: la derivada és, per definició, el límit d'una **indeterminació**. Per calcular-la farem servir les tècniques del tema anterior.

!!! example "**Exemple 2:** derivada de $f(x)=x^2$ en un punt qualsevol"
    Calcula $f'(a)$ per a $f(x)=x^2$.

    $$\begin{aligned}f'(a)&=\lim_{h\to0}\frac{(a+h)^2-a^2}{h}=\lim_{h\to0}\frac{2ah+h^2}{h}\\[6pt]&=\lim_{h\to0}\frac{h\,(2a+h)}{h}=\lim_{h\to0}(2a+h)=2a\end{aligned}$$

    Per exemple, $f'(3)=6$: la tangent a la paràbola en el punt $(3,9)$ té pendent $6$.

!!! example "**Exemple 3:** derivada de $f(x)=\dfrac1x$ en $x=2$"
    Fem comú denominador al numerador per simplificar la $h$:

    $$\begin{aligned}f'(2)&=\lim_{h\to0}\frac{\frac{1}{2+h}-\frac12}{h}=\lim_{h\to0}\frac{\frac{2-(2+h)}{2(2+h)}}{h}\\[6pt]&=\lim_{h\to0}\frac{-h}{2h\,(2+h)}=\lim_{h\to0}\frac{-1}{2(2+h)}=-\frac14\end{aligned}$$

    La derivada és negativa: en aquest punt la funció decreix.

## Funció derivada

A l'exemple 2 no hem calculat la derivada en un sol punt, sinó en un punt $a$ qualsevol. El resultat, $2a$, és una nova funció.

!!! abstract "Definició: funció derivada"
    La **funció derivada** de $f$ és la funció $f'$ que fa correspondre a cada $x$ on $f$ és derivable el valor $f'(x)$:

    $$f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$$

    Si derivem $f'$ obtenim la **derivada segona** $f''$, i així successivament ($f'''$, $f^{(4)}$…).

Per a $f(x)=x^2$, la funció derivada és $f'(x)=2x$ i la derivada segona és $f''(x)=2$. Calcular sempre les derivades amb la definició seria molt pesat. A l'apartat següent repassarem les **regles de derivació**, que en són dreceres. En aquest apartat només farem servir la de les potències, que ja coneixes: $\left(x^n\right)'=n\,x^{n-1}$, i la derivada d'una constant, que és $0$.

## Interpretacions de la derivada

!!! tip "Propietat: interpretació geomètrica i física de la derivada"
    * **Geomètrica:** $f'(a)$ és el **pendent de la recta tangent** a la gràfica de $f$ en el punt $\big(a,f(a)\big)$.
    * **Física:** si $s(t)$ és la posició d'un mòbil a l'instant $t$, la **velocitat instantània** és $v(t)=s'(t)$ i l'**acceleració instantània** és $a(t)=v'(t)=s''(t)$.

En general, la derivada mesura la **taxa de variació instantània**: com canvia una magnitud quan l'altra varia molt poc.

!!! example "**Exemple 4:** velocitat i acceleració de la pedra"
    Reprenem la pedra de l'exemple 1, amb $s(t)=5t^2$ (en metres i segons). Calcula'n la velocitat i l'acceleració a l'instant $t=3$.

    * Velocitat: $v(t)=s'(t)=10t$, i per tant $v(3)=30\ \text{m/s}$.
    * Acceleració: $a(t)=s''(t)=10\ \text{m/s}^2$, constant.

    La velocitat instantània a $t=3$ és més gran que la mitjana entre $t=1$ i $t=3$, com havia de ser: la pedra va cada vegada més de pressa. L'acceleració constant és la de la gravetat, arrodonida a $10\ \text{m/s}^2$.

## Derivades laterals

En una funció definida a trossos, o amb un valor absolut, la gràfica pot tenir una forma diferent a cada costat d'un punt. Com amb els límits, cal estudiar cada costat per separat.

!!! abstract "Definició: derivades laterals"
    La **derivada per l'esquerra** i la **derivada per la dreta** de $f$ en $x=a$ són

    $$\begin{gathered}f'(a^-)=\lim_{h\to0^-}\frac{f(a+h)-f(a)}{h}\\[6pt] f'(a^+)=\lim_{h\to0^+}\frac{f(a+h)-f(a)}{h}\end{gathered}$$

    $f$ és derivable en $a$ si i només si les dues derivades laterals existeixen, són finites i són **iguals**.

!!! example "**Exemple 5:** la funció valor absolut en $x=0$"
    Estudia si $f(x)=|x|$ és derivable en $x=0$.

    Com que $f(0)=0$, el quocient incremental és $\dfrac{|h|}{h}$, i depèn del signe de $h$:

    * Per l'esquerra ($h<0$, i per tant $|h|=-h$): $f'(0^-)=\displaystyle\lim_{h\to0^-}\frac{-h}{h}=-1$.
    * Per la dreta ($h>0$, i per tant $|h|=h$): $f'(0^+)=\displaystyle\lim_{h\to0^+}\frac{h}{h}=1$.

    Les derivades laterals són diferents: $f(x)=|x|$ **no és derivable en $x=0$**.

<div class="figura" markdown="1">
![Gràfica de y = |x|: dues semirectes de pendents −1 i 1 que formen un angle a l'origen](../img/derivades/valor_absolut.svg)
</div>

Gràficament, la gràfica de $|x|$ fa una «punxa» a l'origen: les dues semirectes tenen pendents diferents i no hi ha cap recta que sigui tangent a totes dues alhora. Un punt així s'anomena **punt angulós**.

!!! note "Tangent vertical"
    Si el límit del quocient incremental és $+\infty$ o $-\infty$, la funció tampoc és derivable, però la gràfica té una **tangent vertical**, la recta $x=a$. Passa, per exemple, amb $f(x)=\sqrt[3]{x}$ en $x=0$: la gràfica és contínua i llisa, però en aquest punt es posa vertical.

## Derivabilitat i continuïtat

La derivabilitat és una exigència més forta que la continuïtat: una funció derivable no pot tenir ni forats ni salts.

!!! tip "Propietat: derivable implica contínua"
    Si $f$ és derivable en $x=a$, aleshores $f$ és contínua en $x=a$.

??? note "Demostració"
    Per a $h\neq0$ podem escriure

    $$f(a+h)-f(a)=\frac{f(a+h)-f(a)}{h}\cdot h$$

    Quan $h\to0$, el primer factor tendeix a $f'(a)$, que és finit, i el segon tendeix a $0$. Per tant, $\lim\limits_{h\to0}\big(f(a+h)-f(a)\big)=f'(a)\cdot0=0$, és a dir, $\lim\limits_{h\to0}f(a+h)=f(a)$: la funció és contínua en $a$.

La propietat s'utilitza sobretot al revés: **si una funció no és contínua en un punt, no hi és derivable**. En canvi, el recíproc és fals: $|x|$ és contínua en $x=0$, però no hi és derivable.

| | Contínua en $a$ | No contínua en $a$ |
|:--|:--:|:--:|
| **Derivable en $a$** | possible ($x^2$) | impossible |
| **No derivable en $a$** | possible ($\lvert x\rvert$) | sempre |

!!! warning "Compte: derivar els trossos a cegues"
    Les regles de derivació només es poden aplicar on la funció és derivable. Per exemple, si derivem cada tros de

    $$f(x)=\begin{cases}x^2, & x\leq0\\[4pt] x^2+1, & x>0\end{cases}$$

    obtenim $2x$ a tots dos costats, i podríem pensar que $f'(0)=0$. És **fals**: els límits laterals en $x=0$ valen $0$ i $1$, la funció té un salt i, per tant, **no és derivable** en $x=0$. Si fem el càlcul amb la definició (amb $f(0)=0$), la derivada per la dreta és

    $$\begin{aligned}f'(0^+)&=\lim_{h\to0^+}\frac{(h^2+1)-0}{h}\\[6pt]&=\lim_{h\to0^+}\left(h+\frac1h\right)=+\infty\end{aligned}$$

## Derivabilitat de les funcions a trossos

Cada tros d'una funció definida a trossos sol ser una funció elemental, derivable a l'interior del seu interval. Els punts delicats són els **punts de canvi**. Per estudiar-los no cal fer servir la definició: n'hi ha prou de comprovar la continuïtat i comparar les derivades dels dos trossos.

!!! tip "Guió: derivabilitat en un punt de canvi $x=a$"
    1. **Continuïtat.** Comprovem que $\lim\limits_{x\to a^-}f(x)=\lim\limits_{x\to a^+}f(x)=f(a)$. Si no és contínua, **no és derivable** i hem acabat.
    2. **Derivades laterals.** Derivem cada tros i calculem
    $$f'(a^-)=\lim_{x\to a^-}f'(x),\qquad f'(a^+)=\lim_{x\to a^+}f'(x)$$
    Si coincideixen, $f$ és derivable en $a$ i $f'(a)$ és aquest valor. Si són diferents, té un **punt angulós**.

!!! example "**Exemple 6:** un punt angulós"
    Estudia la derivabilitat en $x=1$ de $f(x)=\begin{cases}x^2, & x\leq1\\[4pt] 3x-2, & x>1\end{cases}$.

    1. **Continuïtat:** $f(1)=1$, $\lim\limits_{x\to1^-}x^2=1$ i $\lim\limits_{x\to1^+}(3x-2)=1$. És contínua en $x=1$.
    2. **Derivades laterals:** $f'(x)=2x$ si $x<1$, i $f'(x)=3$ si $x>1$. Per tant, $f'(1^-)=2$ i $f'(1^+)=3$.

    Són diferents: $f$ és contínua però **no derivable** en $x=1$, on té un punt angulós.

<div class="figura" markdown="1">
![Gràfica de la funció a trossos: la paràbola y = x² fins a x = 1 i la recta y = 3x − 2 a partir d'aquí; al punt (1, 1) els pendents són 2 i 3](../img/derivades/punt_angulos.svg)
</div>

!!! example "**Exemple 7:** paràmetres perquè sigui derivable"
    Troba $a$ i $b$ perquè $f(x)=\begin{cases}x^2+ax+b, & x<1\\[4pt] 3x+1, & x\geq1\end{cases}$ sigui derivable a tot $\mathbb{R}$.

    Cada tros és polinòmic i, per tant, derivable al seu interval. Només cal imposar les dues condicions en $x=1$:

    * **Continuïtat:** $\lim\limits_{x\to1^-}\left(x^2+ax+b\right)=1+a+b$ i $f(1)=4$. Per tant, $1+a+b=4$.
    * **Derivades laterals:** $f'(x)=2x+a$ si $x<1$, i $f'(x)=3$ si $x>1$. Per tant, $2+a=3$.

    De la segona equació, $a=1$; i de la primera, $b=4-1-1=2$. **Resposta:** $a=1$ i $b=2$.

    **Comprovació:** amb aquests valors, $x^2+x+2$ val $4$ en $x=1$ i la seva derivada, $2x+1$, hi val $3$, com la recta $3x+1$.

!!! warning "Compte: primer la continuïtat"
    Si només imposem que les derivades laterals coincideixin, podem obtenir valors amb els quals la funció ni tan sols és contínua (com a la funció del quadre «Compte: derivar els trossos a cegues»). La condició de continuïtat sempre s'ha d'imposar.

## Taula resum

| Concepte | Expressió | Significat |
|:--|:--|:--|
| Taxa de variació mitjana | $\dfrac{f(b)-f(a)}{b-a}$ | pendent de la secant |
| Derivada en $a$ | $f'(a)=\lim\limits_{h\to0}\dfrac{f(a+h)-f(a)}{h}$ | pendent de la tangent, ritme de canvi instantani |
| Derivades laterals | $f'(a^-)$, $f'(a^+)$ | derivable si són finites i iguals |
| Punt angulós | $f'(a^-)\neq f'(a^+)$ | contínua, però no derivable |
| Tangent vertical | límit $\pm\infty$ | no derivable |
| Relació amb la continuïtat | derivable $\Rightarrow$ contínua | no contínua $\Rightarrow$ no derivable |

Ja sabem què és la derivada i quan existeix. A l'apartat següent repassarem les regles que permeten calcular-la ràpidament per a qualsevol funció elemental.
