# Integral definida

Exercicis 14–19. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Recorda la **regla de Barrow**: si $F$ és una primitiva de $f$, aleshores $\displaystyle\int_a^bf(x)\,dx=F(b)-F(a)$. En una integral definida no cal posar la constant $C$.

### Exercici 14

Calcula el valor exacte de les integrals definides següents:

| | |
|:--|:--|
| **a)** $\displaystyle\int_2^5\left(3x^2+5\right)dx$ | **b)** $\displaystyle\int_1^7(4x+1)\,dx$ |
| **c)** $\displaystyle\int_1^3e^{2x}\,dx$ | **d)** $\displaystyle\int_0^2\dfrac{3}{2x+1}\,dx$ |
| **e)** $\displaystyle\int_2^5\left(x^3+x+2\right)dx$ | |

??? note "Mostra la solució"

    **a)** $\Big[x^3+5x\Big]_2^5=(125+25)-(8+10)=132$.

    **b)** $\Big[2x^2+x\Big]_1^7=(98+7)-(2+1)=102$.

    **c)** $\left[\dfrac{e^{2x}}{2}\right]_1^3=\dfrac{e^6-e^2}{2}\approx198{,}02$.

    **d)** $\left[\dfrac32\ln(2x+1)\right]_0^2=\dfrac32\ln5-\dfrac32\ln1=\dfrac32\ln5\approx2{,}41$.

    **e)** Una primitiva és $F(x)=\dfrac{x^4}{4}+\dfrac{x^2}{2}+2x$:

    $$\begin{aligned}F(5)-F(2)&=\left(\frac{625}{4}+\frac{25}{2}+10\right)-(4+2+4)\\[6pt]&=\frac{715}{4}-10=\frac{675}{4}=168{,}75\end{aligned}$$

### Exercici 15

Calcula les integrals definides següents. Les primitives són quasi immediates:

| | |
|:--|:--|
| **a)** $\displaystyle\int_0^2\left(3x^2+\sin(3x)-e^{2x+1}\right)dx$ | **b)** $\displaystyle\int_{-1}^5\dfrac{5x}{x^2+1}\,dx$ |
| **c)** $\displaystyle\int_{\pi/3}^{3\pi/5}\cos(4x)\,dx$ | **d)** $\displaystyle\int_0^{\pi/4}\tan x\,dx$ |
| **e)** $\displaystyle\int_1^e\dfrac1x\,dx$ | |

??? note "Mostra la solució"

    **a)** Una primitiva és $F(x)=x^3-\dfrac{\cos(3x)}{3}-\dfrac{e^{2x+1}}{2}$:

    $$\begin{aligned}F(2)-F(0)&=\left(8-\frac{\cos6}{3}-\frac{e^5}{2}\right)-\left(-\frac13-\frac e2\right)\\[6pt]&=8+\frac{1-\cos6}{3}-\frac{e^5-e}{2}\approx-64{,}83\end{aligned}$$

    El resultat és negatiu perquè l'exponencial, molt gran, pesa més que la resta.

    **b)** $\left[\dfrac52\ln\left(x^2+1\right)\right]_{-1}^5=\dfrac52\left(\ln26-\ln2\right)=\dfrac52\ln13\approx6{,}41$.

    **c)** Amb la calculadora en **radiants**:

    $$\begin{aligned}\left[\frac{\sin(4x)}{4}\right]_{\pi/3}^{3\pi/5}&=\frac{\sin\frac{12\pi}{5}-\sin\frac{4\pi}{3}}{4}\\[6pt]&\approx\frac{0{,}9511+0{,}8660}{4}\approx0{,}45\end{aligned}$$

    **d)** $\tan x=\dfrac{\sin x}{\cos x}$ és de tipus logarítmic amb $u=\cos x$, $u'=-\sin x$:

    $$\begin{aligned}\Big[-\ln(\cos x)\Big]_0^{\pi/4}&=-\ln\frac{\sqrt2}{2}+\ln1=\ln\sqrt2\\[6pt]&=\frac{\ln2}{2}\approx0{,}35\end{aligned}$$

    **e)** $\Big[\ln x\Big]_1^e=\ln e-\ln1=1$.

