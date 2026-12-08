# Exercicis inspirats en les PAU

Exercicis 40–55. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Són **apartats sencers** o **exercicis sencers** de les PAU de Matemàtiques II de Catalunya, amb la convocatòria i la puntuació originals. Els apartats que no hi són corresponen a altres temes. A les PAU, cada resposta s'ha de **justificar**: explica sempre què fas i per què.

### Exercici 40

*PAU 2021, juny, sèrie 2, qüestió 4c* · [1 punt]

Sigui la funció $f(x)=\dfrac{\ln(x)}{x}$ definida en el domini $x>0$, en què $\ln$ és el logaritme neperià. Calculeu l'àrea de la regió delimitada per la corba $y=f(x)$ i les rectes $x=1$ i $x=e$. Feu un dibuix aproximat de la gràfica de la funció en el domini $0<x<5$, en què quedi representada l'àrea que heu calculat.

??? note "Mostra la solució"

    **Signe.** En $[1,e]$ tenim $\ln x\geq0$ i $x>0$, i per tant $f(x)\geq0$: l'àrea és la integral, i la regió queda tancada per sota per l'eix $OX$.

    **Primitiva.** És quasi immediata de tipus potencial amb $u=\ln x$, $u'=\dfrac1x$:

    $$A=\int_1^e\ln x\cdot\frac1x\,dx=\left[\frac{(\ln x)^2}{2}\right]_1^e=\frac12-0=\frac12\ \text{u}^2$$

    **Dibuix.** $f$ talla l'eix en $x=1$, té l'asímptota vertical $x=0$ ($f\to-\infty$) i l'asímptota horitzontal $y=0$ ($f\to0$ quan $x\to+\infty$). La derivada $f'(x)=\dfrac{1-\ln x}{x^2}$ s'anul·la en $x=e$, on hi ha un màxim, $\left(e,\dfrac1e\right)\approx(2{,}72;\ 0{,}37)$.

    <div class="figura" markdown="1">
    ![Gràfica de ln x partit per x entre 0 i 5 amb l'àrea entre x igual a 1 i x igual a e ombrejada](../../img/integrals/pau_lnx_x.svg)
    </div>

### Exercici 41

*PAU 2021, juny, sèrie 5, qüestió 2b* · [1,25 punts]

Siguin les funcions $f(x)=x^3-9x$ i $g(x)=7x$. Calculeu l'àrea de la regió del semiplà $x\geq0$ compresa entre les gràfiques de $f(x)$ i $g(x)$.

??? note "Mostra la solució"

    **Punts de tall:** $x^3-9x=7x\ \Leftrightarrow\ x^3-16x=0\ \Leftrightarrow\ x\left(x^2-16\right)=0$, és a dir, $x=0$ i $x=\pm4$. Al semiplà $x\geq0$, la regió va de $x=0$ a $x=4$.

    **Quina és la de dalt:** a $x=1$, $g(1)=7>f(1)=-8$. Per tant:

    $$\begin{aligned}A&=\int_0^4\big(7x-\left(x^3-9x\right)\big)dx=\int_0^4\left(16x-x^3\right)dx\\[6pt]&=\left[8x^2-\frac{x^4}{4}\right]_0^4=128-64=64\ \text{u}^2\end{aligned}$$

### Exercici 42

*PAU 2022, juny, sèrie 2, qüestions 1a i 1c* · [0,75 punts + 1 punt]

Sigui $f'(x)=3x^2-12x$ la derivada d'una funció $f(x)$.

- **a)** Si sabem que $f(x)$ talla l'eix de les abscisses en $x=1$, calculeu l'expressió de la funció $f(x)$. [0,75 punts]
- **c)** Sabem que l'àrea del recinte limitat per la corba $y=f''(x)$, l'eix de les abscisses i les rectes $x=0$ i $x=a$, amb $a>2$, és $15\ \text{u}^2$. Calculeu el valor de $a$. [1 punt]

