# Exercicis inspirats en les PAU

Exercicis 56–74. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Són **apartats sencers** o **exercicis sencers** de les PAU de Matemàtiques II de Catalunya, amb la convocatòria i la puntuació originals. Els apartats que no hi són fan servir integrals o continguts d'altres temes. A les PAU, cada resposta s'ha de **justificar**: explica sempre què fas i per què. Convenció de curvatura d'aquests apunts: **còncava** $\smile$ si $f''>0$ i **convexa** $\frown$ si $f''<0$.

### Exercici 56

*PAU 2021, juny, sèrie 5, qüestió 2a* · [1,25 punts]

Siguin les funcions $f(x)=x^3-9x$ i $g(x)=7x$. Estudieu els intervals de creixement i decreixement de $f(x)$.

??? note "Mostra la solució"

    $f$ és un polinomi, derivable a tot $\mathbb{R}$:

    $$f'(x)=3x^2-9=3\left(x^2-3\right)=0\ \Leftrightarrow\ x=\pm\sqrt3$$

    | Interval | Signe de $f'$ | $f$ |
    |:--|:--|:--|
    | $\left(-\infty,-\sqrt3\right)$ | $+$ | $\nearrow$ |
    | $\left(-\sqrt3,\sqrt3\right)$ | $-$ | $\searrow$ |
    | $\left(\sqrt3,+\infty\right)$ | $+$ | $\nearrow$ |

    **Resposta:** $f$ és creixent en $\left(-\infty,-\sqrt3\right)\cup\left(\sqrt3,+\infty\right)$ i decreixent en $\left(-\sqrt3,\sqrt3\right)$. Té un màxim relatiu en $\left(-\sqrt3,6\sqrt3\right)$ i un mínim relatiu en $\left(\sqrt3,-6\sqrt3\right)$.

### Exercici 57

*PAU 2026, setembre, sèrie 2, exercicis 1.1 i 1.3* · [1 punt + 0,75 punts]

Considereu la funció $f(x)=\dfrac{5x}{x^2+1}$.

- **1.1.** Estudieu-ne el domini i els intervals de creixement i decreixement, així com els possibles màxims i mínims locals.
- **1.3.** Calculeu l'equació de la recta normal (és a dir, la recta perpendicular a la tangent) a la corba $y=f(x)$ en el punt d'abscissa $x=2$.

??? note "Mostra la solució"

    **1.1.** El denominador $x^2+1$ no s'anul·la mai: el domini és $\mathbb{R}$. Derivem:

    $$f'(x)=\frac{5\left(x^2+1\right)-5x\cdot2x}{\left(x^2+1\right)^2}=\frac{5\left(1-x^2\right)}{\left(x^2+1\right)^2}$$

    El signe és el de $1-x^2$, que s'anul·la en $x=\pm1$:

    | Interval | Signe de $f'$ | $f$ |
    |:--|:--|:--|
    | $(-\infty,-1)$ | $-$ | $\searrow$ |
    | $(-1,1)$ | $+$ | $\nearrow$ |
    | $(1,+\infty)$ | $-$ | $\searrow$ |

    **Mínim local** en $\left(-1,-\dfrac52\right)$ i **màxim local** en $\left(1,\dfrac52\right)$.

    **1.3.** $f(2)=\dfrac{10}{5}=2$ i $f'(2)=\dfrac{5\,(1-4)}{25}=-\dfrac35$. La normal té pendent $-\dfrac{1}{f'(2)}=\dfrac53$:

    $$y-2=\frac53\,(x-2)\ \Rightarrow\ y=\frac53\,x-\frac43$$

### Exercici 58

*PAU 2025, juny, sèrie 1, exercicis 1b i 1c* · [1 punt + 0,5 punts]

Considereu la funció $f(x)=\dfrac{x^2-2x}{x-1}$.

- **b)** Calculeu les equacions de les rectes tangents a la corba $y=f(x)$ en els punts $x=0$ i $x=2$. Aquestes dues rectes són paral·leles? Justifiqueu la resposta.
- **c)** Hi ha algun punt on la recta tangent a $f(x)$ tingui pendent $1$? En cas afirmatiu, trobeu-lo.

