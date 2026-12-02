# Problemes

Exercicis 54–57. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> En un problema en context, cada resultat s'ha d'**interpretar**: un límit a $+\infty$ descriu què passa a llarg termini, i el teorema de Bolzano assegura que una magnitud contínua passa per un valor concret.

### Exercici 54

Una impremta calcula el cost total, en euros, d'imprimir $x$ exemplars d'un llibre amb la funció

$$
C(x)=\begin{cases} 2000+15x & \text{si } 0<x\le 500 \\[5pt] k+12x & \text{si } x>500 \end{cases}
$$

- **a)** Troba el valor de $k$ perquè el cost total sigui una **funció contínua**.
- **b)** Amb aquest valor de $k$, calcula el límit del **cost mitjà per exemplar**, $M(x)=\dfrac{C(x)}{x}$, quan $x\to+\infty$, i interpreta'l.
- **c)** Calcula $\displaystyle\lim_{x\to0^+}M(x)$ i explica per què el resultat és raonable.

??? note "Mostra la solució"

    **a)** Cada branca és polinòmica, i per tant contínua. Només cal estudiar el punt de canvi $x=500$:

    * $C(500)=\displaystyle\lim_{x\to500^-}C(x)=2000+15\cdot500=9500$.
    * $\displaystyle\lim_{x\to500^+}C(x)=k+12\cdot500=k+6000$.

    Perquè sigui contínua cal que $k+6000=9500$. **Resposta:** $k=3500$.

    **b)** Per a $x>500$, el cost mitjà és $M(x)=\dfrac{3500+12x}{x}$. És una indeterminació $\dfrac{\infty}{\infty}$ amb numerador i denominador del mateix grau:

    $$\lim_{x\to+\infty}\frac{3500+12x}{x}=12$$

    **Resposta:** per a tirades molt grans, el cost per exemplar s'acosta a $12$ €. El cost fix es reparteix entre tants exemplars que acaba sent negligible, i la gràfica de $M$ té l'asímptota horitzontal $y=12$. Per exemple, $M(1000)=15{,}50$ € i $M(5000)=12{,}70$ €.

    **c)** Per a $x$ petit fem servir la primera branca:

    $$\lim_{x\to0^+}\frac{2000+15x}{x}=\frac{2000}{0^+}=+\infty$$

    **Resposta:** el cost mitjà creix sense límit. És raonable: els $2000$ € fixos s'han de pagar igualment, i repartits entre molt pocs exemplars cada un surt caríssim.

### Exercici 55

La concentració d'un fàrmac en sang, en $\text{mg}/\text{L}$, $t$ hores després d'haver-lo pres, és

$$C(t)=\frac{10t}{t^2+4},\qquad t\ge0.$$

- **a)** Què passa amb la concentració del fàrmac **a llarg termini**?
- **b)** Demostra, sense calcular-lo, que hi ha un instant $t\in[0{,}5;\,3]$ en què la concentració és exactament de $2\ \text{mg}/\text{L}$.

??? note "Mostra la solució"

    **a)** És una indeterminació $\dfrac{\infty}{\infty}$ i el denominador té més grau que el numerador:

    $$\lim_{t\to+\infty}\frac{10t}{t^2+4}=0$$

    **Resposta:** a llarg termini el fàrmac s'elimina i la concentració tendeix a $0$. La recta $C=0$ és una asímptota horitzontal.

    **b)** Volem un $t$ amb $C(t)=2$, és a dir, un zero de $g(t)=C(t)-2$.

    * **Continuïtat:** $C$ és racional i el denominador $t^2+4$ no s'anul·la mai, per tant $g$ és contínua a $[0{,}5;\,3]$.
    * **Signes:** $C(0{,}5)=\dfrac{5}{4{,}25}\approx1{,}18$, i per tant $g(0{,}5)\approx-0{,}82<0$. $C(3)=\dfrac{30}{13}\approx2{,}31$, i per tant $g(3)\approx0{,}31>0$.

    **Resposta:** pel teorema de Bolzano existeix $c\in(0{,}5;\,3)$ amb $g(c)=0$, és a dir, $C(c)=2\ \text{mg}/\text{L}$.

    En aquest cas l'equació es pot resoldre: $10t=2t^2+8$ dona $t^2-5t+4=0$, amb solucions $t=1$ i $t=4$. L'instant de l'interval és $t=1$ hora, com havia de ser.

### Exercici 56

La capacitat aeròbica d'un atleta d'elit, mesurada pel consum màxim d'oxigen en $\text{mL}/(\text{kg}\cdot\text{min})$, evoluciona amb les setmanes $t\ge0$ d'entrenament continuat segons el model

$$V(t)=40+\frac{40}{1+3e^{-0{,}15t}}.$$

- **a)** Calcula la capacitat aeròbica **inicial** de l'atleta.
- **b)** La millora té un **sostre** si l'entrenament es perllonga indefinidament?
- **c)** Demostra que entre la setmana $5$ i la $15$ hi ha un moment en què la capacitat aeròbica és exactament de $65\ \text{mL}/(\text{kg}\cdot\text{min})$.

