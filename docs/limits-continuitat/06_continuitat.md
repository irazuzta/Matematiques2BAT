# Continuïtat

Intuïtivament, una funció és **contínua** si la seva gràfica es pot dibuixar d'un sol traç, sense aixecar el llapis del paper. A les gràfiques dels apartats anteriors ja hem vist els casos en què això no passa: un forat, un salt o una branca que s'escapa cap a l'infinit. Ara farem servir els límits per dir amb precisió què vol dir ser contínua en un punt i per classificar els punts on una funció no ho és.

## Continuïtat en un punt

Perquè la gràfica no es trenqui en $x=a$, la funció hi ha d'estar definida i els valors propers a $a$ han d'anar a parar just a $f(a)$. Amb el llenguatge dels límits:

!!! abstract "Definició: funció contínua en un punt"
    Una funció $f$ és **contínua en el punt** $x=a$ si es compleixen les tres condicions següents:

    1. Existeix $f(a)$, és a dir, $a\in\operatorname{Dom}(f)$.
    2. Existeix el límit $\lim\limits_{x\to a}f(x)$ i és finit.
    3. Tots dos coincideixen: $\lim\limits_{x\to a}f(x)=f(a)$.

!!! abstract "Definició: funció contínua en un interval"
    Una funció és **contínua en un interval** si és contínua en tots els punts de l'interval.

Per comprovar la condició 2 sovint caldrà calcular els límits laterals, sobretot en les funcions definides a trossos.

!!! tip "Propietat: continuïtat de les funcions elementals"
    Les funcions polinòmiques, racionals, irracionals, exponencials, logarítmiques i trigonomètriques són **contínues en tot el seu domini**. També ho són les funcions que s'obtenen sumant-les, restant-les, multiplicant-les, dividint-les (on el denominador no s'anul·la) i component-les.

Aquesta propietat ens estalvia molta feina: per estudiar la continuïtat d'una funció elemental n'hi ha prou de mirar els punts que queden **fora del domini**. En canvi, en una funció definida a trossos també cal mirar els punts on canvia l'expressió, encara que siguin del domini.

!!! example "**Exemple 1:** continuïtat en un punt de canvi"
    Estudia la continuïtat de $f(x)=\begin{cases}x+1, & x<0\\ x^2, & x\geq0\end{cases}$ en $x=0$.

    Comprovem les tres condicions:

    1. $f(0)=0^2=0$. Existeix.
    2. Els límits laterals són $\lim\limits_{x\to0^-}(x+1)=1$ i $\lim\limits_{x\to0^+}x^2=0$. Com que són diferents, **el límit no existeix**.

    No cal mirar la tercera condició: la funció **no és contínua en $x=0$**.

## Tipus de discontinuïtats

Quan una funció no és contínua en un punt, diem que hi té una **discontinuïtat**. Segons com siguin els límits laterals, en distingim tres tipus. Totes tres ja les hem trobat en els apartats anteriors.

!!! abstract "Definició: discontinuïtat evitable"
    $f$ té una **discontinuïtat evitable** en $x=a$ si el límit $\lim\limits_{x\to a}f(x)$ existeix i és finit, però $f(a)$ no existeix o és diferent del límit.

És el cas de $f(x)=\dfrac{x^2-9}{x-3}$, de l'apartat de concepte de límit: $\lim\limits_{x\to3}f(x)=6$, però $f(3)$ no existeix. La gràfica té un **forat**. S'anomena evitable perquè es pot «reparar»: si definim $f(3)=6$, la funció passa a ser contínua en $x=3$.

<div class="figura" markdown="1">
![Discontinuïtat evitable: recta amb un forat al punt (3, 6)](../img/limits-continuitat/limit_forat.svg)
</div>

!!! abstract "Definició: discontinuïtat de salt finit"
    $f$ té una **discontinuïtat de salt finit** en $x=a$ si els dos límits laterals existeixen i són finits, però són **diferents**. La diferència entre tots dos és el **salt**.

És el cas de la funció $g(x)=\begin{cases}-x+1, & x<0\\ x, & x\geq0\end{cases}$ en $x=0$: els límits laterals valen $1$ i $0$, i la gràfica fa un salt d'una unitat.

<div class="figura" markdown="1">
![Discontinuïtat de salt finit en x = 0](../img/limits-continuitat/limits_laterals_diferents.svg)
</div>

