# Asímptotes

A l'apartat de concepte de límit hem vist que, quan un límit és infinit o quan calculem un límit a l'infinit, la gràfica de la funció s'acosta cada vegada més a una recta. Aquestes rectes s'anomenen **asímptotes** i són una de les primeres coses que mirem per dibuixar una funció: ens diuen cap on va la gràfica lluny de l'origen i a prop dels punts on la funció no està definida. Ja coneixes les verticals i les horitzontals de 1r; ara les repassem i hi afegim les **obliqües**.

!!! abstract "Definició: asímptota"
    Una **asímptota** d'una funció $f$ és una recta a la qual la gràfica de $f$ s'acosta indefinidament quan ens allunyem cap a l'infinit en algun sentit.

Segons la seva direcció, una asímptota pot ser **vertical**, **horitzontal** o **obliqua**.

## Asímptotes verticals

!!! abstract "Definició: asímptota vertical"
    La recta $x=a$ és una **asímptota vertical** de $f$ si almenys un dels límits laterals de $f$ en $a$ és infinit:

    $$
    \begin{gathered}
    \lim_{x\to a^-}f(x)=\pm\infty\\[4pt]
    \text{o bé}\\[4pt]
    \lim_{x\to a^+}f(x)=\pm\infty.
    \end{gathered}
    $$

Les asímptotes verticals només poden aparèixer en punts on la funció **no està definida o canvia d'expressió**: els punts exclosos del domini (on s'anul·la un denominador, on l'argument d'un logaritme s'anul·la…) o els punts de canvi de les funcions a trossos. Per trobar-les, calculem el límit en cadascun d'aquests punts: si surt $\dfrac{L}{0}$ amb $L\neq0$, hi ha asímptota vertical.

!!! warning "Compte: no tot zero del denominador és una asímptota"
    Si en el punt surt $\dfrac00$, cal resoldre la indeterminació. Per exemple, $f(x)=\dfrac{x^2-4}{x-2}$ no està definida en $x=2$, però $\lim\limits_{x\to2}f(x)=\lim\limits_{x\to2}(x+2)=4$: el límit és finit i **no** hi ha asímptota vertical, sinó un forat a la gràfica.

Els límits laterals, a més, ens diuen **com** s'acosta la gràfica a l'asímptota: si puja ($+\infty$) o baixa ($-\infty$) a cada costat.

## Asímptotes horitzontals

!!! abstract "Definició: asímptota horitzontal"
    La recta $y=L$ és una **asímptota horitzontal** de $f$ si

    $$
    \begin{gathered}
    \lim_{x\to+\infty}f(x)=L\\[4pt]
    \text{o bé}\\[4pt]
    \lim_{x\to-\infty}f(x)=L,
    \end{gathered}
    $$

    amb $L\in\mathbb{R}$.

Cal estudiar $x\to+\infty$ i $x\to-\infty$ per separat, perquè la funció es pot comportar diferent a cada banda. Per exemple, $f(x)=e^x$ té l'asímptota horitzontal $y=0$ quan $x\to-\infty$, però no quan $x\to+\infty$. En les funcions racionals, en canvi, els dos límits sempre coincideixen o són infinits tots dos.

!!! example "**Exemple 1:** asímptotes verticals i horitzontals"
    Troba les asímptotes verticals i horitzontals de $f(x)=\dfrac{2x+1}{x-3}$.

    * **Asímptota vertical.** El denominador s'anul·la en $x=3$, i en substituir obtenim $\dfrac{7}{0}$. Estudiem els laterals:

        $$
        \begin{gathered}
        \lim_{x\to3^-}\frac{2x+1}{x-3}=\frac{7}{0^-}=-\infty,\\[6pt]
        \lim_{x\to3^+}\frac{2x+1}{x-3}=\frac{7}{0^+}=+\infty.
        \end{gathered}
        $$

        La recta $x=3$ és una asímptota vertical: a l'esquerra la gràfica baixa i a la dreta, puja.

    * **Asímptota horitzontal.** Numerador i denominador tenen el mateix grau:

        $$\lim_{x\to\pm\infty}\frac{2x+1}{x-3}=\frac{2}{1}=2.$$

        La recta $y=2$ és una asímptota horitzontal, tant a $+\infty$ com a $-\infty$.

    <div class="figura" markdown="1">
    ![Gràfica de (2x+1)/(x−3) amb les asímptotes x = 3 i y = 2](../img/limits-continuitat/asimptotes_vertical_horitzontal.svg)
    </div>