??? note "Mostra la solució"

    **a)** $f(x)=\displaystyle\int\left(3x^2-12x\right)dx=x^3-6x^2+C$. Talla l'eix en $x=1$, és a dir, $f(1)=0$:

    $$\begin{gathered}1-6+C=0\ \Rightarrow\ C=5\\[6pt]\Rightarrow\ f(x)=x^3-6x^2+5\end{gathered}$$

    **c)** $f''(x)=6x-12$, que s'anul·la en $x=2$: és negativa en $(0,2)$ i positiva en $(2,a)$. Cal separar els dos trossos:

    $$\begin{aligned}\int_0^2(6x-12)\,dx&=\Big[3x^2-12x\Big]_0^2=-12\\[6pt]&\Rightarrow\ \text{àrea }12\end{aligned}$$

    $$\begin{aligned}\int_2^a(6x-12)\,dx&=\Big[3x^2-12x\Big]_2^a\\[6pt]&=3a^2-12a+12=3(a-2)^2\end{aligned}$$

    Imposem que l'àrea total sigui $15$:

    $$\begin{gathered}12+3(a-2)^2=15\ \Rightarrow\ (a-2)^2=1\\[6pt]\Rightarrow\ a=3\ \text{o}\ a=1\end{gathered}$$

    Com que $a>2$, **$a=3$**.

### Exercici 43

*PAU 2022, juny, sèrie 2, qüestió 4b* · [1,5 punts]

Comproveu que la funció $f(x)=-x^3+6x^2-16$ té una arrel a $x=2$ i que és estrictament creixent a l'interval $(0,4)$. Utilitzeu aquesta informació per a calcular l'àrea determinada per la funció $f(x)$, l'eix de les abscisses i les rectes $x=0$ i $x=4$.

??? note "Mostra la solució"

    **Arrel:** $f(2)=-8+24-16=0$.

    **Creixement:** $f'(x)=-3x^2+12x=-3x(x-4)$, que és positiva en $(0,4)$. Per tant $f$ és estrictament creixent en $(0,4)$.

    **Signe:** com que $f$ creix i s'anul·la en $x=2$, és **negativa** en $(0,2)$ i **positiva** en $(2,4)$, i no té cap altra arrel a l'interval. Amb la primitiva $F(x)=-\dfrac{x^4}{4}+2x^3-16x$:

    $$\begin{gathered}\int_0^2f(x)\,dx=F(2)-F(0)=-20\\[6pt]\int_2^4f(x)\,dx=F(4)-F(2)=0-(-20)=20\end{gathered}$$

    $$A=|-20|+20=40\ \text{u}^2$$

    Fixa't que $\displaystyle\int_0^4f(x)\,dx=0$: sense separar els trossos, el resultat seria erroni.

### Exercici 44

*PAU 2022, juny, sèrie 5, qüestió 2* · [2,5 punts]

Considereu la funció $f(x)=x^3$ i sigui $a$ un nombre real estrictament positiu.

- **a)** Calculeu l'equació de la recta $t$ tangent a la gràfica de la funció $f$ en el punt d'abscissa $x=a$. Trobeu el punt de tall de la recta $t$ amb l'eix de les abscisses (en funció de $a$). [1,25 punts]
- **b)** Feu un esbós de la gràfica de la funció $f$ i la recta $t$. Calculeu el valor de $a$ perquè l'àrea en el primer quadrant limitada per la funció $f$, la recta $t$ i l'eix de les abscisses sigui $108\ \text{u}^2$. [1,25 punts]

??? note "Mostra la solució"

    **a)** $f(a)=a^3$ i $f'(x)=3x^2$, és a dir, $f'(a)=3a^2$:

    $$t:\ y-a^3=3a^2(x-a)\ \Rightarrow\ y=3a^2x-2a^3$$

    Tall amb l'eix: $3a^2x-2a^3=0\ \Rightarrow\ x=\dfrac{2a}{3}$. El punt és $\left(\dfrac{2a}{3},\,0\right)$.

    **b)** La corba queda per sobre de la tangent (és còncava $\smile$ per a $x>0$). La regió és la de sota de la corba entre $0$ i $a$, **menys** el triangle de sota de la tangent, amb vèrtexs $\left(\frac{2a}{3},0\right)$, $(a,0)$ i $\left(a,a^3\right)$:

    <div class="figura" markdown="1">
    ![Corba y igual a x al cub, tangent t en x igual a a i regió ombrejada entre la corba, la tangent i l'eix](../../img/integrals/pau_cub_tangent.svg)
    </div>

    $$\begin{aligned}A&=\int_0^ax^3\,dx-\frac12\cdot\left(a-\frac{2a}{3}\right)\cdot a^3=\frac{a^4}{4}-\frac{a^4}{6}\\[6pt]&=\frac{a^4}{12}\end{aligned}$$

    $$\frac{a^4}{12}=108\ \Rightarrow\ a^4=1\,296\ \Rightarrow\ a=6\quad(a>0)$$

### Exercici 45

*PAU 2022, setembre, sèrie 3, qüestió 4b* · [1,25 punts]

Calculeu la funció $g(x)$ que satisfà $g'(x)=\dfrac{x^3}{9x^4+1}$ i que passa pel punt $(0,-1)$.

??? note "Mostra la solució"

    És una integral logarítmica: amb $u=9x^4+1$, $u'=36x^3$.

    $$g(x)=\frac{1}{36}\int\frac{36x^3}{9x^4+1}\,dx=\frac{1}{36}\ln\left(9x^4+1\right)+C$$

    No cal el valor absolut perquè $9x^4+1>0$. Imposem $g(0)=-1$: $\dfrac{1}{36}\ln1+C=-1$, és a dir, $C=-1$.

    $$g(x)=\frac{1}{36}\ln\left(9x^4+1\right)-1$$

### Exercici 46

*PAU 2023, juny, sèrie 1, qüestió 3* · [2,5 punts]

Sigui $f'(x)=\begin{cases}x-1 & \text{si } x\leq2\\[4pt] \dfrac{1}{x-1} & \text{si } x>2\end{cases}$ la funció derivada d'una funció derivable $f(x)$ que passa pel punt $A=(0,3)$.

- **a)** Calculeu la funció $f(x)$. [1,5 punts]
- **b)** Calculeu l'equació de la recta tangent a la funció $f'(x)$ en el punt d'abscissa $x=3$. [1 punt]