!!! abstract "Definició: discontinuïtat de salt infinit"
    $f$ té una **discontinuïtat de salt infinit** (o **asimptòtica**) en $x=a$ si almenys un dels límits laterals és $+\infty$ o $-\infty$. En aquest punt, la recta $x=a$ és una asímptota vertical.

És el cas de $f(x)=\dfrac1x$ en $x=0$: $\lim\limits_{x\to0^-}\dfrac1x=-\infty$ i $\lim\limits_{x\to0^+}\dfrac1x=+\infty$.

<div class="figura" markdown="1">
![Discontinuïtat de salt infinit: la funció 1/x en x = 0](../img/limits-continuitat/limits_infinits_1x.svg)
</div>

## Com s'estudia la continuïtat d'una funció

Estudiar la continuïtat d'una funció vol dir trobar en quins punts és contínua i classificar les discontinuïtats dels altres. Gràcies a la propietat de les funcions elementals, n'hi ha prou de seguir aquests passos:

!!! tip "Guió per estudiar la continuïtat"
    1. **Domini.** Calculem $\operatorname{Dom}(f)$. Si $f$ és elemental, és contínua en tots els punts del domini. Si és a trossos, cada expressió és contínua dins del seu interval.
    2. **Punts exclosos del domini.** En cada punt aïllat $a$ que no és del domini, calculem el límit (o els laterals):
        * si és finit, la discontinuïtat és **evitable**;
        * si algun lateral és infinit, és de **salt infinit**.
    3. **Punts de canvi** (funcions a trossos). En cada punt $a$ on canvia l'expressió, calculem $L_1=\lim\limits_{x\to a^-}f(x)$, $L_2=\lim\limits_{x\to a^+}f(x)$ i $f(a)$:
        * si $L_1=L_2=f(a)$, la funció és **contínua** en $a$;
        * si $L_1=L_2$ però $f(a)$ no existeix o és diferent, la discontinuïtat és **evitable**;
        * si $L_1\neq L_2$ i tots dos són finits, és de **salt finit**;
        * si $L_1$ o $L_2$ és infinit, és de **salt infinit**.

Si el domini acaba en un punt, com $x=0$ per a $\ln x$, només té sentit el límit pel costat del domini. Si aquest límit és infinit, la gràfica hi té una asímptota vertical.

!!! example "**Exemple 2:** una funció racional"
    Estudia la continuïtat de $f(x)=\dfrac{x-1}{x^2-1}$.

    * **Domini.** $x^2-1=0 \Rightarrow x=\pm1$. Per tant, $\operatorname{Dom}(f)=\mathbb{R}\setminus\{-1,\,1\}$, i $f$ és contínua en tots aquests punts.
    * **Punt $x=1$.** En substituir surt $\dfrac00$. Factoritzem:

        $$\lim_{x\to1}\frac{x-1}{(x-1)(x+1)}=\lim_{x\to1}\frac{1}{x+1}=\frac12.$$

        El límit és finit: discontinuïtat **evitable**.
    * **Punt $x=-1$.** En substituir surt $\dfrac{-2}{0}$. Mirem els laterals de la forma simplificada $\dfrac{1}{x+1}$:

        $$\lim_{x\to-1^-}\frac{1}{x+1}=-\infty,\qquad \lim_{x\to-1^+}\frac{1}{x+1}=+\infty.$$

        Discontinuïtat de **salt infinit**, amb asímptota vertical $x=-1$.

    **Conclusió:** $f$ és contínua en $\mathbb{R}\setminus\{-1,\,1\}$, amb una discontinuïtat evitable en $x=1$ i una de salt infinit en $x=-1$.

    <div class="figura" markdown="1">
    ![Gràfica de (x−1)/(x²−1): un forat a (1, 1/2) i una asímptota vertical a x = −1](../img/limits-continuitat/continuitat_racional.svg)
    </div>

