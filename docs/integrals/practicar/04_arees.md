# Càlcul d'àrees

Exercicis 20–26. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Protocol: troba els **punts de tall** (amb l'eix o entre les corbes), estudia el **signe** a cada tros, integra a cada tros i suma els **valors absoluts**. Les àrees es donen en unitats quadrades ($\text{u}^2$).

### Exercici 20

Calcula l'àrea del recinte limitat per la gràfica de cada funció i l'eix $OX$ en l'interval indicat:

- **a)** $f(x)=x^2-9$ en $[0,4]$
- **b)** $g(x)=-x^2+5x-4$ a la regió on és positiva
- **c)** $h(x)=\cos x$ en $[0,\pi]$
- **d)** $f(x)=-x^2+x+2$ entre $x=1$ i $x=2$

??? note "Mostra la solució"

    **a)** $x^2-9=0\ \Leftrightarrow\ x=\pm3$. Dins de $[0,4]$ hi ha el tall $x=3$: la funció és negativa en $(0,3)$ i positiva en $(3,4)$. Amb $F(x)=\dfrac{x^3}{3}-9x$:

    $$\begin{gathered}\int_0^3\left(x^2-9\right)dx=-18\\[6pt]\int_3^4\left(x^2-9\right)dx=-\frac{44}{3}+18=\frac{10}{3}\end{gathered}$$

    $$A=18+\frac{10}{3}=\frac{64}{3}\approx21{,}33\ \text{u}^2$$

    **b)** $-x^2+5x-4=0\ \Leftrightarrow\ x=1$ o $x=4$, i entre aquests valors la paràbola (cap avall) és positiva:

    $$\begin{aligned}A&=\int_1^4\left(-x^2+5x-4\right)dx\\[6pt]&=\left[-\frac{x^3}{3}+\frac{5x^2}{2}-4x\right]_1^4=\frac83-\left(-\frac{11}{6}\right)=\frac92\ \text{u}^2\end{aligned}$$

    **c)** $\cos x=0$ en $x=\dfrac\pi2$; és positiva abans i negativa després:

    $$A=\Big[\sin x\Big]_0^{\pi/2}+\left|\Big[\sin x\Big]_{\pi/2}^{\pi}\right|=1+|-1|=2\ \text{u}^2$$

    **d)** Els zeros són $x=-1$ i $x=2$: en $(1,2)$ no n'hi ha cap i la funció és positiva ($f(1{,}5)=1{,}25$):

    $$A=\left[-\frac{x^3}{3}+\frac{x^2}{2}+2x\right]_1^2=\frac{10}{3}-\frac{13}{6}=\frac76\ \text{u}^2$$

### Exercici 21

Calcula l'àrea del recinte tancat entre la gràfica de cada funció i l'eix $OX$:

- **a)** $f(x)=x^2+6x+8$, a la regió on és negativa
- **b)** $f(x)=x^3+2x^2-x-2$, en l'interval $[-1,1]$
- **c)** $f(x)=x^4-x^2$, tot el recinte tancat que forma amb l'eix

??? note "Mostra la solució"

    **a)** Els zeros són $x=-4$ i $x=-2$, i entre ells la paràbola (cap amunt) és negativa:

    $$\begin{aligned}\int_{-4}^{-2}\left(x^2+6x+8\right)dx&=\left[\frac{x^3}{3}+3x^2+8x\right]_{-4}^{-2}\\[6pt]&=-\frac{20}{3}-\left(-\frac{16}{3}\right)=-\frac43\end{aligned}$$

    L'àrea és $A=\dfrac43\ \text{u}^2$.

    **b)** Factoritzem: $f(x)=(x-1)(x+1)(x+2)$. En $(-1,1)$ no hi ha cap zero i $f(0)=-2<0$:

    $$\begin{aligned}\int_{-1}^1f(x)\,dx&=\left[\frac{x^4}{4}+\frac{2x^3}{3}-\frac{x^2}{2}-2x\right]_{-1}^1\\[6pt]&=\left(-\frac{19}{12}\right)-\frac{13}{12}=-\frac83\end{aligned}$$

    L'àrea és $A=\dfrac83\ \text{u}^2$.

    **c)** $x^4-x^2=x^2\left(x^2-1\right)=0\ \Leftrightarrow\ x=0$ (doble) o $x=\pm1$. El recinte tancat va de $-1$ a $1$. Com que $x^2\geq0$ i $x^2-1<0$ en $(-1,1)$, la funció no és mai positiva i **no canvia de signe en $x=0$**:

    $$\begin{aligned}\int_{-1}^1\left(x^4-x^2\right)dx&=\left[\frac{x^5}{5}-\frac{x^3}{3}\right]_{-1}^1=2\left(\frac15-\frac13\right)\\[6pt]&=-\frac{4}{15}\end{aligned}$$

    L'àrea és $A=\dfrac{4}{15}\ \text{u}^2$.