??? note "Mostra la solució"

    $$\begin{aligned}f'(x)&=\frac{(2x-2)(x-1)-\left(x^2-2x\right)}{(x-1)^2}\\[6pt]&=\frac{x^2-2x+2}{(x-1)^2}\end{aligned}$$

    **b)** $f(0)=0$ i $f'(0)=\dfrac{2}{1}=2$: tangent $y=2x$. $\ f(2)=0$ i $f'(2)=\dfrac{2}{1}=2$: tangent $y=2(x-2)=2x-4$.

    Les dues rectes tenen el **mateix pendent**, $2$, i ordenades a l'origen diferents: **són paral·leles**.

    **c)** Volem $f'(x)=1$:

    $$\begin{gathered}\frac{x^2-2x+2}{(x-1)^2}=1\ \Leftrightarrow\ x^2-2x+2=x^2-2x+1\\[6pt]\Leftrightarrow\ 2=1\end{gathered}$$

    L'equació no té solució: **no hi ha cap punt** amb tangent de pendent $1$. De fet, $f'(x)=1+\dfrac{1}{(x-1)^2}>1$ per a tot $x$ del domini.

### Exercici 59

*PAU 2022, setembre, sèrie 3, qüestió 4a* · [1,25 punts]

Considereu la funció

$$f(x)=\begin{cases}\ln(x), & \text{si } x\in(0,e)\\[4pt] ax+b, & \text{si } x\in[e,4)\end{cases}$$

on $a$ i $b$ són nombres reals. Trobeu el valor de $a$ i de $b$ per tal que la funció sigui contínua i derivable a l'interval $(0,4)$.

??? note "Mostra la solució"

    Cada tros és contínu i derivable al seu interval; només cal estudiar $x=e$.

    * **Continuïtat en $x=e$:** $\lim\limits_{x\to e^-}\ln x=\ln e=1$ i $f(e)=ae+b$. Cal que $ae+b=1$.
    * **Derivabilitat en $x=e$:** $f'(e^-)=\dfrac1e$ i $f'(e^+)=a$. Cal que $a=\dfrac1e$.

    Substituint, $\dfrac1e\cdot e+b=1\ \Rightarrow\ b=0$.

    **Resposta:** $a=\dfrac1e$ i $b=0$. El segon tros és la recta $y=\dfrac xe$, que és precisament la tangent a $y=\ln x$ en $x=e$.

### Exercici 60

*PAU 2021, juny, sèrie 5, qüestió 6a* · [1,25 punts]

Sigui $f(x)=2x^3+mx^2+nx+p$ una funció que té dos extrems relatius en $x=-3$ i en $x=1$ i que passa pel punt $(3,4)$. Calculeu els valors de $m$, $n$ i $p$.

??? note "Mostra la solució"

    $f'(x)=6x^2+2mx+n$. Imposem les tres condicions:

    * Extrem en $x=-3$: $\ f'(-3)=54-6m+n=0$.
    * Extrem en $x=1$: $\ f'(1)=6+2m+n=0$.
    * Passa per $(3,4)$: $\ f(3)=54+9m+3n+p=4$.

    Restant les dues primeres equacions, $48-8m=0\ \Rightarrow\ m=6$, i llavors $n=-6-12=-18$. De la tercera, $54+54-54+p=4\ \Rightarrow\ p=-50$.

    **Resposta:** $m=6$, $n=-18$ i $p=-50$, és a dir, $f(x)=2x^3+6x^2-18x-50$. **Comprovació:** $f'(x)=6x^2+12x-18=6(x+3)(x-1)$, que canvia de signe en $-3$ i en $1$.

### Exercici 61

*PAU 2022, juny, sèrie 2, qüestió 1b* · [0,75 punts]

Sigui $f'(x)=3x^2-12x$ la derivada d'una funció $f(x)$. Calculeu l'abscissa del punt d'inflexió de $f(x)$ i estudieu la concavitat de la funció.

??? note "Mostra la solució"

    No cal conèixer $f$: n'hi ha prou de derivar $f'$. $\ f''(x)=6x-12=0\ \Leftrightarrow\ x=2$.

    $f''<0$ en $(-\infty,2)$ i $f''>0$ en $(2,+\infty)$: la funció és convexa $\frown$ en $(-\infty,2)$ i còncava $\smile$ en $(2,+\infty)$. La curvatura canvia en $x=2$: el **punt d'inflexió** té abscissa $x=2$.

### Exercici 62

