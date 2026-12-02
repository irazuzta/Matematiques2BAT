# Exercicis inspirats en les PAU

Exercicis 58–64. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Són **apartats sencers** d'exercicis de les PAU de Matemàtiques II de Catalunya, amb la convocatòria i la puntuació originals. Els altres apartats d'aquests exercicis fan servir derivades o integrals i els trobaràs als temes corresponents. A les PAU, cada resposta s'ha de **justificar**: explica sempre què fas i per què.

### Exercici 58

*PAU 2025, juny, sèrie 4, exercici 1a* · [0,5 punts]

Considereu la funció $f(x)=+\sqrt{1+x^3}$. Indiqueu el **domini** d'aquesta funció i els **talls** de la corba $y=f(x)$ amb els eixos de coordenades.

??? note "Mostra la solució"

    **Domini.** L'arrel quadrada només està definida quan el radicand no és negatiu:

    $$1+x^3\ge0\ \Leftrightarrow\ x^3\ge-1\ \Leftrightarrow\ x\ge-1$$

    L'última equivalència és certa perquè la funció $x^3$ és creixent: conserva les desigualtats. **Resposta:** $\operatorname{Dom}f=[-1,+\infty)$.

    **Talls amb els eixos.**

    * Eix $OY$ ($x=0$, que és del domini): $f(0)=\sqrt{1}=1$. El punt de tall és $(0,1)$.
    * Eix $OX$ ($f(x)=0$): $\sqrt{1+x^3}=0\ \Leftrightarrow\ x^3=-1\ \Leftrightarrow\ x=-1$. El punt de tall és $(-1,0)$.

    **Resposta:** la corba talla els eixos als punts $(0,1)$ i $(-1,0)$.

### Exercici 59

*PAU 2025, juny, sèrie 1, exercici 1a* · [1 punt]

Considereu la funció $f(x)=\dfrac{x^2-2x}{x-1}$. Determineu els **talls** de la corba $y=f(x)$ amb els eixos de coordenades, i les equacions de les seves possibles **asímptotes** verticals, horitzontals i obliqües.

??? note "Mostra la solució"

    El domini és $\mathbb{R}\setminus\{1\}$, perquè el denominador s'anul·la en $x=1$.

    **Talls amb els eixos.**

    * Eix $OY$: $f(0)=\dfrac{0}{-1}=0$. El punt de tall és $(0,0)$.
    * Eix $OX$: $x^2-2x=x(x-2)=0\ \Rightarrow\ x=0$ o $x=2$ (tots dos són del domini). Els punts de tall són $(0,0)$ i $(2,0)$.

    **Asímptota vertical.** L'únic candidat és $x=1$. El numerador hi val $1-2=-1\neq0$, per tant surt $\dfrac{-1}{0}$:

    $$\begin{gathered}\lim_{x\to1^-}\frac{x^2-2x}{x-1}=\frac{-1}{0^-}=+\infty\\[6pt] \lim_{x\to1^+}\frac{x^2-2x}{x-1}=\frac{-1}{0^+}=-\infty\end{gathered}$$

    Hi ha una **asímptota vertical** $x=1$.

    **Asímptota horitzontal.** El numerador té més grau que el denominador, de manera que

    $$\lim_{x\to+\infty}f(x)=+\infty,\qquad \lim_{x\to-\infty}f(x)=-\infty$$

    i **no** hi ha asímptota horitzontal.

    **Asímptota obliqua.** El grau del numerador supera en $1$ el del denominador. Calculem $m$ i $n$:

    $$m=\lim_{x\to\pm\infty}\frac{f(x)}{x}=\lim_{x\to\pm\infty}\frac{x^2-2x}{x^2-x}=1$$

    $$\begin{aligned} n&=\lim_{x\to\pm\infty}\big(f(x)-x\big)=\lim_{x\to\pm\infty}\frac{x^2-2x-x^2+x}{x-1}\\[6pt] &=\lim_{x\to\pm\infty}\frac{-x}{x-1}=-1\end{aligned}$$

    També es veu fent la divisió: $\dfrac{x^2-2x}{x-1}=x-1-\dfrac{1}{x-1}$, i el residu $-\dfrac{1}{x-1}$ tendeix a $0$.

    **Resposta:** talls $(0,0)$ i $(2,0)$; asímptota vertical $x=1$; cap asímptota horitzontal; asímptota obliqua $y=x-1$ (a $+\infty$ i a $-\infty$).

### Exercici 60

