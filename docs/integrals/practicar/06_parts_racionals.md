# Per parts i racionals

Exercicis 34–39. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Integració per parts: $\displaystyle\int u\,dv=u\,v-\int v\,du$. Tria com a $u$ la funció que se simplifica en derivar (logaritmes, arctangents, polinomis) i com a $dv$ la que és fàcil d'integrar (exponencials, sinus, cosinus). En les racionals, **divideix primer** si el grau del numerador és més gran o igual que el del denominador.

### Exercici 34

Calcula les integrals següents **per parts**:

| | |
|:--|:--|
| **a)** $\displaystyle\int x\,e^{2x}\,dx$ | **b)** $\displaystyle\int x\cos x\,dx$ |
| **c)** $\displaystyle\int(x+1)\,e^x\,dx$ | **d)** $\displaystyle\int x^2\ln x\,dx$ |
| **e)** $\displaystyle\int\dfrac{\ln x}{x^2}\,dx$ | **f)** $\displaystyle\int\arctan x\,dx$ |

??? note "Mostra la solució"

    **a)** $u=x$, $dv=e^{2x}\,dx$; $du=dx$, $v=\dfrac{e^{2x}}{2}$:

    $$\begin{aligned}\int x\,e^{2x}\,dx&=\frac{x\,e^{2x}}{2}-\int\frac{e^{2x}}{2}\,dx\\[6pt]&=\frac{x\,e^{2x}}{2}-\frac{e^{2x}}{4}+C\end{aligned}$$

    **b)** $u=x$, $dv=\cos x\,dx$; $du=dx$, $v=\sin x$:

    $$\begin{aligned}\int x\cos x\,dx&=x\sin x-\int\sin x\,dx\\[6pt]&=x\sin x+\cos x+C\end{aligned}$$

    **c)** $u=x+1$, $dv=e^x\,dx$; $du=dx$, $v=e^x$:

    $$\begin{aligned}\int(x+1)\,e^x\,dx&=(x+1)\,e^x-\int e^x\,dx\\[6pt]&=(x+1)\,e^x-e^x+C=x\,e^x+C\end{aligned}$$

    **d)** $u=\ln x$, $dv=x^2\,dx$; $du=\dfrac{dx}{x}$, $v=\dfrac{x^3}{3}$:

    $$\begin{aligned}\int x^2\ln x\,dx&=\frac{x^3\ln x}{3}-\int\frac{x^2}{3}\,dx\\[6pt]&=\frac{x^3\ln x}{3}-\frac{x^3}{9}+C\end{aligned}$$

    **e)** $u=\ln x$, $dv=x^{-2}\,dx$; $du=\dfrac{dx}{x}$, $v=-\dfrac1x$:

    $$\int\frac{\ln x}{x^2}\,dx=-\frac{\ln x}{x}+\int\frac{1}{x^2}\,dx=-\frac{\ln x}{x}-\frac1x+C$$

    **f)** Com amb $\ln x$, prenem $u=\arctan x$ i $dv=dx$; $du=\dfrac{dx}{1+x^2}$, $v=x$. La integral que queda és logarítmica:

    $$\begin{aligned}\int\arctan x\,dx&=x\arctan x-\int\frac{x}{1+x^2}\,dx\\[6pt]&=x\arctan x-\frac12\ln\left(1+x^2\right)+C\end{aligned}$$

### Exercici 35

Calcula les integrals següents. Cal aplicar la integració per parts **dues vegades**:

- **a)** $\displaystyle\int x^2\sin x\,dx$
- **b)** $\displaystyle\int e^x\cos x\,dx$
- **c)** $\displaystyle\int(\ln x)^2\,dx$

