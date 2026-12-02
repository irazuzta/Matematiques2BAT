# Funcions

Exercicis 1–6. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

### Exercici 1

Determina el **domini** de les funcions següents:

| | |
|:--|:--|
| **a)** $f(x)=\dfrac{2x-5}{x^2-4x+3}$ | **b)** $g(x)=\sqrt{x^2-9}$ |
| **c)** $h(x)=\ln\left(x^2-5x+6\right)$ | **d)** $k(x)=\dfrac{\sqrt{x+1}}{x-2}$ |

??? note "Mostra la solució"

    **a)** És una funció racional: cal excloure els valors que anul·len el denominador.

    $$\begin{gathered}
    x^2-4x+3=0 \;\Rightarrow\; (x-1)(x-3)=0\\[5pt]
    \Rightarrow\; x=1,\ x=3
    \end{gathered}$$

    **Resposta:** $\operatorname{Dom}(f)=\mathbb{R}\setminus\{1,\,3\}$.

    **b)** L'arrel quadrada demana que el radicand no sigui negatiu: $x^2-9\geq0$. Els zeros del radicand són $x=\pm3$ i, com que és una paràbola oberta cap amunt, és positiu fora de l'interval $(-3,3)$.

    **Resposta:** $\operatorname{Dom}(g)=(-\infty,-3]\cup[3,+\infty)$.

    **c)** El logaritme demana que l'argument sigui **estrictament** positiu: $x^2-5x+6>0$. Els zeros són $x=2$ i $x=3$, i la paràbola és positiva fora de $[2,3]$.

    **Resposta:** $\operatorname{Dom}(h)=(-\infty,2)\cup(3,+\infty)$.

    **d)** Hi ha dues condicions: el radicand del numerador, $x+1\geq0 \Rightarrow x\geq-1$, i el denominador diferent de zero, $x\neq2$.

    **Resposta:** $\operatorname{Dom}(k)=[-1,2)\cup(2,+\infty)$.

### Exercici 2

Troba el **vèrtex** i els **punts de tall amb els eixos** de les paràboles següents i fes-ne un esbós de la gràfica:

- **a)** $f(x)=x^2-6x+5$
- **b)** $g(x)=-2x^2+4x+6$

??? note "Mostra la solució"

    **a)** Com que $a=1>0$, la paràbola és oberta cap amunt.

    * Vèrtex: $x_v=-\dfrac{b}{2a}=\dfrac{6}{2}=3$ i $f(3)=9-18+5=-4$. Per tant, $V(3,-4)$.
    * Tall amb l'eix $X$: $x^2-6x+5=0 \Rightarrow x=1$ i $x=5$. Punts $(1,0)$ i $(5,0)$.
    * Tall amb l'eix $Y$: $f(0)=5$. Punt $(0,5)$.

    <div class="figura" markdown="1">
    ![Paràbola y = x² − 6x + 5 amb vèrtex (3, −4), talls amb l'eix X en 1 i 5 i tall amb l'eix Y en 5](../../img/limits-continuitat/prac_parabola_a.svg)
    </div>

    **b)** Com que $a=-2<0$, la paràbola és oberta cap avall.

    * Vèrtex: $x_v=-\dfrac{4}{2\cdot(-2)}=1$ i $g(1)=-2+4+6=8$. Per tant, $V(1,8)$.
    * Tall amb l'eix $X$: $-2x^2+4x+6=0 \Rightarrow x^2-2x-3=0 \Rightarrow x=-1$ i $x=3$. Punts $(-1,0)$ i $(3,0)$.
    * Tall amb l'eix $Y$: $g(0)=6$. Punt $(0,6)$.

    <div class="figura" markdown="1">
    ![Paràbola y = −2x² + 4x + 6 amb vèrtex (1, 8), talls amb l'eix X en −1 i 3 i tall amb l'eix Y en 6](../../img/limits-continuitat/prac_parabola_b.svg)
    </div>

    Fixa't que el vèrtex sempre és al punt mig dels dos talls amb l'eix $X$: $3=\dfrac{1+5}{2}$ i $1=\dfrac{-1+3}{2}$.

### Exercici 3

Troba l'equació explícita de la **recta** que passa pels punts $A(-1,3)$ i $B(2,-3)$, i calcula'n els **punts d'intersecció** amb la paràbola $y=x^2-3$.

??? note "Mostra la solució"

    **Recta.** El pendent és

    $$m=\frac{-3-3}{2-(-1)}=\frac{-6}{3}=-2.$$

    Amb el punt $A$: $y-3=-2(x+1) \Rightarrow y=-2x+1$.

    **Intersecció.** Igualem les dues expressions de $y$:

    $$\begin{gathered}
    x^2-3=-2x+1 \;\Rightarrow\; x^2+2x-4=0\\[5pt]
    \Rightarrow\; x=\frac{-2\pm\sqrt{20}}{2}=-1\pm\sqrt5.
    \end{gathered}$$

    Substituïm a la recta per trobar les ordenades: $y=-2\left(-1\pm\sqrt5\right)+1=3\mp2\sqrt5$.

    <div class="figura" markdown="1">
    ![La recta y = −2x + 1 talla la paràbola y = x² − 3 en dos punts](../../img/limits-continuitat/prac_recta_parabola.svg)
    </div>

    **Resposta:** la recta és $y=-2x+1$ i talla la paràbola en $\left(-1+\sqrt5,\ 3-2\sqrt5\right)\approx(1{,}24;\ -1{,}47)$ i en $\left(-1-\sqrt5,\ 3+2\sqrt5\right)\approx(-3{,}24;\ 7{,}47)$.

