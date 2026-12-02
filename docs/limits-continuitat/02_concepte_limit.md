# Concepte de límit

A l'apartat anterior hem vist que moltes funcions no estan definides en alguns punts: on s'anul·la un denominador, on el radicand d'una arrel és negatiu… Però que no puguem calcular $f(a)$ no vol dir que no puguem dir res de la funció en aquell punt. El **límit** descriu què fa la funció **a prop** de $a$, que sovint és el que ens interessa de debò. Ja el vas treballar a 1r; ara el refermem i fixem la notació que farem servir tot el curs.

## La idea de límit

Considerem la funció $f(x)=\dfrac{x^2-9}{x-3}$. El denominador s'anul·la en $x=3$, de manera que $\operatorname{Dom}(f)=\mathbb{R}\setminus\{3\}$ i no té sentit calcular $f(3)$. Però sí que podem calcular la funció en valors **molt propers** a $3$:

| $x<3$ | $f(x)$ | $x>3$ | $f(x)$ |
|:-:|:-:|:-:|:-:|
| $2{,}9$ | $5{,}9$ | $3{,}1$ | $6{,}1$ |
| $2{,}99$ | $5{,}99$ | $3{,}01$ | $6{,}01$ |
| $2{,}999$ | $5{,}999$ | $3{,}001$ | $6{,}001$ |
| $2{,}9999$ | $5{,}9999$ | $3{,}0001$ | $6{,}0001$ |

Com més a prop de $3$ prenem la $x$, més a prop de $6$ queda $f(x)$, tant si ens hi acostem per l'esquerra com per la dreta. Diem que el límit de $f$ quan $x$ tendeix a $3$ és $6$. Gràficament, la funció és la recta $y=x+3$ amb un **forat** en el punt $(3,6)$:

<div class="figura" markdown="1">
![Gràfica de (x²−9)/(x−3): la recta y = x + 3 amb un forat al punt (3, 6)](../img/limits-continuitat/limit_forat.svg)
</div>