??? note "Mostra la solució"

    **a)** Integrem cada tros amb una constant diferent:

    $$f(x)=\begin{cases}\dfrac{x^2}{2}-x+C_1 & \text{si } x\leq2\\[6pt] \ln(x-1)+C_2 & \text{si } x>2\end{cases}$$

    (Per a $x>2$, $x-1>0$ i no cal valor absolut.)

    * **Punt $A$:** $f(0)=C_1=3$.
    * **Continuïtat en $x=2$** ($f$ és derivable, i per tant contínua): per l'esquerra $f(2)=2-2+3=3$; per la dreta, $\ln1+C_2=C_2$. Per tant $C_2=3$.

    $$f(x)=\begin{cases}\dfrac{x^2}{2}-x+3 & \text{si } x\leq2\\[6pt] \ln(x-1)+3 & \text{si } x>2\end{cases}$$

    **b)** Ara la funció és $f'$. Per a $x>2$: $f'(x)=\dfrac{1}{x-1}$, i la seva derivada és $f''(x)=-\dfrac{1}{(x-1)^2}$.

    $$f'(3)=\frac12,\qquad f''(3)=-\frac14$$

    $$y-\frac12=-\frac14(x-3)\ \Rightarrow\ y=-\frac x4+\frac54$$

### Exercici 47

*PAU 2023, juny, sèrie 5, qüestió 1a* · [1,25 punts]

Considereu les funcions $f(x)=-x^2+x+6$ i $g(x)=-9x+3x^2$. Calculeu l'àrea de la regió delimitada per les dues funcions.

??? note "Mostra la solució"

    **Punts de tall:**

    $$\begin{gathered}-x^2+x+6=3x^2-9x\ \Leftrightarrow\ 4x^2-10x-6=0\\[6pt]\Leftrightarrow\ 2x^2-5x-3=0\\[6pt]\Leftrightarrow\ x=3\ \text{o}\ x=-\frac12\end{gathered}$$

    Entre els talls, $f$ és la de dalt ($f(0)=6>g(0)=0$) i $f-g=-4x^2+10x+6$:

    $$\begin{aligned}A&=\int_{-1/2}^3\left(-4x^2+10x+6\right)dx\\[6pt]&=\left[-\frac{4x^3}{3}+5x^2+6x\right]_{-1/2}^3\\[6pt]&=27-\left(-\frac{19}{12}\right)=\frac{343}{12}\approx28{,}58\ \text{u}^2\end{aligned}$$

### Exercici 48

*PAU 2023, setembre, sèrie 2, qüestió 4b* · [1,25 punts]

Sigui la funció $f(x)$ definida per $f(x)=-3x+e^{2x^3-1}$. Sigui la funció $h(x)=-3x^2+e^{2x^3-1}$. Calculeu l'àrea de la regió compresa entre les gràfiques de les funcions $f(x)$ i $h(x)$.

