# Problemes d'optimització

Quin preu ha de posar una empresa per obtenir el màxim benefici? Quines dimensions ha de tenir un envàs perquè gasti el mínim material? Són **problemes d'optimització**: volem trobar el valor més gran o més petit que pot prendre una magnitud, anomenada **funció objectiu**, quan la variable de la qual depèn està sotmesa a unes condicions. A l'apartat de monotonia ja vam veure com es troben els **extrems absoluts** d'una funció en un interval tancat. Ara la dificultat principal serà una altra: traduir l'enunciat a una funció d'una sola variable.

## Optimització en un interval tancat

Recordem el mètode. Si $f$ és contínua en $[a,b]$, el [teorema de Weierstrass](../limits-continuitat/08_valors_intermedis_weierstrass.md) assegura que hi té un màxim i un mínim absoluts, i aquests valors s'assoleixen en un punt crític de l'interior o en un dels extrems de l'interval. N'hi ha prou, doncs, de comparar el valor de $f$ en aquests pocs candidats.

!!! example "**Exemple 1:** venda d'entrades"
    Un club de futbol estima que, si el preu de l'entrada és $p$ euros, en vendrà

    $$N(p)=-\frac{1}{20}\,p^2+8p-100,\qquad p\in[20,100]$$

    en centenars d'entrades.

    Quin preu fa màxim el nombre d'entrades venudes? I quin el fa mínim?

    * Punts crítics: $N'(p)=-\dfrac{1}{10}\,p+8=0\ \Leftrightarrow\ p=80$, que és dins de l'interval.
    * Comparem els candidats:

    | $p$ | $N(p)$ |
    |:--|:--|
    | $20$ (extrem de l'interval) | $40$ |
    | $80$ (punt crític) | $220$ |
    | $100$ (extrem de l'interval) | $200$ |

    **Resposta:** el màxim, $22\,000$ entrades, s'obté amb un preu de $80$ €. El mínim de l'interval, $4\,000$ entrades, correspon al preu més baix, $20$ €. Fixa't que el mínim és en un extrem de l'interval, on $N'$ no s'anul·la.

## Guió per resoldre problemes d'optimització

1. **Llegeix i identifica** què s'ha de fer màxim o mínim. Fes un dibuix si el problema és geomètric.
2. **Anomena les variables** i escriu la **funció objectiu**. Si depèn de més d'una variable, fes servir les dades de l'enunciat (la **restricció**) per expressar-la en funció d'una sola.
3. Determina el **domini** de la variable: quins valors tenen sentit en el context.
4. **Deriva** i troba els punts crítics del domini.
5. **Comprova** que el candidat és el màxim o el mínim que busquem: comparant amb els extrems de l'interval si és tancat, o amb el criteri de la derivada segona si no ho és.
6. **Respon** la pregunta en el context, amb unitats.

!!! example "**Exemple 2:** el preu d'un hotel"
    Un hotel té $50$ habitacions. A $80$ € la nit les omple totes, i per cada augment de $5$ € en el preu queda una habitació buida. Quin preu dona els ingressos màxims?

    * Variable: $n$, el nombre d'augments de $5$ €. El preu és $80+5n$ i les habitacions ocupades, $50-n$.
    * Funció objectiu: els ingressos, $I(n)=(80+5n)(50-n)$.
    * Domini: no pot haver-hi més de $50$ habitacions buides, de manera que $n\in[0,50]$.
    * Derivem: $I'(n)=5\,(50-n)-(80+5n)=170-10n=0\ \Leftrightarrow\ n=17$.
    * Comparem: $I(0)=4\,000$, $I(17)=165\cdot33=5\,445$ i $I(50)=0$.

    **Resposta:** el preu òptim és $80+5\cdot17=165$ €; s'ocupen $33$ habitacions i s'ingressen $5\,445$ € per nit.

Quan es vol optimitzar una **distància**, hi ha una drecera. Com que l'arrel quadrada és creixent, $\sqrt{f(x)}$ és mínima on $f(x)$ és mínima. Per tant, podem treballar amb el **quadrat de la distància** i estalviar-nos derivar l'arrel.

!!! example "**Exemple 3:** longitud mínima"
    Considerem el triangle de vèrtexs $O(0,0)$, $A(1,0)$ i un punt $B$ de la recta $y=2x$ amb abscissa $x\in[0,1]$. Troba $B$ perquè el costat $\overline{AB}$ sigui el més curt possible.

    * El punt és $B(x,2x)$. El quadrat de la longitud del costat és

    $$\begin{gathered}f(x)=\overline{AB}^{\,2}=(x-1)^2+(2x)^2\\[6pt]=5x^2-2x+1,\qquad x\in[0,1]\end{gathered}$$

    * $f'(x)=10x-2=0\ \Leftrightarrow\ x=\dfrac15=0{,}2$.
    * Comparem: $f(0)=1$, $f(0{,}2)=0{,}8$ i $f(1)=4$.

    **Resposta:** el punt és $B(0{,}2;\,0{,}4)$ i la longitud mínima és $\sqrt{0{,}8}\approx0{,}89$. Geomètricament, és el peu de la perpendicular traçada des d'$A$ a la recta.

<div class="figura" markdown="1">
![La recta y = 2x, els punts O(0, 0) i A(1, 0), un punt genèric B(x, 2x) de la recta i, en línia discontínua, el segment més curt d'A a la recta, que arriba al punt (0,2; 0,4)](../img/derivades/optim_distancia.svg)
</div>

## Optimització en un interval obert

En molts problemes la variable pot prendre qualsevol valor d'un interval **obert** o **no fitat**, com $(0,+\infty)$. Aleshores el teorema de Weierstrass no s'aplica, i pot ser que no hi hagi màxim o mínim: per exemple, $f(x)=x$ en $(0,5)$ s'acosta tant com vulguem a $0$ i a $5$, però no arriba a aquests valors. Per assegurar que el punt crític trobat és l'òptim, ens basem en aquesta propietat:

!!! tip "Propietat: un únic extrem relatiu"
    Si $f$ és contínua en un interval i hi té **un únic extrem relatiu**, aleshores aquest extrem és també **absolut**: si és un mínim relatiu, és el mínim absolut, i si és un màxim relatiu, el màxim absolut.

En la pràctica: trobem el punt crític, comprovem que és l'únic i el classifiquem, sovint amb el criteri de la derivada segona.

!!! example "**Exemple 4:** la caixa que gasta menys material"
    Es vol fer una caixa sense tapa, de base quadrada, amb un volum de $32\ \text{dm}^3$. Quines dimensions ha de tenir perquè es gasti el mínim de material?

    * Variables: $x$, el costat de la base, i $h$, l'altura (en dm).
    * Funció objectiu: la superfície, formada per la base i les quatre cares laterals, $S=x^2+4xh$.
    * Restricció: el volum és $x^2h=32$, de manera que $h=\dfrac{32}{x^2}$. Substituint,

    $$S(x)=x^2+4x\cdot\frac{32}{x^2}=x^2+\frac{128}{x},\qquad x\in(0,+\infty)$$

    * Derivem:

    $$\begin{gathered}S'(x)=2x-\frac{128}{x^2}=0\\[6pt]\Leftrightarrow\quad x^3=64\quad\Leftrightarrow\quad x=4\end{gathered}$$

    * És l'únic punt crític. Com que $S''(x)=2+\dfrac{256}{x^3}$ i $S''(4)=6>0$, és un mínim relatiu i, per tant, el mínim absolut.

    **Resposta:** la base ha de fer $4\ \text{dm}$ de costat i l'altura, $h=\dfrac{32}{16}=2\ \text{dm}$. Es gasten $S(4)=48\ \text{dm}^2$ de material.

!!! note "Comprova que el resultat és raonable"
    A l'exemple 4, si la base és molt petita, la caixa ha de ser molt alta i les parets gasten molt de material; si la base és molt gran, la base sola ja és enorme. Té sentit que hi hagi un punt intermedi òptim. Fixa't també que $S(x)\to+\infty$ quan $x\to0^+$ i quan $x\to+\infty$, cosa que confirma que el punt crític és un mínim.

## Taula resum

| Situació | Com es justifica l'òptim |
|:--|:--|
| domini tancat $[a,b]$ | comparar $f$ als punts crítics i als extrems de l'interval |
| domini obert o no fitat | un únic punt crític que sigui extrem relatiu del tipus buscat |
| classificar el punt crític | signe de $f'$ o criteri de la derivada segona |
| optimitzar una distància | treballar amb el seu quadrat |

Amb aquest apartat acabem les aplicacions de la derivada que formen part del currículum. A l'apartat següent, que és un apartat extra, veurem com la derivada també serveix per calcular límits: la **regla de L'Hôpital**.