### Exercici 16

Troba el valor de $k>1$ que fa que $\displaystyle\int_{k+1}^{2k}\dfrac{1}{x-k}\,dx=3$.

??? note "Mostra la solució"

    Una primitiva de $\dfrac{1}{x-k}$ és $\ln|x-k|$. En tot l'interval d'integració, $x-k>0$:

    $$\begin{aligned}\int_{k+1}^{2k}\frac{1}{x-k}\,dx&=\ln(2k-k)-\ln(k+1-k)\\[6pt]&=\ln k-\ln1=\ln k\end{aligned}$$

    Per tant, $\ln k=3$, és a dir, $\boldsymbol{k=e^3\approx20{,}09}$.

### Exercici 17

Troba els coeficients del polinomi $p(x)=x^2+ax+b$ sabent que **s'anul·la en $x=2$** i que $\displaystyle\int_0^2p(x)\,dx=4$.

??? note "Mostra la solució"

    Cada condició dona una equació:

    * $p(2)=0$: $\ 4+2a+b=0$.
    * $\displaystyle\int_0^2\left(x^2+ax+b\right)dx=\left[\frac{x^3}{3}+\frac{ax^2}{2}+bx\right]_0^2=\frac83+2a+2b=4$.

    De la primera, $b=-4-2a$. Substituïm a la segona:

    $$\frac83+2a-8-4a=4\ \Rightarrow\ -2a=\frac{28}{3}\ \Rightarrow\ a=-\frac{14}{3}$$

    i $b=-4+\dfrac{28}{3}=\dfrac{16}{3}$. El polinomi és $p(x)=x^2-\dfrac{14}{3}x+\dfrac{16}{3}$.

### Exercici 18

Considera la funció $F(x)=\displaystyle\int_0^x\left(t^2-4\right)dt$.

- **a)** Calcula $F'(x)$ **sense calcular la integral**.
- **b)** Troba els extrems relatius de $F$ i classifica'ls.
- **c)** Calcula l'expressió de $F(x)$ i el valor de $F$ en aquests extrems.

??? note "Mostra la solució"

    **a)** Pel **teorema fonamental del càlcul**, com que $t^2-4$ és contínua: $F'(x)=x^2-4$.

    **b)** $F'(x)=0\ \Leftrightarrow\ x=\pm2$. Fem servir la segona derivada, $F''(x)=2x$:

    * $F''(-2)=-4<0$: **màxim relatiu** en $x=-2$.
    * $F''(2)=4>0$: **mínim relatiu** en $x=2$.

    **c)** Per Barrow, $F(x)=\left[\dfrac{t^3}{3}-4t\right]_0^x=\dfrac{x^3}{3}-4x$. Per tant, $F(-2)=\dfrac{16}{3}$ i $F(2)=-\dfrac{16}{3}$.

### Exercici 19

Sabem que $\displaystyle\int_0^3f(x)\,dx=5$ i que $\displaystyle\int_0^7f(x)\,dx=12$. Calcula:

- **a)** $\displaystyle\int_3^7f(x)\,dx$
- **b)** $\displaystyle\int_7^3f(x)\,dx$
- **c)** $\displaystyle\int_0^3\left(2f(x)+1\right)dx$

??? note "Mostra la solució"

    **a)** Per l'additivitat respecte de l'interval, $\displaystyle\int_0^7f=\int_0^3f+\int_3^7f$:

    $$\int_3^7f(x)\,dx=12-5=7$$

    **b)** Canviar l'ordre dels límits canvia el signe: $\displaystyle\int_7^3f(x)\,dx=-7$.

    **c)** Per la linealitat:

    $$\begin{aligned}\int_0^3\left(2f(x)+1\right)dx&=2\int_0^3f(x)\,dx+\int_0^31\,dx\\[6pt]&=2\cdot5+3=13\end{aligned}$$