*PAU 2022, juny, sèrie 2, qüestió 4a* · [1 punt]

Trobeu una funció polinòmica $y=g(x)$ de grau $3$ tal que talli l'eix de les ordenades en el punt $(0,5)$, que la recta tangent a $y=g(x)$ en el punt d'abscissa $x=1$ sigui horitzontal i que $g''(x)=2x+1$.

??? note "Mostra la solució"

    Sigui $g(x)=ax^3+bx^2+cx+d$. Aleshores $g'(x)=3ax^2+2bx+c$ i $g''(x)=6ax+2b$.

    * $g''(x)=2x+1$: $\ 6a=2$ i $2b=1$, és a dir, $a=\dfrac13$ i $b=\dfrac12$.
    * Talla l'eix d'ordenades en $(0,5)$: $\ g(0)=d=5$.
    * Tangent horitzontal en $x=1$: $\ g'(1)=3a+2b+c=1+1+c=0\ \Rightarrow\ c=-2$.

    **Resposta:** $g(x)=\dfrac13\,x^3+\dfrac12\,x^2-2x+5$.

### Exercici 63

*PAU 2023, juny, sèrie 1, qüestió 1* · [2,5 punts]

Calculeu els coeficients $a$, $b$, $c$ i $d$ de la funció $f(x)=ax^3+bx^2+cx+d$ si sabem que l'equació de la recta tangent a la gràfica de la funció $f$ en el punt d'inflexió $(1,0)$ és $y=-3x+3$ i que la funció té un extrem relatiu en el punt de la gràfica d'abscissa $x=0$.

??? note "Mostra la solució"

    $f'(x)=3ax^2+2bx+c$ i $f''(x)=6ax+2b$. Traduïm cada dada a una equació:

    * Passa per $(1,0)$: $\ a+b+c+d=0$.
    * La tangent en $x=1$ té pendent $-3$: $\ f'(1)=3a+2b+c=-3$.
    * Inflexió en $x=1$: $\ f''(1)=6a+2b=0$.
    * Extrem en $x=0$: $\ f'(0)=c=0$.

    Amb $c=0$: de la tercera, $b=-3a$; a la segona, $3a-6a=-3\ \Rightarrow\ a=1$, i $b=-3$. De la primera, $1-3+0+d=0\ \Rightarrow\ d=2$.

    **Resposta:** $a=1$, $b=-3$, $c=0$ i $d=2$: $\ f(x)=x^3-3x^2+2$.

    **Comprovació:** $f(1)=0$, $f'(1)=3-6=-3$, $f''(x)=6x-6$ canvia de signe en $x=1$, i $f'(x)=3x(x-2)$ canvia de signe en $x=0$ (és un màxim).

### Exercici 64

*PAU 2025, setembre, sèrie 3, exercici 3c* · [1 punt]

Una empresa de calçat esportiu ha creat una sabatilla amb amortiment per a minimitzar les lesions per sesamoïditis. Els beneficis generats per la venda d'aquest producte, en milers d'euros, segueixen una funció de la forma $f(x)=ax^3+bx^2+cx$, on $x$ són els anys transcorreguts des que la sabatilla va sortir a la venda i $a$, $b$ i $c$ són constants reals.

Calculeu els valors de $a$, $b$ i $c$ sabent que el primer any es van obtenir el màxim de beneficis, amb un valor de $8\,000$ euros, i que el segon any va haver-hi un punt d'inflexió en els beneficis.

??? note "Mostra la solució"

    $f'(x)=3ax^2+2bx+c$ i $f''(x)=6ax+2b$. Les dades, amb els beneficis en milers d'euros:

    * Màxim en $x=1$: $\ f'(1)=3a+2b+c=0$.
    * Valor del màxim: $\ f(1)=a+b+c=8$.
    * Inflexió en $x=2$: $\ f''(2)=12a+2b=0\ \Rightarrow\ b=-6a$.

    Restant les dues primeres equacions: $2a+b=-8$. Amb $b=-6a$: $\ -4a=-8\ \Rightarrow\ a=2$, $b=-12$ i $c=8-2+12=18$.

    **Resposta:** $a=2$, $b=-12$ i $c=18$: $\ f(x)=2x^3-12x^2+18x$. **Comprovació:** $f''(1)=12-24=-12<0$, de manera que en $x=1$ hi ha de veritat un màxim.