## Asímptotes obliqües

Hi ha funcions que, quan $x\to\pm\infty$, creixen sense fita però ho fan «com una recta» inclinada. Per exemple, $f(x)=\dfrac{x^2+1}{x}=x+\dfrac1x$: quan $x$ és molt gran, el terme $\dfrac1x$ és pràcticament zero i la gràfica es confon amb la de $y=x$.

!!! abstract "Definició: asímptota obliqua"
    La recta $y=mx+n$, amb $m\neq0$, és una **asímptota obliqua** de $f$ si

    $$
    \begin{gathered}
    \lim_{x\to+\infty}\big(f(x)-(mx+n)\big)=0\\[4pt]
    \text{o bé}\\[4pt]
    \lim_{x\to-\infty}\big(f(x)-(mx+n)\big)=0.
    \end{gathered}
    $$

És a dir, la distància vertical entre la gràfica i la recta tendeix a zero. Per trobar l'asímptota no fem servir la definició directament, sinó dos límits que ens donen el pendent i l'ordenada a l'origen.

!!! tip "Càlcul de l'asímptota obliqua"
    Si $f$ té una asímptota obliqua $y=mx+n$ quan $x\to+\infty$ (o quan $x\to-\infty$), aleshores

    $$m=\lim_{x\to\pm\infty}\frac{f(x)}{x},\qquad n=\lim_{x\to\pm\infty}\big(f(x)-mx\big).$$

    Hi ha asímptota obliqua si i només si tots dos límits són **finits** i $m\neq0$.

??? note "D'on surten aquestes fórmules?"
    Si $f(x)-(mx+n)\to0$, dividint per $x$ tenim $\dfrac{f(x)}{x}-m-\dfrac{n}{x}\to0$. Com que $\dfrac{n}{x}\to0$, ha de ser $\dfrac{f(x)}{x}\to m$. Un cop coneixem $m$, la mateixa definició diu que $f(x)-mx\to n$.

Dues observacions estalvien molta feina:

* Si $f$ té una **asímptota horitzontal** quan $x\to+\infty$, no en pot tenir cap d'obliqua en aquell mateix sentit (i igual quan $x\to-\infty$): la gràfica no pot acostar-se a dues rectes diferents alhora.
* En una **funció racional** $\dfrac{P(x)}{Q(x)}$ hi ha asímptota obliqua si i només si el grau del numerador és **exactament una unitat més gran** que el del denominador.

!!! example "**Exemple 2:** càlcul d'una asímptota obliqua"
    Troba l'asímptota obliqua de $f(x)=\dfrac{x^2+1}{x}$.

    El numerador té grau $2$ i el denominador, grau $1$: hi ha asímptota obliqua.

    * **Pendent:** $m=\lim\limits_{x\to\pm\infty}\dfrac{f(x)}{x}=\lim\limits_{x\to\pm\infty}\dfrac{x^2+1}{x^2}=1$.
    * **Ordenada a l'origen:**

        $$n=\lim_{x\to\pm\infty}\left(\frac{x^2+1}{x}-x\right)=\lim_{x\to\pm\infty}\frac{1}{x}=0.$$

    L'asímptota obliqua és la recta $y=x$, tant a $+\infty$ com a $-\infty$, com havíem intuït.