??? note "Mostra la solució"

    **a)** $u=x^2$, $dv=\sin x\,dx$; $du=2x\,dx$, $v=-\cos x$:

    $$\int x^2\sin x\,dx=-x^2\cos x+\int2x\cos x\,dx$$

    L'última integral és la de l'exercici 34b multiplicada per $2$:

    $$\int x^2\sin x\,dx=-x^2\cos x+2x\sin x+2\cos x+C$$

    **b)** És una integral **cíclica**. Anomenem-la $I$. Amb $u=e^x$, $dv=\cos x\,dx$:

    $$I=e^x\sin x-\int e^x\sin x\,dx$$

    Tornem a fer parts amb $u=e^x$, $dv=\sin x\,dx$ ($v=-\cos x$):

    $$\begin{aligned}\int e^x\sin x\,dx&=-e^x\cos x+\int e^x\cos x\,dx\\[6pt]&=-e^x\cos x+I\end{aligned}$$

    Substituïm i aïllem $I$:

    $$\begin{gathered}I=e^x\sin x+e^x\cos x-I\\[6pt]\Rightarrow\ I=\frac{e^x(\sin x+\cos x)}{2}+C\end{gathered}$$

    **c)** $u=(\ln x)^2$, $dv=dx$; $du=\dfrac{2\ln x}{x}\,dx$, $v=x$:

    $$\begin{aligned}\int(\ln x)^2\,dx&=x(\ln x)^2-2\int\ln x\,dx\\[6pt]&=x(\ln x)^2-2x\ln x+2x+C\end{aligned}$$

    Hem fet servir que $\displaystyle\int\ln x\,dx=x\ln x-x+C$ (exercici 6).

### Exercici 36

Calcula:

- **a)** $\displaystyle\int_0^\pi x\sin x\,dx$
- **b)** $\displaystyle\int_1^ex\ln x\,dx$
- **c)** L'àrea de la regió limitada per la gràfica de $f(x)=x\,e^x$, per a $x\geq0$, l'eix d'abscisses i la recta $x=1$.

??? note "Mostra la solució"

    Primer busquem una primitiva per parts i després apliquem Barrow.

    **a)** $u=x$, $dv=\sin x\,dx$: una primitiva és $-x\cos x+\sin x$.

    $$\begin{aligned}\int_0^\pi x\sin x\,dx&=\Big[-x\cos x+\sin x\Big]_0^\pi\\[6pt]&=(\pi+0)-0=\pi\end{aligned}$$

    **b)** $u=\ln x$, $dv=x\,dx$: una primitiva és $\dfrac{x^2\ln x}{2}-\dfrac{x^2}{4}$.

    $$\begin{aligned}\int_1^ex\ln x\,dx&=\left(\frac{e^2}{2}-\frac{e^2}{4}\right)-\left(0-\frac14\right)=\frac{e^2+1}{4}\\[6pt]&\approx2{,}10\end{aligned}$$

    **c)** Per a $x\geq0$, $x\,e^x\geq0$, i l'àrea és la integral. Amb $u=x$, $dv=e^x\,dx$, una primitiva és $x\,e^x-e^x$:

    $$A=\int_0^1x\,e^x\,dx=\Big[x\,e^x-e^x\Big]_0^1=0-(-1)=1\ \text{u}^2$$

### Exercici 37

Calcula les integrals racionals següents:

| | |
|:--|:--|
| **a)** $\displaystyle\int\dfrac{2x+3}{x^2+3x}\,dx$ | **b)** $\displaystyle\int\dfrac{1}{x^2-4}\,dx$ |
| **c)** $\displaystyle\int\dfrac{x+7}{x^2+x-6}\,dx$ | **d)** $\displaystyle\int\dfrac{x-1}{x+1}\,dx$ |
| **e)** $\displaystyle\int\dfrac{2x+1}{(x-1)^2}\,dx$ | **f)** $\displaystyle\int\dfrac{x^2}{x+1}\,dx$ |