### Exercici 65

*PAU 2021, juny, sèrie 2, qüestió 6* · [2,5 punts]

Considereu la funció $f(x)=e^{x-1}-x-1$.

- **a)** Estudieu-ne la continuïtat, els extrems relatius i els intervals de creixement i decreixement. [1,25 punts]
- **b)** Demostreu que l'equació $f(x)=0$ té exactament dues solucions entre $x=-1$ i $x=3$. [1,25 punts]

??? note "Mostra la solució"

    **a)** És la diferència d'una exponencial i un polinomi: és **contínua** i derivable a tot $\mathbb{R}$.

    $f'(x)=e^{x-1}-1=0\ \Leftrightarrow\ e^{x-1}=1\ \Leftrightarrow\ x=1$. Si $x<1$, $e^{x-1}<1$ i $f'<0$; si $x>1$, $f'>0$. La funció és decreixent en $(-\infty,1)$ i creixent en $(1,+\infty)$, amb un **mínim relatiu** en $(1,f(1))=(1,-1)$.

    **b)** Calculem el valor de $f$ en els extrems i en el mínim:

    $$\begin{gathered}f(-1)=e^{-2}>0,\qquad f(1)=-1<0\\[6pt]f(3)=e^2-4>0\end{gathered}$$

    * En $[-1,1]$: $f$ és contínua i canvia de signe; per Bolzano hi ha una solució en $(-1,1)$. Com que $f$ hi és estrictament decreixent, és **única**.
    * En $[1,3]$: el mateix raonament, amb $f$ estrictament creixent, dona **una única** solució en $(1,3)$.

    **Resposta:** hi ha exactament dues solucions entre $-1$ i $3$ (una d'elles és $x\approx-0{,}84$ i l'altra, $x\approx2{,}15$).

### Exercici 66

*PAU 2021, setembre, sèrie 1, qüestió 6a* · [1,5 punts]

Considereu la funció $f(x)=\dfrac{x^3}{x-2}$. Estudieu si té punts crítics i, en cas que en tingui, justifiqueu de quin tipus són. Determineu també quins són els intervals de creixement i decreixement de la funció.

??? note "Mostra la solució"

    Domini: $\mathbb{R}\setminus\{2\}$. Derivem:

    $$\begin{aligned}f'(x)&=\frac{3x^2(x-2)-x^3}{(x-2)^2}\\[6pt]&=\frac{2x^3-6x^2}{(x-2)^2}=\frac{2x^2(x-3)}{(x-2)^2}\end{aligned}$$

    Punts crítics: $x=0$ i $x=3$. Els factors $2x^2$ i $(x-2)^2$ no són negatius; el signe de $f'$ és el de $x-3$:

    | Interval | Signe de $f'$ | $f$ |
    |:--|:--|:--|
    | $(-\infty,0)$ | $-$ | $\searrow$ |
    | $(0,2)$ | $-$ | $\searrow$ |
    | $(2,3)$ | $-$ | $\searrow$ |
    | $(3,+\infty)$ | $+$ | $\nearrow$ |

    * En $x=3$, $f'$ passa de negativa a positiva: **mínim relatiu** en $(3,27)$.
    * En $x=0$, $f'$ no canvia de signe: no és un extrem. És un punt crític amb tangent horitzontal on la funció continua decreixent (un punt d'inflexió amb tangent horitzontal).

    **Resposta:** decreixent en $(-\infty,2)\cup(2,3)$ i creixent en $(3,+\infty)$.

### Exercici 67

*PAU 2022, setembre, sèrie 3, qüestió 2* · [2,5 punts]

Considereu la funció $f(x)=\dfrac{9}{x^2+x-2}$.

- **a)** Determineu el domini, les possibles asímptotes, els extrems relatius i els intervals de creixement i decreixement de la funció. [1,25 punts]
- **b)** Calculeu l'equació general de la recta tangent a la funció $f(x)$ en el punt d'abscissa $x=4$. Representeu en un mateix gràfic la funció $f(x)$ i la recta tangent. [1,25 punts]