!!! note "Una drecera per a les funcions racionals"
    Si dividim $P(x)$ entre $Q(x)$, obtenim $\dfrac{P(x)}{Q(x)}=C(x)+\dfrac{R(x)}{Q(x)}$, on $C(x)$ és el quocient i $R(x)$ el residu. Com que el grau de $R$ és més petit que el de $Q$, la fracció $\dfrac{R(x)}{Q(x)}$ tendeix a $0$ a l'infinit. Per tant, quan el quocient $C(x)$ és de grau $1$, **l'asímptota obliqua és $y=C(x)$**.

## Estudi complet de les asímptotes

Per trobar totes les asímptotes d'una funció ho fem en aquest ordre:

1. **Verticals:** calculem el límit en els punts exclosos del domini (i en els punts de canvi, si és a trossos).
2. **Horitzontals:** calculem $\lim\limits_{x\to+\infty}f(x)$ i $\lim\limits_{x\to-\infty}f(x)$.
3. **Obliqües:** només en els sentits on no hi ha horitzontal, calculem $m$ i $n$.

!!! example "**Exemple 3:** totes les asímptotes d'una funció racional"
    Estudia les asímptotes de $f(x)=\dfrac{x^2-3}{x-2}$.

    * **Verticals.** $\operatorname{Dom}(f)=\mathbb{R}\setminus\{2\}$. En $x=2$ obtenim $\dfrac{1}{0}$:

        $$
        \begin{gathered}
        \lim_{x\to2^-}f(x)=\frac{1}{0^-}=-\infty,\\[6pt]
        \lim_{x\to2^+}f(x)=\frac{1}{0^+}=+\infty.
        \end{gathered}
        $$

        La recta $x=2$ és una asímptota vertical.

    * **Horitzontals.** El numerador té grau més alt, de manera que $\lim\limits_{x\to\pm\infty}f(x)=\pm\infty$. No n'hi ha.

    * **Obliqües.** El grau del numerador és una unitat més gran que el del denominador:

        $$
        \begin{aligned}
        m&=\lim_{x\to\pm\infty}\frac{x^2-3}{x^2-2x}=1,\\[5pt]
        n&=\lim_{x\to\pm\infty}\left(\frac{x^2-3}{x-2}-x\right)=\lim_{x\to\pm\infty}\frac{2x-3}{x-2}=2.
        \end{aligned}
        $$

        La recta $y=x+2$ és una asímptota obliqua a $+\infty$ i a $-\infty$.

    **Comprovació amb la divisió:** $x^2-3=(x-2)(x+2)+1$, de manera que $f(x)=x+2+\dfrac{1}{x-2}$. El quocient és $x+2$, com havia de ser.

    <div class="figura" markdown="1">
    ![Gràfica de (x²−3)/(x−2) amb les asímptotes x = 2 i y = x + 2](../img/limits-continuitat/asimptota_obliqua.svg)
    </div>

## Taula resum

| Asímptota | Equació | Condició |
|:--|:--|:--|
| Vertical | $x=a$ | $\lim\limits_{x\to a^\pm}f(x)=\pm\infty$ (almenys un lateral) |
| Horitzontal | $y=L$ | $\lim\limits_{x\to\pm\infty}f(x)=L\in\mathbb{R}$ |
| Obliqua | $y=mx+n$ | $m=\lim\limits_{x\to\pm\infty}\dfrac{f(x)}{x}\neq0$ i $n=\lim\limits_{x\to\pm\infty}\big(f(x)-mx\big)$, tots dos finits |

| Funció racional $\dfrac{P(x)}{Q(x)}$ | Asímptota a $\pm\infty$ |
|:--|:--|
| $\operatorname{grau}P<\operatorname{grau}Q$ | horitzontal $y=0$ |
| $\operatorname{grau}P=\operatorname{grau}Q$ | horitzontal $y=\dfrac{a_n}{b_m}$ (quocient dels coeficients principals) |
| $\operatorname{grau}P=\operatorname{grau}Q+1$ | obliqua |
| $\operatorname{grau}P>\operatorname{grau}Q+1$ | cap |

Hem vist que les asímptotes verticals apareixen en punts on la funció «es trenca». A l'apartat següent estudiarem amb precisió què vol dir que una funció sigui **contínua** i com es classifiquen els punts on no ho és.