### Exercici 4

Representa gràficament les funcions **exponencials** i **logarítmiques** següents i indica'n el domini, el recorregut, el creixement i les asímptotes:

| | |
|:--|:--|
| **a)** $f(x)=e^x$ | **b)** $g(x)=\left(\dfrac12\right)^x$ |
| **c)** $h(x)=\log x$ | **d)** $k(x)=\log_{0{,}5}x$ |

??? note "Mostra la solució"

    **a) i b)** Les dues exponencials tenen domini $\mathbb{R}$, recorregut $(0,+\infty)$, passen pel punt $(0,1)$ i tenen l'asímptota horitzontal $y=0$.

    * $e^x$ té base $e\approx2{,}72>1$: és **creixent**, i l'asímptota $y=0$ és cap a $-\infty$.
    * $\left(\dfrac12\right)^x$ té base entre $0$ i $1$: és **decreixent**, i l'asímptota $y=0$ és cap a $+\infty$.

    <div class="figura" markdown="1">
    ![Gràfiques de y = e^x, creixent, i y = (1/2)^x, decreixent, que es tallen en el punt (0, 1)](../../img/limits-continuitat/prac_exponencials.svg)
    </div>

    **c) i d)** Els dos logaritmes tenen domini $(0,+\infty)$, recorregut $\mathbb{R}$, passen pel punt $(1,0)$ i tenen l'asímptota vertical $x=0$.

    * $\log x$ (base $10>1$) és **creixent**: quan $x$ s'acosta a $0$, els valors baixen cap a $-\infty$.
    * $\log_{0{,}5}x$ (base entre $0$ i $1$) és **decreixent**: quan $x$ s'acosta a $0$, els valors pugen cap a $+\infty$.

    <div class="figura" markdown="1">
    ![Gràfiques de y = log x, creixent, i y = log en base 0,5 de x, decreixent, que es tallen en el punt (1, 0)](../../img/limits-continuitat/prac_logaritmes.svg)
    </div>

    En tots els casos, el que decideix el creixement és si la base és més gran o més petita que $1$.

### Exercici 5

Determina el domini de les funcions **definides a trossos** següents i representa-les gràficament:

$$\begin{gathered}
\text{a) } f(x)=\begin{cases} 2x+1 & \text{si } x\leq1\\ x^2-4 & \text{si } x>1\end{cases}\\[6pt]
\text{b) } g(x)=\begin{cases} \dfrac1x & \text{si } x<0\\[4pt] \sqrt{x} & \text{si } x\geq0\end{cases}
\end{gathered}$$

??? note "Mostra la solució"

    **a)** Les dues expressions són polinòmiques, i per tant estan definides allà on s'apliquen.

    * Per a $x\leq1$, la recta $y=2x+1$ acaba en el punt $(1,3)$, que **pertany** a la gràfica.
    * Per a $x>1$, la paràbola $y=x^2-4$ comença en el punt $(1,-3)$, que **no hi pertany** (el dibuixem buit).

    **Resposta:** $\operatorname{Dom}(f)=\mathbb{R}$. La gràfica fa un salt en $x=1$.

    <div class="figura" markdown="1">
    ![Funció a trossos: una recta fins al punt (1, 3), tancat, i una paràbola a partir del punt (1, −3), obert](../../img/limits-continuitat/prac_trossos_a.svg)
    </div>

    **b)** Mirem cada tros en el seu interval.

    * Per a $x<0$, $\dfrac1x$ està definida perquè el denominador no s'anul·la (el $0$ no és a l'interval). És una branca d'hipèrbola.
    * Per a $x\geq0$, $\sqrt x$ està definida. Comença en el punt $(0,0)$.

    **Resposta:** $\operatorname{Dom}(g)=\mathbb{R}$. A l'esquerra de $0$ la gràfica baixa cap a $-\infty$, i a la dreta comença en l'origen.

    <div class="figura" markdown="1">
    ![Funció a trossos: branca d'hipèrbola 1/x per a x negatiu i arrel quadrada a partir de l'origen](../../img/limits-continuitat/prac_trossos_b.svg)
    </div>

### Exercici 6

Donades les funcions $f(x)=\dfrac{1}{x-1}$ i $g(x)=\sqrt x$:

- **a)** Calcula l'expressió de $(g\circ f)(x)$ i el seu domini.
- **b)** Calcula l'expressió de $(f\circ g)(x)$ i el seu domini.

??? note "Mostra la solució"

    **a)** Primer s'aplica $f$ i després $g$:

    $$(g\circ f)(x)=g\big(f(x)\big)=\sqrt{\frac{1}{x-1}}.$$

    Cal que $x\neq1$ (per a $f$) i que $\dfrac{1}{x-1}\geq0$ (per a l'arrel). Com que el numerador és positiu, la fracció és positiva quan $x-1>0$.

    **Resposta:** $(g\circ f)(x)=\sqrt{\dfrac{1}{x-1}}$, amb $\operatorname{Dom}(g\circ f)=(1,+\infty)$.

    **b)** Ara primer s'aplica $g$ i després $f$:

    $$(f\circ g)(x)=f\big(g(x)\big)=\frac{1}{\sqrt x-1}.$$

    Cal que $x\geq0$ (per a l'arrel) i que $\sqrt x-1\neq0$, és a dir, $x\neq1$.

    **Resposta:** $(f\circ g)(x)=\dfrac{1}{\sqrt x-1}$, amb $\operatorname{Dom}(f\circ g)=[0,1)\cup(1,+\infty)$.

    Les dues composicions són funcions diferents i amb dominis diferents: la composició **no és commutativa**.