### Exercici 22

Calcula l'àrea del recinte limitat per les gràfiques de les funcions:

- **a)** $f(x)=3x-x^2$ i $g(x)=x-3$
- **b)** $f(x)=x^2$ i $g(x)=x+6$
- **c)** $f(x)=x^4$ i $g(x)=8x$

??? note "Mostra la solució"

    En tots tres casos les corbes es tallen en **dos punts** i, entre ells, una queda sempre per sobre de l'altra.

    **a)** $3x-x^2=x-3\ \Leftrightarrow\ x^2-2x-3=0\ \Leftrightarrow\ x=-1$ o $x=3$. A $x=0$: $f(0)=0>g(0)=-3$, i per tant $f$ és la de dalt:

    $$\begin{aligned}A&=\int_{-1}^3\left(-x^2+2x+3\right)dx\\[6pt]&=\left[-\frac{x^3}{3}+x^2+3x\right]_{-1}^3=9-\left(-\frac53\right)=\frac{32}{3}\ \text{u}^2\end{aligned}$$

    **b)** $x^2=x+6\ \Leftrightarrow\ x=-2$ o $x=3$. A $x=0$ la recta val $6$ i la paràbola $0$: la recta és la de dalt.

    $$\begin{aligned}A&=\int_{-2}^3\left(x+6-x^2\right)dx=\left[\frac{x^2}{2}+6x-\frac{x^3}{3}\right]_{-2}^3\\[6pt]&=\frac{27}{2}-\left(-\frac{22}{3}\right)=\frac{125}{6}\ \text{u}^2\end{aligned}$$

    **c)** $x^4=8x\ \Leftrightarrow\ x\left(x^3-8\right)=0\ \Leftrightarrow\ x=0$ o $x=2$. A $x=1$: $g(1)=8>f(1)=1$.

    $$\begin{aligned}A&=\int_0^2\left(8x-x^4\right)dx=\left[4x^2-\frac{x^5}{5}\right]_0^2=16-\frac{32}{5}\\[6pt]&=\frac{48}{5}\ \text{u}^2\end{aligned}$$

### Exercici 23

Calcula l'àrea del recinte limitat per les gràfiques de les funcions:

- **a)** $f(x)=6x-x^2$ i $g(x)=x^2-2x$
- **b)** $f(x)=4x-x^2$ i $g(x)=x^2-6$
- **c)** $f(x)=\sin x$ i $g(x)=\cos x$ en l'interval $\left[\dfrac\pi4,\dfrac{5\pi}{4}\right]$
- **d)** $f(x)=-x^2+7$ i $g(x)=\dfrac6x$, en el primer quadrant

??? note "Mostra la solució"

    **a)** $6x-x^2=x^2-2x\ \Leftrightarrow\ 2x^2-8x=0\ \Leftrightarrow\ x=0$ o $x=4$, i $f-g=8x-2x^2\geq0$ entre ells:

    $$\begin{aligned}A&=\int_0^4\left(8x-2x^2\right)dx=\left[4x^2-\frac{2x^3}{3}\right]_0^4\\[6pt]&=64-\frac{128}{3}=\frac{64}{3}\ \text{u}^2\end{aligned}$$

    **b)** $f-g=-2x^2+4x+6=-2\left(x^2-2x-3\right)$, que s'anul·la en $x=-1$ i $x=3$ i és positiva entre ells:

    $$\begin{aligned}A&=\int_{-1}^3\left(-2x^2+4x+6\right)dx\\[6pt]&=\left[-\frac{2x^3}{3}+2x^2+6x\right]_{-1}^3=18-\left(-\frac{10}{3}\right)\\[6pt]&=\frac{64}{3}\ \text{u}^2\end{aligned}$$

    **c)** $\sin x=\cos x$ en $x=\dfrac\pi4$ i $x=\dfrac{5\pi}{4}$, els extrems de l'interval. Entre ells, $\sin x\geq\cos x$ (a $x=\dfrac\pi2$: $1>0$):

    $$\begin{aligned}A&=\int_{\pi/4}^{5\pi/4}(\sin x-\cos x)\,dx\\[6pt]&=\Big[-\cos x-\sin x\Big]_{\pi/4}^{5\pi/4}\\[6pt]&=\sqrt2-\left(-\sqrt2\right)=2\sqrt2\approx2{,}83\ \text{u}^2\end{aligned}$$

    **d)** $-x^2+7=\dfrac6x\ \Leftrightarrow\ x^3-7x+6=0\ \Leftrightarrow\ (x-1)(x-2)(x+3)=0$. Al primer quadrant les corbes es tallen en $x=1$ i $x=2$, i entre ells la paràbola és la de dalt ($f(1{,}5)=4{,}75>g(1{,}5)=4$):

    $$\begin{aligned}A&=\int_1^2\left(-x^2+7-\frac6x\right)dx\\[6pt]&=\left[-\frac{x^3}{3}+7x-6\ln x\right]_1^2\\[6pt]&=\frac{14}{3}-6\ln2\approx0{,}51\ \text{u}^2\end{aligned}$$