??? note "Mostra la solució"

    L'exponencial és la mateixa a les dues funcions i **desapareix en restar**:

    $$f(x)-h(x)=3x^2-3x=3x(x-1)$$

    Les gràfiques es tallen en $x=0$ i $x=1$, i entre aquests valors $f-h<0$ (per exemple, en $x=\frac12$ val $-\frac34$): $h$ és la de dalt.

    $$\begin{aligned}A&=\int_0^1\left(3x-3x^2\right)dx=\left[\frac{3x^2}{2}-x^3\right]_0^1=\frac32-1\\[6pt]&=\frac12\ \text{u}^2\end{aligned}$$

### Exercici 49

*PAU 2024, juny, sèrie 1, qüestió 3* · [2,5 punts]

En Joan troba entre els papers del seu avi un esbós com el de la figura adjunta, on es descriu un terreny de regadiu que ha deixat en herència al seu pare.

<div class="figura" markdown="1">
![Corba que passa per (0,5), P i Q, recta horitzontal y igual a 5 i regió ombrejada entre la corba i el segment PR](../../img/integrals/pau_terreny.svg)
</div>

La corba de la gràfica és $y=f(x)$, amb $f(x)=-x^3+7x^2-6x+5$.

- **a)** A partir de l'expressió de $f(x)$, calculeu les coordenades dels punts $P$, $Q$ i $R$ indicats a la figura. Calculeu també l'equació de la recta $PR$. [1,25 punts]
- **b)** Calculeu la superfície del terreny. [1,25 punts]

??? note "Mostra la solució"

    **a)** Les abscisses del punt $(0,5)$, de $P$ i de $Q$ són les solucions de $f(x)=5$:

    $$\begin{aligned}-x^3+7x^2-6x&=0\ \Leftrightarrow\ x\left(-x^2+7x-6\right)=0\\[6pt]&\Leftrightarrow\ x=0,\ x=1\ \text{o}\ x=6\end{aligned}$$

    Per tant $P=(1,5)$, $Q=(6,5)$ i, com que $R$ és a l'eix sota $Q$, $R=(6,0)$.

    La recta $PR$ té pendent $m=\dfrac{0-5}{6-1}=-1$ i passa per $R$: $\ y=-x+6$.

    **b)** El terreny és la regió entre la corba (a dalt) i la recta $PR$ (a sota), de $x=1$ a $x=6$:

    $$\begin{aligned}A&=\int_1^6\big(f(x)-(-x+6)\big)dx\\[6pt]&=\int_1^6\left(-x^3+7x^2-5x-1\right)dx\\[6pt]&=\left[-\frac{x^4}{4}+\frac{7x^3}{3}-\frac{5x^2}{2}-x\right]_1^6\\[6pt]&=84-\left(-\frac{17}{12}\right)\\[6pt]&=\frac{1\,025}{12}\approx85{,}42\ \text{u}^2\end{aligned}$$

### Exercici 50

*PAU 2024, juny, sèrie 5, qüestions 3b i 3c* · [0,5 punts + 1 punt]

Considereu les paràboles $y=f_a(x)$, amb $f_a(x)=ax^2+2x+5-a$, on $a$ és un paràmetre real.

- **b)** Calculeu els punts de tall de les paràboles $y=f_1(x)$ i $y=f_3(x)$. [0,5 punts]
- **c)** Calculeu l'àrea de la regió situada entre les dues paràboles $y=f_1(x)$ i $y=f_3(x)$. [1 punt]

??? note "Mostra la solució"

    **b)** $f_1(x)=x^2+2x+4$ i $f_3(x)=3x^2+2x+2$. Igualem:

    $$\begin{gathered}x^2+2x+4=3x^2+2x+2\\[6pt]\Leftrightarrow\ 2x^2=2\ \Leftrightarrow\ x=\pm1\end{gathered}$$

    Els punts de tall són $(-1,3)$ i $(1,7)$.

    **c)** Entre $-1$ i $1$, $f_1-f_3=2-2x^2\geq0$:

    $$\begin{aligned}A&=\int_{-1}^1\left(2-2x^2\right)dx=\left[2x-\frac{2x^3}{3}\right]_{-1}^1\\[6pt]&=\frac43-\left(-\frac43\right)=\frac83\ \text{u}^2\end{aligned}$$

### Exercici 51

*PAU 2024, setembre, sèrie 3, qüestió 3* · [2,5 punts]

La classe de l'Èlia ha dissenyat el logotip següent per a pintar-lo a la paret de l'institut:

<div class="figura" markdown="1">
![Logotip format per dues corbes, amb una zona puntejada entre les corbes i una zona ratllada a sota](../../img/integrals/pau_logotip.svg)
</div>