??? note "Mostra la solució"

    **a)** $V(0)=40+\dfrac{40}{1+3}=40+10=50$. **Resposta:** comença amb $50\ \text{mL}/(\text{kg}\cdot\text{min})$.

    **b)** Quan $t\to+\infty$, l'exponent $-0{,}15t\to-\infty$ i, per tant, $e^{-0{,}15t}\to0$:

    $$\lim_{t\to+\infty}V(t)=40+\frac{40}{1+0}=80$$

    **Resposta:** sí, el sostre és $80\ \text{mL}/(\text{kg}\cdot\text{min})$. La capacitat s'hi acosta cada vegada més però no l'arriba a assolir: $y=80$ és una asímptota horitzontal.

    **c)** Considerem $g(t)=V(t)-65$.

    * **Continuïtat:** l'exponencial és contínua i el denominador $1+3e^{-0{,}15t}$ és sempre positiu, per tant $g$ és contínua a $[5,15]$.
    * **Signes:** $V(5)=40+\dfrac{40}{1+3e^{-0{,}75}}\approx56{,}55$, i $g(5)\approx-8{,}45<0$. $V(15)=40+\dfrac{40}{1+3e^{-2{,}25}}\approx70{,}39$, i $g(15)\approx5{,}39>0$.

    **Resposta:** pel teorema de Bolzano existeix $c\in(5,15)$ amb $V(c)=65$. Resolent l'equació es troba $c=\dfrac{\ln5}{0{,}15}\approx10{,}73$ setmanes, que efectivament és dins de l'interval.

### Exercici 57

La temperatura $T(t)$, en $^\circ\text{C}$, de la mescla d'un procés químic evoluciona amb el temps $t$, en hores, segons el model

$$T(t)=t^3-6t^2+9t-1,\qquad t\ge0.$$

- **a)** Justifica que en algun moment de les **dues primeres hores** la mescla és exactament a $0\,{}^\circ\text{C}$.
- **b)** Amb el **mètode de bisecció**, troba un interval de $0{,}5$ hores (30 minuts) on hi hagi aquest instant.
- **c)** Continua la bisecció fins a aproximar l'instant amb un **error inferior a $15$ minuts**. Dona el resultat en hores i minuts.
- **d)** Un tècnic afirma: «A $t=0$ la temperatura és de $-1\,{}^\circ\text{C}$ i a $t=3$ torna a ser de $-1\,{}^\circ\text{C}$; per tant, durant les tres primeres hores la temperatura no ha superat mai els $0\,{}^\circ\text{C}$». Fes servir el teorema de Bolzano a l'interval $[1,3]$ per demostrar que s'equivoca.

??? note "Mostra la solució"

    **a)** $T$ és polinòmica, i per tant contínua a $[0,2]$. A més, $T(0)=-1<0$ i $T(2)=8-24+18-1=1>0$. **Resposta:** pel teorema de Bolzano existeix $c\in(0,2)$ amb $T(c)=0$.

    **b)** Partim de $[0,2]$ i, a cada pas, ens quedem amb la meitat on hi ha canvi de signe:

    * $T(1)=3>0$. Com que $T(0)<0$, el zero és a $[0,1]$.
    * $T(0{,}5)=2{,}125>0$. El zero és a $[0;\,0{,}5]$.

    **Resposta:** entre l'inici i la primera mitja hora, $t\in[0;\,0{,}5]$, la mescla passa per $0\,{}^\circ\text{C}$.

    **c)** Si prenem el punt mig de $[0;\,0{,}5]$, l'error és com a màxim $0{,}25$ h, que **no és inferior** a $15$ minuts. Cal un pas més:

    * $T(0{,}25)\approx0{,}89>0$. El zero és a $[0;\,0{,}25]$.

    Ara el punt mig és $c\approx0{,}125$ h, amb un error de com a màxim $0{,}125$ h $=7{,}5$ minuts. **Resposta:** $c\approx0{,}125$ h, és a dir, uns **7 minuts i mig** després de l'inici. (El valor exacte és $c\approx0{,}1206$ h $\approx7{,}2$ minuts, dins del marge.)

    **d)** El raonament del tècnic falla: que la temperatura valgui el mateix als dos extrems no diu res del que passa entremig. De fet, $T(1)=3>0$, i a l'interval $[1,3]$:

    * $T$ és contínua (polinòmica).
    * $T(1)=3>0$ i $T(3)=27-54+27-1=-1<0$.

    **Resposta:** pel teorema de Bolzano hi ha un $d\in(1,3)$ amb $T(d)=0$. Juntament amb l'apartat a), la temperatura **puja per sobre de $0\,{}^\circ\text{C}$** poc després de l'inici, arriba a $3\,{}^\circ\text{C}$ a $t=1$ i torna a baixar per sota de zero abans de $t=3$. El tècnic s'equivoca.

    <div class="figura" markdown="1">
    ![Gràfica de T(t) entre 0 i 3,6 hores: comença a −1, puja fins a 3 a t=1 i baixa fins a −1 a t=3, tallant l'eix prop de t=0,12 i de t=2,35](../../img/limits-continuitat/prac_temperatura.svg)
    </div>