??? note "Mostra la solució"

    **a)** $x^2+x-2=(x-1)(x+2)$: domini $\mathbb{R}\setminus\{-2,1\}$.

    * **Asímptotes verticals** $x=-2$ i $x=1$: el numerador val $9\ne0$ i el denominador s'anul·la.
    * **Asímptota horitzontal** $y=0$: $\lim\limits_{x\to\pm\infty}\dfrac{9}{x^2+x-2}=0$. No n'hi ha d'obliqües.

    $$f'(x)=\frac{-9\,(2x+1)}{\left(x^2+x-2\right)^2}$$

    El signe és el de $-(2x+1)$, que s'anul·la en $x=-\dfrac12$. Creixent en $(-\infty,-2)\cup\left(-2,-\dfrac12\right)$ i decreixent en $\left(-\dfrac12,1\right)\cup(1,+\infty)$. **Màxim relatiu** en $\left(-\dfrac12,-4\right)$, perquè $f\left(-\frac12\right)=\dfrac{9}{\frac14-\frac12-2}=\dfrac{9}{-9/4}=-4$.

    **b)** $f(4)=\dfrac{9}{18}=\dfrac12$ i $f'(4)=\dfrac{-9\cdot9}{18^2}=-\dfrac14$.

    $$\begin{gathered}y-\frac12=-\frac14\,(x-4)\ \Rightarrow\ 4y-2=-x+4\\[6pt]\Rightarrow\ x+4y-6=0\end{gathered}$$

    <div class="figura" markdown="1">
    ![Gràfica de y = 9/(x² + x − 2), amb asímptotes verticals x = −2 i x = 1 i asímptota horitzontal y = 0; la branca central té un màxim a (−1/2, −4); la recta tangent x + 4y − 6 = 0 toca la branca dreta al punt (4, 1/2)](../../img/derivades/prac_pau_racional.svg)
    </div>

### Exercici 68

*PAU 2024, juny, sèrie 1, qüestió 1* · [2,5 punts]

Considereu la funció $f(x)=2\,\dfrac{\ln x}{x}$, definida per a $x>0$.

- **a)** Estudieu-ne els màxims i els mínims, i les zones de creixement i de decreixement. [1 punt]
- **b)** Aquesta funció té asímptotes? Feu un esbós de la seva gràfica. [1 punt]
- **c)** Calculeu l'equació de la recta tangent a la gràfica de $y=f(x)$ en el punt d'abscissa $x=1$. [0,5 punts]

??? note "Mostra la solució"

    **a)** Per la regla del quocient:

    $$f'(x)=2\cdot\frac{\frac1x\cdot x-\ln x}{x^2}=\frac{2\,(1-\ln x)}{x^2}$$

    $f'(x)=0\ \Leftrightarrow\ \ln x=1\ \Leftrightarrow\ x=e$. Si $0<x<e$, $\ln x<1$ i $f'>0$; si $x>e$, $f'<0$. Creixent en $(0,e)$ i decreixent en $(e,+\infty)$. **Màxim** en $\left(e,\dfrac2e\right)\approx(2{,}72;\;0{,}74)$. No té mínims.

    **b)**

    * **Asímptota vertical** $x=0$: $\lim\limits_{x\to0^+}\dfrac{2\ln x}{x}=\dfrac{-\infty}{0^+}=-\infty$.
    * **Asímptota horitzontal** $y=0$ a $+\infty$: el límit $\lim\limits_{x\to+\infty}\dfrac{2\ln x}{x}$ és del tipus $\dfrac{\infty}{\infty}$. Per L'Hôpital, $\lim\limits_{x\to+\infty}\dfrac{2/x}{1}=0$ (la potència $x$ creix més de pressa que el logaritme).

    La gràfica puja des de $-\infty$, talla l'eix en $(1,0)$, arriba al màxim en $x=e$ i després baixa cap a $0$ sense arribar-hi.

    <div class="figura" markdown="1">
    ![Gràfica de y = 2 ln x / x per a x > 0: surt de −∞ al costat de l'eix OY, talla l'eix OX a x = 1, arriba al màxim (e, 2/e) i després baixa acostant-se a l'eix OX](../../img/derivades/prac_pau_logaritme.svg)
    </div>

    **c)** $f(1)=0$ i $f'(1)=\dfrac{2\,(1-0)}{1}=2$. La tangent és $y=2(x-1)$, és a dir, $y=2x-2$.

### Exercici 69

*PAU 2026, juny, sèrie 5, exercici 3.3* · [1 punt]

