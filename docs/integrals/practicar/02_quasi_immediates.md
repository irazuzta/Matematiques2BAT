# Quasi immediates i canvi de variable

Exercicis 8–13. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> En cada integral, busca una **funció interna** $u(x)$ i comprova si la seva derivada $u'(x)$ hi és (potser multiplicada per una constant). Només es poden ajustar **constants**, mai expressions amb $x$.

### Exercici 8

Calcula les integrals següents, de **tipus potencial** $\displaystyle\int u^n\,u'\,dx=\dfrac{u^{n+1}}{n+1}+C$:

| | |
|:--|:--|
| **a)** $\displaystyle\int(2x+5)^4\,dx$ | **b)** $\displaystyle\int3x^2\left(x^3-1\right)^5dx$ |
| **c)** $\displaystyle\int\left(1+3x^2\right)^3x\,dx$ | **d)** $\displaystyle\int x\sqrt{x^2+1}\,dx$ |
| **e)** $\displaystyle\int\sin x\cos^3x\,dx$ | **f)** $\displaystyle\int\cos x\sin^4x\,dx$ |

??? note "Mostra la solució"

    **a)** $u=2x+5$, $u'=2$. Falta un $2$: el posem dins i dividim fora.

    $$\begin{aligned}\int(2x+5)^4\,dx&=\frac12\int(2x+5)^4\cdot2\,dx\\[6pt]&=\frac12\cdot\frac{(2x+5)^5}{5}+C\\[6pt]&=\frac{(2x+5)^5}{10}+C\end{aligned}$$

    **b)** $u=x^3-1$, $u'=3x^2$: ja hi és tota.

    $$\int3x^2\left(x^3-1\right)^5dx=\frac{\left(x^3-1\right)^6}{6}+C$$

    **c)** $u=1+3x^2$, $u'=6x$. Tenim $x$: falta el factor $6$.

    $$\begin{aligned}\frac16\int\left(1+3x^2\right)^3\cdot6x\,dx&=\frac16\cdot\frac{\left(1+3x^2\right)^4}{4}+C\\[6pt]&=\frac{\left(1+3x^2\right)^4}{24}+C\end{aligned}$$

    **d)** $u=x^2+1$, $u'=2x$, i l'arrel és una potència d'exponent $\frac12$:

    $$\begin{aligned}\frac12\int\left(x^2+1\right)^{1/2}\cdot2x\,dx&=\frac12\cdot\frac{\left(x^2+1\right)^{3/2}}{3/2}+C\\[6pt]&=\frac13\sqrt{\left(x^2+1\right)^3}+C\end{aligned}$$

    **e)** $u=\cos x$, $u'=-\sin x$. Falta un signe $-$:

    $$-\int\cos^3x\,(-\sin x)\,dx=-\frac{\cos^4x}{4}+C$$

    **f)** $u=\sin x$, $u'=\cos x$:

    $$\int\sin^4x\cos x\,dx=\frac{\sin^5x}{5}+C$$

### Exercici 9

Calcula les integrals següents, de **tipus logarítmic** $\displaystyle\int\dfrac{u'}{u}\,dx=\ln|u|+C$:

| | |
|:--|:--|
| **a)** $\displaystyle\int\dfrac{3}{5x+1}\,dx$ | **b)** $\displaystyle\int\dfrac{x}{x^2+4}\,dx$ |
| **c)** $\displaystyle\int\dfrac{e^x}{e^x+2}\,dx$ | **d)** $\displaystyle\int\dfrac{\cos x}{\sin x}\,dx$ |
| **e)** $\displaystyle\int\dfrac{7x}{1+5x^2}\,dx$ | **f)** $\displaystyle\int\dfrac{\sin x}{1+\cos x}\,dx$ |
| **g)** $\displaystyle\int\dfrac{x^3}{x^4+3}\,dx$ | |

??? note "Mostra la solució"

    Busquem que el numerador sigui la derivada del denominador, ajustant constants.

    **a)** $u=5x+1$, $u'=5$: $\ \dfrac35\displaystyle\int\dfrac{5}{5x+1}\,dx=\dfrac35\ln|5x+1|+C$.

    **b)** $u=x^2+4$, $u'=2x$: $\ \dfrac12\displaystyle\int\dfrac{2x}{x^2+4}\,dx=\dfrac12\ln\left(x^2+4\right)+C$. No cal el valor absolut: $x^2+4>0$.

    **c)** $u=e^x+2$, $u'=e^x$: $\ \ln\left(e^x+2\right)+C$.

    **d)** $u=\sin x$, $u'=\cos x$: $\ \ln|\sin x|+C$.

    **e)** $u=1+5x^2$, $u'=10x$: $\ \dfrac{7}{10}\displaystyle\int\dfrac{10x}{1+5x^2}\,dx=\dfrac{7}{10}\ln\left(1+5x^2\right)+C$.

    **f)** $u=1+\cos x$, $u'=-\sin x$: $\ -\displaystyle\int\dfrac{-\sin x}{1+\cos x}\,dx=-\ln(1+\cos x)+C$. Aquí $1+\cos x\geq0$, i no cal valor absolut.

    **g)** $u=x^4+3$, $u'=4x^3$: $\ \dfrac14\ln\left(x^4+3\right)+C$.