La corba que passa pel punt $A$ és $y=f(x)$, amb $f(x)=x^3-4x^2+4x$, i la que passa pels punts $B$, $C=(3,3)$ i $D$ és $y=g(x)$, amb $g(x)=-\left(\dfrac{x-1}{2}\right)^2+4$.

- **a)** Calculeu les coordenades dels punts $A$, $B$ i $D$. [0,75 punts]
- **b)** Calculeu l'àrea de la zona puntejada. [1,25 punts]
- **c)** Els alumnes volen pintar la part puntejada de color blau i la part ratllada de color vermell. Sabent que l'àrea total del logotip és $\dfrac{175}{12}\ \text{m}^2$, de quin color necessitaran més pintura? [0,5 punts]

??? note "Mostra la solució"

    **a)** $A$ és el tall de $f$ amb l'eix diferent de l'origen: $x^3-4x^2+4x=x(x-2)^2=0$, i per tant $A=(2,0)$.

    $B$ és el tall de $g$ amb l'eix $OY$: $g(0)=-\dfrac14+4=\dfrac{15}{4}$, i $B=\left(0,\dfrac{15}{4}\right)$.

    $D$ és el tall de $g$ amb l'eix $OX$ a la dreta: $\left(\dfrac{x-1}{2}\right)^2=4\ \Rightarrow\ x-1=\pm4$, i com que $x>0$, $D=(5,0)$.

    **b)** La zona puntejada és entre $g$ (a dalt) i $f$ (a sota), de $x=0$ a $x=3$, on les corbes es tallen en $C$:

    $$\begin{aligned}\int_0^3g(x)\,dx&=\left[4x-\frac{(x-1)^3}{12}\right]_0^3\\[6pt]&=\left(12-\frac{8}{12}\right)-\frac{1}{12}=\frac{45}{4}\end{aligned}$$

    $$\begin{aligned}\int_0^3f(x)\,dx&=\left[\frac{x^4}{4}-\frac{4x^3}{3}+2x^2\right]_0^3\\[6pt]&=\frac{81}{4}-36+18=\frac94\end{aligned}$$

    $$A_{\text{puntejada}}=\frac{45}{4}-\frac94=9\ \text{m}^2$$

    **c)** La part ratllada és la resta del logotip:

    $$A_{\text{ratllada}}=\frac{175}{12}-9=\frac{67}{12}\approx5{,}58\ \text{m}^2<9\ \text{m}^2$$

    Necessitaran **més pintura blava**.

### Exercici 52

*PAU 2025, juny, sèrie 4, exercici 3c* · [1 punt]

En un servidor de correu electrònic determinat, la probabilitat de rebre com a mínim dos correus en menys de $t$ minuts ve donada per la funció $F(t)=\displaystyle\int_0^tAe^{-0{,}5x}\,dx$, on $A$ és una constant real. Sabent que la probabilitat de rebre com a mínim dos correus en menys de dos minuts és $1-e^{-1}$, trobeu el valor de $A$.

??? note "Mostra la solució"

    Una primitiva de $Ae^{-0{,}5x}$ és $\dfrac{A\,e^{-0{,}5x}}{-0{,}5}=-2A\,e^{-0{,}5x}$. Per tant:

    $$\begin{aligned}F(2)&=\Big[-2A\,e^{-0{,}5x}\Big]_0^2=-2A\,e^{-1}+2A\\[6pt]&=2A\left(1-e^{-1}\right)\end{aligned}$$

    Imposem $F(2)=1-e^{-1}$:

    $$2A\left(1-e^{-1}\right)=1-e^{-1}\ \Rightarrow\ A=\frac12$$

### Exercici 53

*PAU 2026, juny, sèrie 1, exercici 1.2* · [1 punt]

Considereu la funció definida a trossos següent:

$$f(x)=\begin{cases}5e^{2x} & x\leq0\\ (x+m)^2+1 & 0<x<2\\ 1 & 2\leq x\end{cases}$$

on $m$ és un paràmetre real. Feu un esbós de la gràfica de $y=f(x)$ per al cas $m=-2$, i calculeu l'àrea delimitada per aquesta gràfica, l'eix $OX$ i les rectes $x=-1$ i $x=3$.