!!! example "**Exemple 3:** una funció a trossos"
    Estudia la continuïtat de $f(x)=\begin{cases}2, & x<0\\[4pt] -x+1, & 0\leq x<2\\[4pt] \dfrac{1}{x-2}, & x>2\end{cases}$.

    * **Domini.** El tercer tros no inclou $x=2$, i cap altre el cobreix: $\operatorname{Dom}(f)=\mathbb{R}\setminus\{2\}$. Cada expressió és contínua dins del seu interval.
    * **Punt exclòs $x=2$.**

        $$
        \begin{gathered}
        \lim_{x\to2^-}(-x+1)=-1,\\[5pt]
        \lim_{x\to2^+}\frac{1}{x-2}=\frac{1}{0^+}=+\infty.
        \end{gathered}
        $$

        Un dels laterals és infinit: discontinuïtat de **salt infinit**.
    * **Punt de canvi $x=0$.**

        $$
        \begin{gathered}
        L_1=\lim_{x\to0^-}2=2,\qquad L_2=\lim_{x\to0^+}(-x+1)=1,\\[5pt]
        f(0)=1.
        \end{gathered}
        $$

        Els laterals són finits i diferents: discontinuïtat de **salt finit**, amb un salt d'una unitat.

    **Conclusió:** $f$ és contínua en $\mathbb{R}\setminus\{0,\,2\}$, amb un salt finit en $x=0$ i un salt infinit en $x=2$.

    <div class="figura" markdown="1">
    ![Gràfica de la funció a trossos: salt finit en x = 0 i asímptota vertical en x = 2](../img/limits-continuitat/continuitat_trossos.svg)
    </div>

## Continuïtat amb paràmetres

Un tipus d'exercici molt habitual consisteix a trobar el valor d'un **paràmetre** perquè una funció a trossos sigui contínua. Cada expressió ja és contínua en el seu tros; només cal imposar que els límits laterals i el valor de la funció **coincideixin** en cada punt de canvi. Cada punt de canvi dona una equació.

!!! example "**Exemple 4:** un paràmetre"
    Troba $k$ perquè $f(x)=\begin{cases}kx-1, & x<2\\ x^2+k, & x\geq2\end{cases}$ sigui contínua a tot $\mathbb{R}$.

    Totes dues expressions són polinòmiques, de manera que només cal estudiar $x=2$:

    $$
    \begin{gathered}
    \lim_{x\to2^-}(kx-1)=2k-1,\\[5pt]
    \lim_{x\to2^+}\left(x^2+k\right)=4+k=f(2).
    \end{gathered}
    $$

    Imposem que siguin iguals: $2k-1=4+k \Rightarrow k=5$.

    **Comprovació:** amb $k=5$, tots dos trossos valen $9$ en $x=2$.

!!! example "**Exemple 5:** dos paràmetres"
    Troba $a$ i $b$ perquè $f(x)=\begin{cases}x^2+a, & x<0\\[4pt] bx+1, & 0\leq x<2\\[4pt] \sqrt{x+2}, & x\geq2\end{cases}$ sigui contínua a tot $\mathbb{R}$.

    Cada tros és continu en el seu interval (l'arrel està definida, perquè $x+2>0$ si $x\geq2$). Imposem la continuïtat als dos punts de canvi:

    * **En $x=0$:** $\lim\limits_{x\to0^-}\left(x^2+a\right)=a$ i $\lim\limits_{x\to0^+}(bx+1)=1=f(0)$. Per tant, $a=1$.
    * **En $x=2$:** $\lim\limits_{x\to2^-}(bx+1)=2b+1$ i $\lim\limits_{x\to2^+}\sqrt{x+2}=2=f(2)$. Per tant, $2b+1=2 \Rightarrow b=\dfrac12$.

    La funció és contínua a tot $\mathbb{R}$ si i només si $a=1$ i $b=\dfrac12$.

!!! warning "Compte: cal mirar també que cada tros sigui continu"
    Abans d'imposar les condicions als punts de canvi, comprova que cada expressió no tingui problemes **dins** del seu interval (un denominador que s'anul·li, una arrel negativa…). Si en té, la funció no serà contínua sigui quin sigui el paràmetre.

## Taula resum

| Situació en $x=a$ | Tipus |
|:--|:--|
| $\lim\limits_{x\to a}f(x)=f(a)$ | contínua |
| límit finit, però $f(a)$ no existeix o és diferent | discontinuïtat evitable |
| laterals finits i diferents | salt finit |
| algun lateral infinit | salt infinit (asímptota vertical) |

La continuïtat no és només una qüestió de gràfiques: té conseqüències molt potents. A l'apartat següent veurem la més important, el **teorema de Bolzano**, que permet assegurar que una equació té solució sense haver-la de resoldre.