!!! abstract "Definició: límit d'una funció en un punt"
    Diem que el **límit** de $f$ quan $x$ tendeix a $a$ és $L$, i escrivim

    $$\lim_{x\to a}f(x)=L,$$

    si podem aconseguir que $f(x)$ sigui tan a prop de $L$ com vulguem prenent valors de $x$ prou propers a $a$ (i diferents d'$a$).

!!! note "El límit no depèn del valor en el punt"
    Per calcular el límit en $a$ no fem servir mai $f(a)$: només els valors de la funció **al voltant** d'$a$. Per això el límit pot existir encara que $f(a)$ no existeixi, com a l'exemple. I si definíssim $f(3)$ amb un valor qualsevol, el límit continuaria essent $6$.

## Càlcul directe en punts del domini

Per a les funcions elementals (polinòmiques, racionals, irracionals, exponencials, logarítmiques i trigonomètriques i les que s'obtenen combinant-les), el càlcul del límit en un punt del domini és molt senzill: n'hi ha prou de substituir.

!!! tip "Propietat: límit en un punt del domini"
    Si $f$ és una funció elemental i $a\in\operatorname{Dom}(f)$, aleshores

    $$\lim_{x\to a}f(x)=f(a).$$

!!! example "**Exemple 1:** límits per substitució directa"
    Calcula $\lim\limits_{x\to2}\left(x^2+3x-1\right)$ i $\lim\limits_{x\to0}\dfrac{x+1}{x-1}$.

    * El polinomi està definit a tot $\mathbb{R}$:

        $$\lim_{x\to2}\left(x^2+3x-1\right)=2^2+3\cdot2-1=9.$$

    * La funció racional està definida en $x=0$, perquè el denominador hi val $-1\neq0$:

        $$\lim_{x\to0}\frac{x+1}{x-1}=\frac{0+1}{0-1}=-1.$$

Quan el punt **no** és del domini, com a l'exemple de la taula, substituir no funciona i cal estudiar la funció amb més cura. Ho aprendrem a fer als apartats següents.

## Límits laterals

A un punt de la recta real ens hi podem acostar per dos costats: per l'**esquerra**, amb valors més petits que $a$, o per la **dreta**, amb valors més grans. Sovint convé estudiar cada costat per separat.

!!! info "Notació: límits laterals"
    * $\lim\limits_{x\to a^-}f(x)$ és el **límit per l'esquerra**: $x$ s'acosta a $a$ amb valors $x<a$.
    * $\lim\limits_{x\to a^+}f(x)$ és el **límit per la dreta**: $x$ s'acosta a $a$ amb valors $x>a$.

A la taula del principi hem vist que $\lim\limits_{x\to3^-}f(x)=6$ i que $\lim\limits_{x\to3^+}f(x)=6$. Com que coincideixen, el límit existeix i val $6$. Això és un fet general:

!!! tip "Propietat: existència del límit"
    El límit de $f$ en $a$ existeix si i només si existeixen els dos límits laterals i són iguals:

    $$\lim_{x\to a}f(x)=L\ \Leftrightarrow\ \lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=L.$$

    Si els límits laterals són diferents, el límit en $a$ **no existeix**.

Els límits laterals són imprescindibles en les **funcions definides a trossos**, on l'expressió de la funció canvia a cada costat del punt de canvi. També quan la funció només està definida a un costat del punt: per exemple, $\ln x$ només està definida per a $x>0$, i en $x=0$ només té sentit el límit per la dreta.

!!! example "**Exemple 2:** límits laterals diferents"
    Estudia el límit en $x=0$ de la funció $g(x)=\begin{cases}-x+1, & x<0\\ x, & x\geq0\end{cases}$.

    A cada costat de $0$ fem servir l'expressió que hi correspon:

    $$
    \begin{gathered}
    \lim_{x\to0^-}g(x)=\lim_{x\to0^-}(-x+1)=1,\\[6pt]
    \lim_{x\to0^+}g(x)=\lim_{x\to0^+}x=0.
    \end{gathered}
    $$

    Com que $1\neq0$, **el límit de $g$ en $x=0$ no existeix**. A la gràfica es veu el salt: per l'esquerra la funció s'acosta a l'altura $1$ i per la dreta, a l'altura $0$.

    <div class="figura" markdown="1">
    ![Gràfica de g: dues semirectes que s'acosten a alçades diferents en x = 0](../img/limits-continuitat/limits_laterals_diferents.svg)
    </div>

## Límits infinits

De vegades, quan $x$ s'acosta a $a$, els valors de $f(x)$ no s'acosten a cap nombre, sinó que **creixen sense fita**: podem fer-los tan grans com vulguem prenent $x$ prou a prop de $a$. Diem aleshores que el límit és $+\infty$. Si decreixen sense fita (es fan negatius i tan grans en valor absolut com vulguem), el límit és $-\infty$.

!!! info "Notació: límits infinits"
    * $\lim\limits_{x\to a}f(x)=+\infty$: $f(x)$ creix sense fita quan $x$ s'acosta a $a$.
    * $\lim\limits_{x\to a}f(x)=-\infty$: $f(x)$ decreix sense fita quan $x$ s'acosta a $a$.
    * $\lim\limits_{x\to a}f(x)=\infty$: el valor absolut $\lvert f(x)\rvert$ creix sense fita, sense precisar el signe. S'usa quan els dos límits laterals són infinits però de signe contrari.

    Igualment es pot escriure per a cada límit lateral.

!!! example "**Exemple 3:** la funció $f(x)=\dfrac{1}{x}$ a prop de $0$"
    Quan $x$ és positiu i molt petit, $\dfrac{1}{x}$ és positiu i molt gran: $\dfrac{1}{0{,}01}=100$, $\dfrac{1}{0{,}0001}=10\,000$… Quan $x$ és negatiu i molt a prop de $0$, passa el mateix però amb signe negatiu. Per tant,

    $$\lim_{x\to0^-}\frac{1}{x}=-\infty,\qquad \lim_{x\to0^+}\frac{1}{x}=+\infty.$$

    Els límits laterals tenen signe contrari, de manera que escrivim $\lim\limits_{x\to0}\dfrac{1}{x}=\infty$.

    <div class="figura" markdown="1">
    ![Gràfica de 1/x: les dues branques s'allunyen cap a +∞ i −∞ a prop de x = 0](../img/limits-continuitat/limits_infinits_1x.svg)
    </div>

Quan algun límit lateral en $a$ és infinit, la gràfica s'acosta indefinidament a la recta vertical $x=a$: és una **asímptota vertical**. Les estudiarem a fons a l'apartat d'asímptotes.

## Límits a l'infinit

També ens interessa saber què fa una funció quan la $x$ es fa **molt gran**, positiva ($x\to+\infty$) o negativa ($x\to-\infty$). Ara és la variable la que creix sense fita, i el resultat del límit pot ser un nombre real o bé $\pm\infty$.

!!! info "Notació: límits a l'infinit"
    * $\lim\limits_{x\to+\infty}f(x)$ descriu què fa $f(x)$ quan $x$ pren valors positius cada vegada més grans.
    * $\lim\limits_{x\to-\infty}f(x)$ descriu què fa $f(x)$ quan $x$ pren valors negatius cada vegada més grans en valor absolut.

!!! example "**Exemple 4:** límits a l'infinit de funcions senzilles"
    * $\lim\limits_{x\to+\infty}\dfrac{1}{x}=0$: dividir $1$ entre un nombre cada vegada més gran dona un resultat cada vegada més petit.
    * $\lim\limits_{x\to+\infty}(-x)=-\infty$: quan $x$ creix, $-x$ decreix sense fita.
    * $\lim\limits_{x\to-\infty}x^2=+\infty$: el quadrat d'un nombre negatiu molt gran en valor absolut és positiu i molt gran.
    * $\lim\limits_{x\to-\infty}x^3=-\infty$: l'exponent senar conserva el signe negatiu.

Quan el límit a l'infinit és un nombre real $L$, la gràfica s'acosta a la recta horitzontal $y=L$: és una **asímptota horitzontal**. A l'exemple, $y=0$ ho és de $\dfrac{1}{x}$.

## Límits de polinomis a l'infinit

En un polinomi, quan $x\to\pm\infty$ el terme de grau més alt creix molt més de pressa que tots els altres i acaba decidint el resultat.

!!! tip "Propietat: límit d'un polinomi a l'infinit"
    Si $P(x)=a_nx^n+a_{n-1}x^{n-1}+\dots+a_1x+a_0$ és un polinomi de grau $n\geq1$, el seu límit a l'infinit és el del **terme dominant** $a_nx^n$:

    $$\lim_{x\to\pm\infty}P(x)=\lim_{x\to\pm\infty}a_nx^n,$$

    que sempre és $+\infty$ o $-\infty$. El signe depèn del signe d'$a_n$ i, quan $x\to-\infty$, també de si el grau $n$ és parell o senar:

    | | $x\to+\infty$ | $x\to-\infty$, $n$ parell | $x\to-\infty$, $n$ senar |
    |:-:|:-:|:-:|:-:|
    | $a_n>0$ | $+\infty$ | $+\infty$ | $-\infty$ |
    | $a_n<0$ | $-\infty$ | $-\infty$ | $+\infty$ |

No cal memoritzar la taula: n'hi ha prou d'aplicar la regla dels signes. Si $x\to-\infty$, $x^n$ és positiu quan $n$ és parell i negatiu quan $n$ és senar, i després multipliquem pel signe d'$a_n$.

!!! example "**Exemple 5:** polinomis quan $x\to-\infty$"
    * $\lim\limits_{x\to-\infty}\left(-2x^4+5x^2-1\right)=\lim\limits_{x\to-\infty}\left(-2x^4\right)=-\infty$. El grau és parell, de manera que $x^4\to+\infty$, i en multiplicar per $-2$ el resultat és $-\infty$.
    * $\lim\limits_{x\to-\infty}\left(3x^3-x+4\right)=\lim\limits_{x\to-\infty}3x^3=-\infty$. El grau és senar, de manera que $x^3\to-\infty$, i el coeficient positiu conserva el signe.

!!! warning "Compte: un polinomi no constant no té límit finit a l'infinit"
    En un punt $a$, el límit d'un polinomi és sempre un nombre real, $P(a)$. A l'infinit, en canvi, el límit d'un polinomi de grau $n\geq1$ és **sempre** $+\infty$ o $-\infty$.

## Taula resum

| Límit | Què vol dir | Exemple |
|:--|:--|:--|
| $\lim\limits_{x\to a}f(x)=L$ | $f(x)$ s'acosta a $L$ quan $x$ s'acosta a $a$ | $\lim\limits_{x\to3}\dfrac{x^2-9}{x-3}=6$ |
| $\lim\limits_{x\to a^\pm}f(x)$ | el mateix, només per un costat | $\lim\limits_{x\to0^-}g(x)=1$ |
| $\lim\limits_{x\to a}f(x)=\pm\infty$ | $f(x)$ creix o decreix sense fita | $\lim\limits_{x\to0^+}\dfrac1x=+\infty$ |
| $\lim\limits_{x\to\pm\infty}f(x)$ | què fa $f(x)$ quan $x$ es fa molt gran | $\lim\limits_{x\to+\infty}\dfrac1x=0$ |

Recorda: el límit existeix només si els dos límits laterals coincideixen, i en un punt del domini d'una funció elemental n'hi ha prou de substituir. A l'apartat següent veurem com es combinen els límits quan sumem, multipliquem o dividim funcions, i què passa quan les operacions donen **indeterminacions**.