### Exercici 10

Calcula les integrals següents, de **tipus exponencial i trigonomètric**:

| | |
|:--|:--|
| **a)** $\displaystyle\int e^{7x}\,dx$ | **b)** $\displaystyle\int x\,e^{x^2}\,dx$ |
| **c)** $\displaystyle\int\cos(3x-2)\,dx$ | **d)** $\displaystyle\int x\sin\left(5x^2\right)dx$ |
| **e)** $\displaystyle\int5\sin(4x)\,dx$ | **f)** $\displaystyle\int2x\cos\left(x^2+3\right)dx$ |
| **g)** $\displaystyle\int\dfrac{1}{\cos^2(2x)}\,dx$ | |

??? note "Mostra la solució"

    **a)** $u=7x$, $u'=7$: $\ \dfrac17\displaystyle\int e^{7x}\cdot7\,dx=\dfrac{e^{7x}}{7}+C$.

    **b)** $u=x^2$, $u'=2x$: $\ \dfrac12\displaystyle\int e^{x^2}\cdot2x\,dx=\dfrac{e^{x^2}}{2}+C$.

    **c)** $u=3x-2$, $u'=3$: $\ \dfrac{\sin(3x-2)}{3}+C$.

    **d)** $u=5x^2$, $u'=10x$: $\ \dfrac{1}{10}\displaystyle\int\sin\left(5x^2\right)\cdot10x\,dx=-\dfrac{\cos\left(5x^2\right)}{10}+C$.

    **e)** $u=4x$, $u'=4$: $\ \dfrac54\displaystyle\int\sin(4x)\cdot4\,dx=-\dfrac{5\cos(4x)}{4}+C$.

    **f)** $u=x^2+3$, $u'=2x$: $\ \sin\left(x^2+3\right)+C$.

    **g)** $u=2x$, $u'=2$: $\ \dfrac12\displaystyle\int\dfrac{2}{\cos^2(2x)}\,dx=\dfrac{\tan(2x)}{2}+C$.

### Exercici 11

Calcula les integrals següents, que donen **arctangents i arcsinus**:

| | |
|:--|:--|
| **a)** $\displaystyle\int\dfrac{2}{1+4x^2}\,dx$ | **b)** $\displaystyle\int\dfrac{\cos x}{1+\sin^2x}\,dx$ |
| **c)** $\displaystyle\int\dfrac{e^x}{1+e^{2x}}\,dx$ | **d)** $\displaystyle\int\dfrac{1}{\sqrt{1-4x^2}}\,dx$ |

??? note "Mostra la solució"

    Busquem la forma $\displaystyle\int\dfrac{u'}{1+u^2}\,dx=\arctan u+C$ o $\displaystyle\int\dfrac{u'}{\sqrt{1-u^2}}\,dx=\arcsin u+C$.

    **a)** $4x^2=(2x)^2$: $u=2x$, $u'=2$. $\ \displaystyle\int\dfrac{2}{1+(2x)^2}\,dx=\arctan(2x)+C$.

    **b)** $u=\sin x$, $u'=\cos x$: $\ \arctan(\sin x)+C$.

    **c)** $e^{2x}=\left(e^x\right)^2$: $u=e^x$, $u'=e^x$. $\ \arctan\left(e^x\right)+C$.

    **d)** $u=2x$, $u'=2$: $\ \dfrac12\displaystyle\int\dfrac{2}{\sqrt{1-(2x)^2}}\,dx=\dfrac12\arcsin(2x)+C$.

### Exercici 12

Calcula les integrals següents fent el **canvi de variable** indicat:

- **a)** $\displaystyle\int\dfrac{1}{x\sqrt{\ln x}}\,dx$, amb $u=\ln x$
- **b)** $\displaystyle\int\dfrac{\ln x}{x}\,dx$, amb $u=\ln x$
- **c)** $\displaystyle\int\dfrac{\arctan x}{1+x^2}\,dx$, amb $u=\arctan x$
- **d)** $\displaystyle\int\dfrac{\tan x}{\cos^2x}\,dx$, amb $u=\tan x$
- **e)** $\displaystyle\int\dfrac{e^{\tan x}}{\cos^2x}\,dx$, amb $u=\tan x$
- **f)** $\displaystyle\int\dfrac{x}{\sqrt{1-x^2}}\,dx$, amb $u=1-x^2$
- **g)** $\displaystyle\int x\sqrt{1+3x^2}\,dx$, amb $u=1+3x^2$
- **h)** $\displaystyle\int\dfrac{\cos(\ln x)}{x}\,dx$, amb $u=\ln x$

??? note "Mostra la solució"

    En cada cas calculem $du$, substituïm, integrem en $u$ i **desfem el canvi**.

    **a)** $du=\dfrac1x\,dx$:

    $$\begin{aligned}\int\frac{1}{\sqrt{\ln x}}\cdot\frac{dx}{x}&=\int u^{-1/2}\,du=2u^{1/2}+C\\[6pt]&=2\sqrt{\ln x}+C\end{aligned}$$

    **b)** $du=\dfrac1x\,dx$:

    $$\int\ln x\cdot\frac{dx}{x}=\int u\,du=\frac{u^2}{2}+C=\frac{(\ln x)^2}{2}+C$$

    **c)** $du=\dfrac{dx}{1+x^2}$:

    $$\int u\,du=\frac{u^2}{2}+C=\frac{(\arctan x)^2}{2}+C$$

    **d)** $du=\dfrac{dx}{\cos^2x}$:

    $$\int u\,du=\frac{u^2}{2}+C=\frac{\tan^2x}{2}+C$$

    **e)** $du=\dfrac{dx}{\cos^2x}$:

    $$\int e^u\,du=e^u+C=e^{\tan x}+C$$

    **f)** $du=-2x\,dx$, és a dir, $x\,dx=-\dfrac{du}{2}$:

    $$\begin{aligned}\int\frac{1}{\sqrt u}\cdot\left(-\frac{du}{2}\right)&=-\frac12\cdot2u^{1/2}+C\\[6pt]&=-\sqrt{1-x^2}+C\end{aligned}$$

    **g)** $du=6x\,dx$, és a dir, $x\,dx=\dfrac{du}{6}$:

    $$\int\sqrt u\cdot\frac{du}{6}=\frac16\cdot\frac{u^{3/2}}{3/2}+C=\frac19\sqrt{\left(1+3x^2\right)^3}+C$$

    **h)** $du=\dfrac1x\,dx$:

    $$\int\cos u\,du=\sin u+C=\sin(\ln x)+C$$

### Exercici 13

Troba la primitiva que compleix la condició donada en cada cas:

- **a)** Calcula $\displaystyle\int\dfrac{x}{\sqrt{5x^2-4}}\,dx$ i troba la primitiva $F$ que compleix $F(1)=1$.
- **b)** Per a $f(x)=\dfrac{1}{2x+1}$, definida per a $x>0$, troba la família de primitives i la primitiva la gràfica de la qual passa per $(0,0)$.
- **c)** Donada $f(x)=(2x+1)\,e^{x^2+x}$, troba la funció $g$ tal que $g'(x)=f(x)$ i la gràfica de la qual passa pel punt $(0,2)$.

??? note "Mostra la solució"

    **a)** Amb $u=5x^2-4$ tenim $u'=10x$, i l'arrel és una potència d'exponent $-\frac12$:

    $$\begin{aligned}&\int\frac{x}{\sqrt{5x^2-4}}\,dx=\frac{1}{10}\int\left(5x^2-4\right)^{-1/2}\cdot10x\,dx\\[6pt]&\quad=\frac{1}{10}\cdot2\sqrt{5x^2-4}+C=\frac{\sqrt{5x^2-4}}{5}+C\end{aligned}$$

    Imposem $F(1)=\dfrac{\sqrt1}{5}+C=1$: $C=\dfrac45$, i $F(x)=\dfrac{\sqrt{5x^2-4}}{5}+\dfrac45$.

    **b)** $u=2x+1$, $u'=2$:

    $$\int\frac{1}{2x+1}\,dx=\frac12\ln(2x+1)+C$$

    Si passa per $(0,0)$: $\dfrac12\ln1+C=0$, és a dir, $C=0$. La primitiva és $F(x)=\dfrac12\ln(2x+1)$.

    **c)** L'exponent és $u=x^2+x$, i $u'=2x+1$ és exactament el factor que multiplica:

    $$g(x)=\int(2x+1)\,e^{x^2+x}\,dx=e^{x^2+x}+C$$

    Com que $g(0)=e^0+C=1+C=2$, $C=1$ i $g(x)=e^{x^2+x}+1$.