*PAU 2026, setembre, sèrie 2, exercici 1.2* · [0,75 punts]

Considereu la funció $f(x)=\dfrac{5x}{x^2+1}$. Calculeu les equacions de totes les **asímptotes** d'aquesta funció (si en té) i dibuixeu un **esbós** de la seva gràfica.

??? note "Mostra la solució"

    **Asímptotes verticals.** El denominador $x^2+1$ és sempre positiu i no s'anul·la mai: el domini és $\mathbb{R}$ i **no** hi ha asímptotes verticals.

    **Asímptotes horitzontals.** El denominador té més grau que el numerador:

    $$\lim_{x\to+\infty}\frac{5x}{x^2+1}=0,\qquad \lim_{x\to-\infty}\frac{5x}{x^2+1}=0$$

    La recta $y=0$ (l'eix d'abscisses) és **asímptota horitzontal** a $+\infty$ i a $-\infty$. Com que n'hi ha d'horitzontal pels dos costats, **no** hi ha asímptotes obliqües.

    **Esbós.** Recollim la informació que tenim:

    * $f(0)=0$: la gràfica passa per l'origen, que és l'únic tall amb els eixos.
    * Signe: $f(x)$ té el signe de $x$, perquè el denominador és positiu. És negativa per a $x<0$ i positiva per a $x>0$.
    * Simetria: $f(-x)=\dfrac{-5x}{x^2+1}=-f(x)$. La funció és **senar** i la gràfica és simètrica respecte de l'origen.
    * Com que és positiva per a $x>0$, val $0$ en $x=0$ i tendeix a $0$ a $+\infty$, ha de pujar i tornar a baixar: té un màxim. Per simetria, té un mínim per a $x<0$. A l'apartat 1.1 de l'exercici, amb derivades, es troba que són $(1,\,\tfrac52)$ i $(-1,\,-\tfrac52)$.

    <div class="figura" markdown="1">
    ![Gràfica de f(x)=5x/(x^2+1): passa per l'origen, té un màxim a (1, 5/2) i un mínim a (−1, −5/2) i s'acosta a l'eix d'abscisses pels dos costats](../../img/limits-continuitat/pau_esbos_5x.svg)
    </div>

### Exercici 61

*PAU 2026, juny, sèrie 1, exercici 1.1* · [1 punt]

Considereu la funció definida a trossos següent:

$$
f(x)=\begin{cases} 5e^{2x} & \text{si } x\le0 \\[5pt] (x+m)^2+1 & \text{si } 0<x<2 \\[5pt] 1 & \text{si } 2\le x \end{cases}
$$

on $m$ és un paràmetre real. Determineu els valors de $m$ que fan que la funció $f(x)$ sigui **contínua** en tot el seu domini. Justifiqueu la resposta.

??? note "Mostra la solució"

    Cada tros és contínu al seu interval: una exponencial, un polinomi i una constant. Per tant, $f$ és contínua en tots els punts excepte, potser, els punts de canvi $x=0$ i $x=2$.

    **En $x=0$:**

    * $f(0)=\displaystyle\lim_{x\to0^-}f(x)=5e^{0}=5$.
    * $\displaystyle\lim_{x\to0^+}f(x)=(0+m)^2+1=m^2+1$.

    Cal que $m^2+1=5$, és a dir, $m^2=4$: $\ m=2$ o $m=-2$.

    **En $x=2$:**

    * $\displaystyle\lim_{x\to2^-}f(x)=(2+m)^2+1$.
    * $f(2)=\displaystyle\lim_{x\to2^+}f(x)=1$.

    Cal que $(2+m)^2+1=1$, és a dir, $(2+m)^2=0$: $\ m=-2$.

    Les dues condicions s'han de complir alhora. $m=2$ fa $f$ contínua en $x=0$, però no en $x=2$, perquè $(2+2)^2+1=17\neq1$.

    **Resposta:** $f$ és contínua en tot $\mathbb{R}$ només per a $m=-2$.

### Exercici 62

*PAU 2023, setembre, sèrie 2, qüestió 4a* · [1,25 punts]

Sigui la funció $f(x)$ definida per $f(x)=-3x+e^{2x^3-1}$. Justifiqueu que $f(x)=2$ té una solució en l'interval $(-1,0)$.