??? note "Mostra la solució"

    **a)** El numerador és la derivada del denominador: és **logarítmica**.

    $$\int\frac{2x+3}{x^2+3x}\,dx=\ln\left|x^2+3x\right|+C$$

    **b)** $x^2-4=(x-2)(x+2)$, arrels simples:

    $$\begin{gathered}\frac{1}{x^2-4}=\frac{A}{x-2}+\frac{B}{x+2}\\[6pt]\Rightarrow\ 1=A(x+2)+B(x-2)\end{gathered}$$

    Amb $x=2$: $A=\dfrac14$. Amb $x=-2$: $B=-\dfrac14$. Per tant:

    $$\int\frac{1}{x^2-4}\,dx=\frac14\ln|x-2|-\frac14\ln|x+2|+C$$

    **c)** $x^2+x-6=(x-2)(x+3)$ i $x+7=A(x+3)+B(x-2)$. Amb $x=2$: $9=5A$. Amb $x=-3$: $4=-5B$.

    $$\int\frac{x+7}{x^2+x-6}\,dx=\frac95\ln|x-2|-\frac45\ln|x+3|+C$$

    **d)** Els graus són iguals: dividim. $\dfrac{x-1}{x+1}=1-\dfrac{2}{x+1}$:

    $$\int\frac{x-1}{x+1}\,dx=x-2\ln|x+1|+C$$

    **e)** Arrel doble: $\dfrac{2x+1}{(x-1)^2}=\dfrac{A}{x-1}+\dfrac{B}{(x-1)^2}$, és a dir, $2x+1=A(x-1)+B$. Amb $x=1$: $B=3$; comparant els coeficients de $x$: $A=2$.

    $$\int\frac{2x+1}{(x-1)^2}\,dx=2\ln|x-1|-\frac{3}{x-1}+C$$

    **f)** Dividim: $x^2=(x+1)(x-1)+1$, és a dir, $\dfrac{x^2}{x+1}=x-1+\dfrac{1}{x+1}$:

    $$\int\frac{x^2}{x+1}\,dx=\frac{x^2}{2}-x+\ln|x+1|+C$$

### Exercici 38

Calcula les integrals racionals següents:

- **a)** $\displaystyle\int\dfrac{x^3+x}{x^2-1}\,dx$
- **b)** $\displaystyle\int\dfrac{3x^2+1}{x^2-x}\,dx$
- **c)** $\displaystyle\int\dfrac{1}{x^2+2x+1}\,dx$

??? note "Mostra la solució"

    **a)** Dividim: $x^3+x=x\left(x^2-1\right)+2x$. El residu és la derivada del denominador:

    $$\begin{aligned}\int\frac{x^3+x}{x^2-1}\,dx&=\int\left(x+\frac{2x}{x^2-1}\right)dx\\[6pt]&=\frac{x^2}{2}+\ln\left|x^2-1\right|+C\end{aligned}$$

    **b)** Dividim: $3x^2+1=3\left(x^2-x\right)+3x+1$. Descomponem el residu, amb $x^2-x=x(x-1)$:

    $$\begin{gathered}\frac{3x+1}{x(x-1)}=\frac Ax+\frac{B}{x-1}\\[6pt]\Rightarrow\ 3x+1=A(x-1)+Bx\end{gathered}$$

    Amb $x=0$: $A=-1$. Amb $x=1$: $B=4$. Per tant:

    $$\int\frac{3x^2+1}{x^2-x}\,dx=3x-\ln|x|+4\ln|x-1|+C$$

    **c)** $x^2+2x+1=(x+1)^2$: és una potència, no cal descompondre.

    $$\int(x+1)^{-2}\,dx=\frac{(x+1)^{-1}}{-1}+C=-\frac{1}{x+1}+C$$

### Exercici 39

Calcula les integrals definides següents:

- **a)** $\displaystyle\int_2^4\dfrac{1}{x^2-1}\,dx$
- **b)** $\displaystyle\int_0^1\dfrac{x}{x+1}\,dx$

??? note "Mostra la solució"

    **a)** $\dfrac{1}{x^2-1}=\dfrac{1/2}{x-1}-\dfrac{1/2}{x+1}$. En $[2,4]$ els dos factors són positius:

    $$\begin{aligned}\int_2^4\frac{1}{x^2-1}\,dx&=\frac12\Big[\ln(x-1)-\ln(x+1)\Big]_2^4\\[6pt]&=\frac12\left(\ln\frac35-\ln\frac13\right)\\[6pt]&=\frac12\ln\frac95\approx0{,}29\end{aligned}$$

    **b)** $\dfrac{x}{x+1}=1-\dfrac{1}{x+1}$:

    $$\begin{aligned}\int_0^1\frac{x}{x+1}\,dx&=\Big[x-\ln(x+1)\Big]_0^1=1-\ln2\\[6pt]&\approx0{,}31\end{aligned}$$