??? note "Mostra la solució"

    Per a $m=-2$, el tram del mig és la paràbola $(x-2)^2+1$, de vèrtex $(2,1)$: és la paràbola $y=x^2$ desplaçada $2$ unitats a la dreta i $1$ amunt. Els trams enllacen en $(0,5)$ i en $(2,1)$.

    <div class="figura" markdown="1">
    ![Gràfica de la funció a trossos per a m igual a menys 2, amb l'àrea entre x igual a menys 1 i x igual a 3 ombrejada](../../img/integrals/pau_trossos.svg)
    </div>

    La funció és positiva a tot el domini, i l'àrea és la suma de les integrals dels tres trams:

    $$\begin{aligned}A&=\int_{-1}^05e^{2x}\,dx+\int_0^2\left((x-2)^2+1\right)dx\\[6pt]&\quad+\int_2^31\,dx\\[6pt]&=\left[\frac52e^{2x}\right]_{-1}^0+\left[\frac{(x-2)^3}{3}+x\right]_0^2+\Big[x\Big]_2^3\\[6pt]&=\left(\frac52-\frac{5}{2e^2}\right)+\left(2+\frac83\right)+1\\[6pt]&\approx7{,}83\ \text{u}^2\end{aligned}$$

### Exercici 54

*PAU 2026, juny, sèrie 5, exercicis 1.1 i 1.2* · [0,75 punts + 1 punt]

Considereu la paràbola $y=f(x)$, amb $f(x)=-x^2+5x$, i la hipèrbola $y=g(x)$, amb $g(x)=8-\dfrac{8}{x+1}$.

- **1.1.** En quants punts es tallen les gràfiques d'aquestes dues funcions? Calculeu-los tots. [0,75 punts]
- **1.2.** Calculeu l'àrea de la regió situada entre les dues corbes des de $x=1$ fins a $x=3$. [1 punt]

??? note "Mostra la solució"

    **1.1.** Igualem i multipliquem per $x+1$ (amb $x\neq-1$):

    $$\begin{gathered}\left(-x^2+5x\right)(x+1)=8(x+1)-8\\[6pt]\Leftrightarrow\ -x^3+4x^2-3x=0\\[6pt]\Leftrightarrow\ -x(x-1)(x-3)=0\end{gathered}$$

    Es tallen en **tres punts**: $(0,0)$, $(1,4)$ i $(3,6)$.

    **1.2.** Entre $x=1$ i $x=3$ no hi ha cap altre tall, i $f$ és la de dalt ($f(2)=6>g(2)=\frac{16}{3}$):

    $$\begin{aligned}A&=\int_1^3\left(-x^2+5x-8+\frac{8}{x+1}\right)dx\\[6pt]&=\left[-\frac{x^3}{3}+\frac{5x^2}{2}-8x+8\ln(x+1)\right]_1^3\\[6pt]&=\left(-\frac{21}{2}+8\ln4\right)-\left(-\frac{35}{6}+8\ln2\right)\\[6pt]&=8\ln2-\frac{14}{3}\approx0{,}88\ \text{u}^2\end{aligned}$$

### Exercici 55

*PAU 2026, setembre, sèrie 2, exercici 3.3* · [1 punt]

Es vol construir un parc eòlic al Solsonès format per 10 aerogeneradors. L'empresa que els construirà està dissenyant les pales segons l'esquema següent, on $x$ i $f(x)$ estan mesurats en metres (el dibuix no està a escala):

<div class="figura" markdown="1">
![Corbes f de x igual a 2 x al cub i g de x igual a 8 x, amb les dues regions tancades entre elles ombrejades](../../img/integrals/pau_pales.svg)
</div>

Calculeu l'àrea de les pales d'un d'aquests aerogeneradors (part ombrejada al gràfic).

??? note "Mostra la solució"

    **Punts de tall:** $2x^3=8x\ \Leftrightarrow\ 2x\left(x^2-4\right)=0\ \Leftrightarrow\ x=-2,\ 0,\ 2$. Hi ha dues regions:

    * En $(-2,0)$, $2x^3>8x$ (a $x=-1$: $-2>-8$): la cúbica és la de dalt.
    * En $(0,2)$, $8x>2x^3$ (a $x=1$: $8>2$): la recta és la de dalt.

    $$\begin{aligned}A&=\int_{-2}^0\left(2x^3-8x\right)dx+\int_0^2\left(8x-2x^3\right)dx\\[6pt]&=\left[\frac{x^4}{2}-4x^2\right]_{-2}^0+\left[4x^2-\frac{x^4}{2}\right]_0^2\\[6pt]&=8+8=16\ \text{m}^2\end{aligned}$$

    Les dues regions són iguals perquè les dues funcions són senars (simetria respecte de l'origen).