L'Alba és una estudiant de batxillerat que ha anat anotant durant tot el curs quantes hores dedicava a la setmana a llegir i quantes a fer esport. Per a cada setmana té apuntat un nombre real $x$ que correspon a la quantitat d'hores de lectura i que oscil·la entre $1$ i $6$, i un nombre real $y$ que correspon a la quantitat d'hores de pràctica esportiva. Ha observat que la relació $y=7-x+\ln(2x-1)$ s'ajusta força bé a les dades que ha anotat.

Calculeu, segons aquest model, quin és el màxim i el mínim d'hores per setmana que l'Alba ha dedicat a practicar esport.

??? note "Mostra la solució"

    La funció $y(x)=7-x+\ln(2x-1)$ és contínua en l'interval tancat $[1,6]$: busquem els punts crítics i comparem amb els extrems.

    $$y'(x)=-1+\frac{2}{2x-1}=0\ \Leftrightarrow\ 2x-1=2\ \Leftrightarrow\ x=\frac32$$

    | $x$ | $y(x)$ |
    |:--|:--|
    | $1$ (extrem de l'interval) | $6$ |
    | $\frac32$ (punt crític) | $\frac{11}{2}+\ln2\approx6{,}19$ |
    | $6$ (extrem de l'interval) | $1+\ln11\approx3{,}40$ |

    **Resposta:** el màxim és d'unes $6{,}19$ hores d'esport setmanals (amb $1{,}5$ hores de lectura) i el mínim, d'unes $3{,}40$ hores (amb $6$ hores de lectura).

### Exercici 70

*PAU 2022, juny, sèrie 5, qüestió 4* · [2,5 punts]

A $\mathbb{R}^2$, considereu els triangles rectangles que tenen els vèrtexs en els punts $O=(0,0)$, $A=(x,0)$ i $B=(0,y)$, amb $x>0$ i $y>0$, i en què la suma dels catets és $10$.

- **a)** Expresseu l'àrea del triangle $AOB$ en funció de $x$. Per a quin valor de $x$ l'àrea del triangle $AOB$ és la més gran possible? Quin valor té aquesta àrea màxima? [1,25 punts]
- **b)** Expresseu la hipotenusa del triangle $AOB$ en funció de $x$. Per a quin valor de $x$ la hipotenusa del triangle $AOB$ és la més petita possible? Quin és aquest valor mínim? [1,25 punts]

??? note "Mostra la solució"

    Els catets són $x$ i $y$, amb $x+y=10$: $\ y=10-x$, i $x\in(0,10)$.

    **a)** $A(x)=\dfrac{x\,(10-x)}{2}=5x-\dfrac{x^2}{2}$. $\ A'(x)=5-x=0\ \Leftrightarrow\ x=5$, i $A''(x)=-1<0$: és un màxim. **Resposta:** $x=5$ (el triangle és isòsceles) i l'àrea màxima és $\dfrac{25}{2}=12{,}5\ \text{u}^2$.

    **b)** $h(x)=\sqrt{x^2+(10-x)^2}=\sqrt{2x^2-20x+100}$.

    $$h'(x)=\frac{4x-20}{2\sqrt{2x^2-20x+100}}=\frac{2x-10}{\sqrt{2x^2-20x+100}}$$

    $h'(x)=0\ \Leftrightarrow\ x=5$; $h'<0$ si $x<5$ i $h'>0$ si $x>5$: és un mínim. **Resposta:** $x=5$ i la hipotenusa mínima és $h(5)=\sqrt{50}=5\sqrt2\approx7{,}07$.

### Exercici 71

*PAU 2024, setembre, sèrie 3, qüestió 5* · [2,5 punts]

Per a cada punt $(x,y)$ de la corba $y=e^{-2x}$, amb $x>0$ i $y>0$, considereu el rectangle amb vèrtexs als punts $(0,0)$, $(x,0)$, $(0,y)$ i $(x,y)$.

- **a)** Comproveu que, d'entre tots aquests rectangles, el que té $x=\dfrac12$ és el d'àrea màxima. Quin és el valor d'aquesta àrea? [1,5 punts]
- **b)** Calculeu l'equació de la recta tangent a la funció $y=e^{-2x}$ en el punt d'abscissa $x=0$, i el seu punt de tall amb l'eix de les abscisses. [1 punt]