??? note "Mostra la solució"

    Volem un $c\in(-1,0)$ amb $f(c)=2$, és a dir, un zero de la funció auxiliar

    $$g(x)=f(x)-2=-3x+e^{2x^3-1}-2$$

    * **Continuïtat:** $g$ és la suma d'un polinomi i de la composició d'una exponencial amb un polinomi. És contínua a tot $\mathbb{R}$ i, en particular, a $[-1,0]$.
    * **Signes als extrems:**

    $$\begin{aligned} g(-1)&=3+e^{-3}-2=1+e^{-3}\approx1{,}05>0\\[5pt] g(0)&=e^{-1}-2\approx-1{,}63<0 \end{aligned}$$

    Pel **teorema de Bolzano**, existeix $c\in(-1,0)$ amb $g(c)=0$, és a dir, amb $f(c)=2$.

    **Resposta:** l'equació $f(x)=2$ té almenys una solució a $(-1,0)$. (Numèricament, $c\approx-0{,}58$.)

    També es pot fer amb el teorema dels valors intermedis aplicat a $f$: $f(-1)\approx3{,}05$ i $f(0)\approx0{,}37$, i $2$ és entre tots dos valors.

### Exercici 63

*PAU 2024, setembre, sèrie 3, qüestió 1a* · [1,25 punts]

Considereu la funció polinòmica $f(x)=3x^{13}+5x^3+2$. Justifiqueu que la seva gràfica **talla l'eix de les abscisses** en un punt de l'interval $[-2,0]$. Doneu un interval de longitud $0{,}5$ on es trobi aquest punt de tall.

??? note "Mostra la solució"

    * **Continuïtat:** $f$ és polinòmica, per tant és contínua a $[-2,0]$.
    * **Signes als extrems:**

    $$\begin{aligned} f(-2)&=3\cdot(-8192)+5\cdot(-8)+2=-24\,614<0\\[5pt] f(0)&=2>0 \end{aligned}$$

    Pel **teorema de Bolzano**, existeix $c\in(-2,0)$ amb $f(c)=0$: la gràfica talla l'eix d'abscisses en aquest interval.

    **Interval de longitud $0{,}5$.** Avaluem $f$ en punts intermedis fins a trobar un canvi de signe entre dos punts separats $0{,}5$:

    | $x$ | $-2$ | $-1{,}5$ | $-1$ | $-0{,}5$ | $0$ |
    |:--:|:--:|:--:|:--:|:--:|:--:|
    | $f(x)$ | $-24\,614$ | $\approx-598{,}73$ | $-6$ | $\approx1{,}37$ | $2$ |
    | signe | $-$ | $-$ | $-$ | $+$ | $+$ |

    El signe canvia entre $x=-1$ i $x=-0{,}5$. Aplicant-hi de nou Bolzano:

    **Resposta:** el punt de tall és a l'interval $[-1;\,-0{,}5]$. (Numèricament, $c\approx-0{,}73$.)

### Exercici 64

*PAU 2024, juny, sèrie 5, qüestió 1a* · [0,75 punts]

Considereu la funció $f(x)=-2+10\,(x-1)\ln x$, definida per a $x>0$. Comproveu que $f(x)$ té una **arrel** a l'interval $[1;\,1{,}5]$ i busqueu un interval d'una dècima de longitud que també contingui aquesta mateixa arrel.

??? note "Mostra la solució"

    * **Continuïtat:** $f$ és producte i suma de funcions contínues per a $x>0$ (un polinomi i el logaritme). És contínua a $[1;\,1{,}5]$.
    * **Signes als extrems:**

    $$\begin{aligned} f(1)&=-2+10\cdot0\cdot\ln1=-2<0\\[5pt] f(1{,}5)&=-2+5\ln1{,}5\approx-2+2{,}03=0{,}03>0 \end{aligned}$$

    Pel **teorema de Bolzano**, $f$ té una arrel a $(1;\,1{,}5)$.

    **Interval d'una dècima.** Avaluem $f$ a les dècimes de l'interval:

    | $x$ | $1{,}1$ | $1{,}2$ | $1{,}3$ | $1{,}4$ | $1{,}5$ |
    |:--:|:--:|:--:|:--:|:--:|:--:|
    | $f(x)$ | $\approx-1{,}90$ | $\approx-1{,}64$ | $\approx-1{,}21$ | $\approx-0{,}65$ | $\approx0{,}03$ |

    El signe canvia entre $1{,}4$ i $1{,}5$.

    **Resposta:** l'arrel és a l'interval $[1{,}4;\,1{,}5]$. Com que $f(1{,}5)$ és molt petit, l'arrel és molt a prop de $1{,}5$: numèricament, $c\approx1{,}496$.