### Exercici 24

Troba el valor del paràmetre en cada cas:

- **a)** El valor de $k>0$ perquè l'àrea del recinte limitat per $f(x)=-x^2+k$ i l'eix $OX$ sigui $36\ \text{u}^2$.
- **b)** El valor de $a>0$ perquè l'àrea limitada per $f(x)=x^2+a$, l'eix $OX$ i les rectes $x=0$ i $x=3$ sigui $27\ \text{u}^2$.
- **c)** El valor de $a>0$ perquè l'àrea compresa entre la recta $y=ax+2a$ i la paràbola $y=ax^2$ sigui $18\ \text{u}^2$.
- **d)** El valor de $m\geq0$ perquè l'àrea limitada per $f(x)=x^3+mx^2+1$, l'eix $OX$ i les rectes $x=0$ i $x=2$ sigui $10\ \text{u}^2$.

??? note "Mostra la solució"

    **a)** La paràbola talla l'eix en $x=\pm\sqrt k$ i és positiva entre els dos talls. Per simetria:

    $$\begin{aligned}A&=2\int_0^{\sqrt k}\left(k-x^2\right)dx=2\left(k\sqrt k-\frac{k\sqrt k}{3}\right)\\[6pt]&=\frac43\,k\sqrt k\end{aligned}$$

    $\dfrac43\,k^{3/2}=36\ \Rightarrow\ k^{3/2}=27\ \Rightarrow\ \boldsymbol{k=9}$.

    **b)** Com que $x^2+a>0$, l'àrea és la integral: $\displaystyle\int_0^3\left(x^2+a\right)dx=9+3a=27$, i $\boldsymbol{a=6}$.

    **c)** $ax^2=ax+2a\ \Leftrightarrow\ x^2-x-2=0\ \Leftrightarrow\ x=-1$ o $x=2$. Com que $a>0$, la recta queda per sobre entre els talls:

    $$\begin{aligned}A&=a\int_{-1}^2\left(x+2-x^2\right)dx\\[6pt]&=a\left[\frac{x^2}{2}+2x-\frac{x^3}{3}\right]_{-1}^2=a\cdot\frac92\end{aligned}$$

    $\dfrac92\,a=18\ \Rightarrow\ \boldsymbol{a=4}$.

    **d)** Si $m\geq0$, $f(x)>0$ en $[0,2]$, i l'àrea és la integral:

    $$\begin{aligned}\int_0^2\left(x^3+mx^2+1\right)dx&=4+\frac{8m}{3}+2=10\\[6pt]&\Rightarrow\ \boldsymbol{m=\frac32}\end{aligned}$$

### Exercici 25

Donada la funció $f(x)=e^x-e$:

- **a)** Calcula els punts de tall de la seva gràfica amb els eixos de coordenades.
- **b)** Calcula l'àrea limitada per la corba i l'eix d'abscisses entre $x=0$ i $x=1$.

??? note "Mostra la solució"

    **a)** Amb l'eix $OX$: $e^x=e\ \Leftrightarrow\ x=1$, punt $(1,0)$. Amb l'eix $OY$: $f(0)=1-e$, punt $(0,\,1-e)$.

    **b)** En $[0,1)$ tenim $e^x<e$, i la funció és negativa. Integrem $-f$:

    $$\begin{aligned}A&=\int_0^1\left(e-e^x\right)dx=\Big[ex-e^x\Big]_0^1\\[6pt]&=(e-e)-(0-1)=1\ \text{u}^2\end{aligned}$$

### Exercici 26

Considera la paràbola $y=4x-x^2$.

- **a)** Calcula l'equació de les rectes tangents a la paràbola en els punts d'abscisses $x=0$ i $x=4$.
- **b)** Calcula l'àrea compresa entre la paràbola i les dues rectes tangents.

??? note "Mostra la solució"

    **a)** $y'=4-2x$.

    * En $x=0$: punt $(0,0)$, pendent $4$. Tangent: $y=4x$.
    * En $x=4$: punt $(4,0)$, pendent $-4$. Tangent: $y=-4(x-4)=-4x+16$.

    **b)** Les tangents es tallen en $4x=-4x+16$, és a dir, en el punt $(2,8)$. El recinte queda entre la paràbola (a sota) i les tangents (a sobre), i cal partir-lo en $x=2$:

    $$\begin{aligned}A&=\int_0^2\big(4x-\left(4x-x^2\right)\big)dx\\[6pt]&\quad+\int_2^4\big(-4x+16-\left(4x-x^2\right)\big)dx\\[6pt]&=\int_0^2x^2\,dx+\int_2^4(x-4)^2\,dx\\[6pt]&=\frac83+\frac83=\frac{16}{3}\ \text{u}^2\end{aligned}$$