??? note "Mostra la solució"

    **a)** L'àrea del rectangle és base per altura: $A(x)=x\,e^{-2x}$, amb $x>0$.

    $$A'(x)=e^{-2x}-2x\,e^{-2x}=(1-2x)\,e^{-2x}$$

    Com que $e^{-2x}>0$, $A'(x)=0\ \Leftrightarrow\ x=\dfrac12$. Si $0<x<\dfrac12$, $A'>0$, i si $x>\dfrac12$, $A'<0$: l'àrea creix i després decreix, de manera que $x=\dfrac12$ dona l'**àrea màxima**:

    $$A\left(\frac12\right)=\frac12\,e^{-1}=\frac{1}{2e}\approx0{,}18\ \text{u}^2$$

    **b)** Sigui $f(x)=e^{-2x}$. $f(0)=1$ i $f'(x)=-2e^{-2x}$, de manera que $f'(0)=-2$. La tangent és $y=1-2x$, que talla l'eix de les abscisses quan $1-2x=0$, és a dir, en el punt $\left(\dfrac12,0\right)$.

### Exercici 72

*PAU 2021, juny, sèrie 2, qüestió 1* · [2,5 punts]

Considereu la paràbola $y=4-x^2$ i un valor $a>0$.

- **a)** Comproveu que l'equació de la recta tangent a la gràfica de la paràbola en el punt d'abscissa $x=a$ és $y=-2ax+a^2+4$ i calculeu els punts de tall d'aquesta recta tangent amb els eixos de coordenades. [1,25 punts]
- **b)** Calculeu el valor de $a>0$ perquè l'àrea del triangle determinat per aquesta recta tangent i els eixos de coordenades sigui mínima. [1,25 punts]

??? note "Mostra la solució"

    **a)** Sigui $f(x)=4-x^2$. Tenim $f(a)=4-a^2$ i $f'(x)=-2x$, de manera que $f'(a)=-2a$:

    $$\begin{gathered}y-\left(4-a^2\right)=-2a\,(x-a)\\[6pt]\Rightarrow\ y=-2ax+2a^2+4-a^2=-2ax+a^2+4\end{gathered}$$

    * Tall amb l'eix $OY$ ($x=0$): $\left(0,\,a^2+4\right)$.
    * Tall amb l'eix $OX$ ($y=0$): $2ax=a^2+4\ \Rightarrow\ \left(\dfrac{a^2+4}{2a},\,0\right)$.

    **b)** El triangle és rectangle, amb els catets sobre els eixos:

    $$\begin{gathered}S(a)=\frac12\cdot\frac{a^2+4}{2a}\cdot\left(a^2+4\right)\\[6pt]=\frac{\left(a^2+4\right)^2}{4a},\qquad a>0\end{gathered}$$

    Derivem pel quocient:

    $$\begin{aligned}S'(a)&=\frac{2\left(a^2+4\right)2a\cdot4a-\left(a^2+4\right)^2\cdot4}{16a^2}\\[6pt]&=\frac{\left(a^2+4\right)\left(3a^2-4\right)}{4a^2}\end{aligned}$$

    $S'(a)=0\ \Leftrightarrow\ 3a^2=4\ \Leftrightarrow\ a=\dfrac{2}{\sqrt3}=\dfrac{2\sqrt3}{3}\approx1{,}15$ (agafem el valor positiu). $S'<0$ a l'esquerra i $S'>0$ a la dreta: és un **mínim**.

    **Resposta:** $a=\dfrac{2\sqrt3}{3}$, i l'àrea mínima és $S=\dfrac{(16/3)^2}{8/\sqrt3}=\dfrac{32\sqrt3}{9}\approx6{,}16\ \text{u}^2$.

### Exercici 73

*PAU 2023, juny, sèrie 5, qüestió 4* · [2,5 punts]

En una carretera principal hi trobem el poble $A$. A $12\ \text{km}$ del poble $A$, hi ha un encreuament $O$ amb una carretera secundària que talla perpendicularment la carretera principal. A $9\ \text{km}$ de l'encreuament, a la carretera secundària, hi trobem el poble $B$. Es vol construir una torre de comunicacions $T$ en un punt de la carretera principal situat entre el poble $A$ i l'encreuament $O$. Aquesta torre ha d'estar connectada amb cadascun dels dos pobles en línia recta per cable. Sabem que instal·lar el cable entre la torre $T$ i el poble $B$ té un preu de $250$ €/km i, en canvi, instal·lar el cable entre la torre $T$ i el poble $A$ té un preu de $125$ €/km. Determineu a quina distància de l'encreuament $O$ a la carretera principal cal situar la torre $T$ perquè el preu del cablejat sigui mínim i quin serà el valor d'aquest preu mínim.

??? note "Mostra la solució"

    Sigui $x$ la distància de $O$ a $T$, amb $x\in[0,12]$. Aleshores $\overline{TA}=12-x$ i, pel teorema de Pitàgores, $\overline{TB}=\sqrt{x^2+81}$. El preu és

    $$P(x)=250\sqrt{x^2+81}+125\,(12-x)$$

    Derivem:

    $$P'(x)=\frac{250x}{\sqrt{x^2+81}}-125$$

    $$\begin{gathered}P'(x)=0\ \Leftrightarrow\ 2x=\sqrt{x^2+81}\ \Leftrightarrow\ 4x^2=x^2+81\\[6pt]x^2=27\ \Rightarrow\ x=3\sqrt3\approx5{,}20\ \text{km}\end{gathered}$$

    Comparem amb els extrems de l'interval:

    | $x$ | $P(x)$ |
    |:--|:--|
    | $0$ | $250\cdot9+125\cdot12=3\,750$ € |
    | $3\sqrt3$ | $1\,500+1\,125\sqrt3\approx3\,448{,}56$ € |
    | $12$ | $250\cdot15=3\,750$ € |

    **Resposta:** cal situar la torre a $3\sqrt3\approx5{,}20\ \text{km}$ de l'encreuament, i el preu mínim és d'uns $3\,448{,}56$ €.

### Exercici 74

*PAU 2026, juny, sèrie 1, exercici 4, opció A* · [2,5 punts]

L'alcalde d'un poble de Catalunya encarrega a l'arquitecte municipal el disseny d'un parc infantil que es construirà en un terreny públic. Per a complir la normativa vigent, en el parc hi ha d'haver dos espais ben delimitats: un per a una boca de reg —el qual, segons l'arquitecte, ha de tenir forma circular—, i un altre per a una caseta on es guardin les eines de manteniment —el qual ha de tenir forma quadrada. Per motius estètics, l'arquitecte vol delimitar cadascun d'aquests dos espais amb una barana de forja. Sabent que les dues baranes mesuren exactament $10\ \text{m}$ de longitud en total, quina mida ha de tenir la barana de cada espai per tal que la suma de les superfícies dels dos espais sigui la més petita possible? Quina és aquesta superfície mínima?

??? note "Mostra la solució"

    Sigui $x$ la longitud de la barana del cercle, amb $x\in[0,10]$; la del quadrat és $10-x$.

    * Cercle: $2\pi r=x\ \Rightarrow\ r=\dfrac{x}{2\pi}$, i l'àrea és $\pi r^2=\dfrac{x^2}{4\pi}$.
    * Quadrat: el costat és $\dfrac{10-x}{4}$, i l'àrea és $\dfrac{(10-x)^2}{16}$.

    $$S(x)=\frac{x^2}{4\pi}+\frac{(10-x)^2}{16}$$

    $$\begin{gathered}S'(x)=\frac{x}{2\pi}-\frac{10-x}{8}=0\ \Leftrightarrow\ 8x=2\pi\,(10-x)\\[6pt]x=\frac{20\pi}{8+2\pi}=\frac{10\pi}{4+\pi}\approx4{,}40\ \text{m}\end{gathered}$$

    $S''(x)=\dfrac{1}{2\pi}+\dfrac18>0$: és un mínim. Com que l'interval és tancat, ho comprovem també amb els extrems: $S(0)=6{,}25\ \text{m}^2$ (només el quadrat) i $S(10)=\dfrac{25}{\pi}\approx7{,}96\ \text{m}^2$ (només el cercle).

    **Resposta:** la barana del cercle ha de fer $\dfrac{10\pi}{4+\pi}\approx4{,}40\ \text{m}$ i la del quadrat, $\dfrac{40}{4+\pi}\approx5{,}60\ \text{m}$. La superfície mínima és $S=\dfrac{25}{4+\pi}\approx3{,}50\ \text{m}^2$.
