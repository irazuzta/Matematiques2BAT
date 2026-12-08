# Primitives immediates

Exercicis 1–7. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> En totes les integrals indefinides, $C$ és una constant real arbitrària. Comprova cada resultat **derivant-lo**: has de tornar a la funció de partida.

### Exercici 1

Calcula les integrals següents aplicant la **linealitat** i la regla de la potència:

| | |
|:--|:--|
| **a)** $\displaystyle\int\left(3x^4-5x^2+7x-2\right)dx$ | **b)** $\displaystyle\int\left(\dfrac{x^3}{2}-4x^2+\dfrac13\right)dx$ |
| **c)** $\displaystyle\int\left(7x^3-3x^6\right)dx$ | **d)** $\displaystyle\int\left(\dfrac12x^2+2x+2\right)dx$ |
| **e)** $\displaystyle\int(2x+1)(x-3)\,dx$ | **f)** $\displaystyle\int(3x-2)^2\,dx$ |

??? note "Mostra la solució"

    Integrem terme a terme amb $\displaystyle\int x^n\,dx=\dfrac{x^{n+1}}{n+1}+C$. Els productes i les potències de binomis s'han de **desenvolupar primer**: no hi ha regla del producte per a integrals.

    **a)** $\dfrac{3x^5}{5}-\dfrac{5x^3}{3}+\dfrac{7x^2}{2}-2x+C$.

    **b)** $\dfrac{x^4}{8}-\dfrac{4x^3}{3}+\dfrac{x}{3}+C$.

    **c)** $\dfrac{7x^4}{4}-\dfrac{3x^7}{7}+C$.

    **d)** $\dfrac{x^3}{6}+x^2+2x+C$.

    **e)** $(2x+1)(x-3)=2x^2-5x-3$, i per tant:

    $$\int(2x+1)(x-3)\,dx=\frac{2x^3}{3}-\frac{5x^2}{2}-3x+C$$

    **f)** $(3x-2)^2=9x^2-12x+4$, i per tant:

    $$\int(3x-2)^2\,dx=3x^3-6x^2+4x+C$$

### Exercici 2

Escriu cada integrand com una **potència de $x$** i calcula la integral:

| | |
|:--|:--|
| **a)** $\displaystyle\int\dfrac{1}{x^8}\,dx$ | **b)** $\displaystyle\int\dfrac{4}{5x^2}\,dx$ |
| **c)** $\displaystyle\int\left(\dfrac{5}{x^4}-\dfrac{2}{x^2}\right)dx$ | **d)** $\displaystyle\int\sqrt[3]{x^4}\,dx$ |
| **e)** $\displaystyle\int\dfrac{2}{\sqrt[3]{x^2}}\,dx$ | **f)** $\displaystyle\int\left(\sqrt[3]{x^2}+4\sqrt x\right)dx$ |
| **g)** $\displaystyle\int\dfrac{x\sqrt[3]{x^2}}{\sqrt[6]{x^5}}\,dx$ | |

??? note "Mostra la solució"

    Fem servir $\dfrac{1}{x^n}=x^{-n}$ i $\sqrt[n]{x^m}=x^{m/n}$. La regla de la potència val per a qualsevol exponent $n\neq-1$.

    **a)** $\displaystyle\int x^{-8}\,dx=\dfrac{x^{-7}}{-7}+C=-\dfrac{1}{7x^7}+C$.

    **b)** $\displaystyle\dfrac45\int x^{-2}\,dx=\dfrac45\cdot\dfrac{x^{-1}}{-1}+C=-\dfrac{4}{5x}+C$.

    **c)** $\displaystyle\int\left(5x^{-4}-2x^{-2}\right)dx=\dfrac{5x^{-3}}{-3}-\dfrac{2x^{-1}}{-1}+C=-\dfrac{5}{3x^3}+\dfrac2x+C$.

    **d)** $\displaystyle\int x^{4/3}\,dx=\dfrac{x^{7/3}}{7/3}+C=\dfrac37\sqrt[3]{x^7}+C$.

    **e)** $\displaystyle\int2x^{-2/3}\,dx=2\cdot\dfrac{x^{1/3}}{1/3}+C=6\sqrt[3]{x}+C$.

    **f)** $\displaystyle\int\left(x^{2/3}+4x^{1/2}\right)dx=\dfrac35x^{5/3}+\dfrac83x^{3/2}+C=\dfrac35\sqrt[3]{x^5}+\dfrac83\sqrt{x^3}+C$.

    **g)** Primer simplifiquem l'integrand sumant i restant exponents:

    $$\frac{x\cdot x^{2/3}}{x^{5/6}}=x^{1+\frac23-\frac56}=x^{5/6}$$

    $$\int x^{5/6}\,dx=\frac{x^{11/6}}{11/6}+C=\frac{6}{11}\sqrt[6]{x^{11}}+C$$

### Exercici 3

Fes les **operacions prèvies** necessàries (dividir terme a terme, desenvolupar) i calcula:

| | |
|:--|:--|
| **a)** $\displaystyle\int\dfrac{3x^3-2x+5}{x^2}\,dx$ | **b)** $\displaystyle\int\dfrac{x^2-1}{\sqrt x}\,dx$ |
| **c)** $\displaystyle\int\left(x+\dfrac1x\right)^2dx$ | **d)** $\displaystyle\int\dfrac{x^3-x^2+x-1}{x}\,dx$ |
| **e)** $\displaystyle\int\left(x^2-3\right)\left(x^2+3x-1\right)dx$ | |

??? note "Mostra la solució"

    **a)** Dividim cada terme del numerador per $x^2$:

    $$\int\left(3x-\frac2x+\frac{5}{x^2}\right)dx=\frac{3x^2}{2}-2\ln|x|-\frac5x+C$$

    Fixa't que el terme $\dfrac2x$ no segueix la regla de la potència: dona un **logaritme**.

    **b)** $\dfrac{x^2-1}{\sqrt x}=x^{3/2}-x^{-1/2}$:

    $$\begin{aligned}\int\left(x^{3/2}-x^{-1/2}\right)dx&=\frac25x^{5/2}-2x^{1/2}+C\\[6pt]&=\frac25\sqrt{x^5}-2\sqrt x+C\end{aligned}$$

    **c)** Desenvolupem el quadrat: $\left(x+\dfrac1x\right)^2=x^2+2+\dfrac{1}{x^2}$.

    $$\int\left(x^2+2+x^{-2}\right)dx=\frac{x^3}{3}+2x-\frac1x+C$$

    **d)** $\dfrac{x^3-x^2+x-1}{x}=x^2-x+1-\dfrac1x$:

    $$\begin{aligned}&\int\left(x^2-x+1-\frac1x\right)dx\\[6pt]&\quad=\frac{x^3}{3}-\frac{x^2}{2}+x-\ln|x|+C\end{aligned}$$

    **e)** Desenvolupem el producte:

    $$\begin{aligned}&\left(x^2-3\right)\left(x^2+3x-1\right)\\[6pt]&\quad=x^4+3x^3-4x^2-9x+3\end{aligned}$$

    $$\begin{aligned}&\int\left(x^4+3x^3-4x^2-9x+3\right)dx\\[6pt]&\quad=\frac{x^5}{5}+\frac{3x^4}{4}-\frac{4x^3}{3}-\frac{9x^2}{2}+3x+C\end{aligned}$$

### Exercici 4

Calcula les integrals següents amb la **taula d'immediates** (exponencials, logaritmes, funcions trigonomètriques i inverses):

- **a)** $\displaystyle\int\dfrac{1}{3x}\,dx$
- **b)** $\displaystyle\int\left(4e^x-3\cdot2^x+\dfrac5x\right)dx$
- **c)** $\displaystyle\int\left(3\cos x-2\sin x\right)dx$
- **d)** $\displaystyle\int\left(\dfrac{2}{\cos^2x}-\left(1+\tan^2x\right)\right)dx$
- **e)** $\displaystyle\int\left(\dfrac{3}{1+x^2}-\dfrac{4}{\sqrt{1-x^2}}\right)dx$
- **f)** $\displaystyle\int\left(x^2+5^x\right)dx$
- **g)** $\displaystyle\int\left(\dfrac{1}{x^2}+\dfrac{1}{1+x^2}\right)dx$

??? note "Mostra la solució"

    **a)** $\dfrac13\displaystyle\int\dfrac1x\,dx=\dfrac13\ln|x|+C$.

    **b)** $4e^x-\dfrac{3\cdot2^x}{\ln2}+5\ln|x|+C$.

    **c)** $3\sin x+2\cos x+C$. Compte amb el signe: una primitiva de $\sin x$ és $-\cos x$.

    **d)** Com que $\dfrac{1}{\cos^2x}=1+\tan^2x$, l'integrand és $\dfrac{1}{\cos^2x}$:

    $$\int\frac{1}{\cos^2x}\,dx=\tan x+C$$

    **e)** $3\arctan x-4\arcsin x+C$.

    **f)** $\dfrac{x^3}{3}+\dfrac{5^x}{\ln5}+C$.

    **g)** $-\dfrac1x+\arctan x+C$.

### Exercici 5

Troba en cada cas la **primitiva** que compleix la condició donada:

- **a)** De totes les primitives de $f(x)=4x^3+6x^2$, la que s'anul·la en $x=1$.
- **b)** La primitiva $G$ de $g(x)=e^x-\dfrac2x$ (per a $x>0$) la gràfica de la qual passa pel punt $(1,\,e+3)$.
- **c)** La primitiva $H$ de $h(x)=3\sin x+2$ tal que $H(0)=4$.
- **d)** La funció $F$ que compleix $F'(x)=\dfrac{1}{\sqrt[4]{x}}$ i $F(1)=3$.
- **e)** La primitiva de $y=\dfrac{x^3-x^2+x-1}{x}$ (per a $x>0$) que s'anul·la en $x=1$.

??? note "Mostra la solució"

    En tots els casos calculem la família de primitives i trobem $C$ imposant la condició.

    **a)** $F(x)=x^4+2x^3+C$. Com que $F(1)=1+2+C=0$, $C=-3$:

    $$F(x)=x^4+2x^3-3$$

    **b)** $G(x)=e^x-2\ln x+C$. Com que $G(1)=e-0+C=e+3$, $C=3$:

    $$G(x)=e^x-2\ln x+3$$

    **c)** $H(x)=-3\cos x+2x+C$. Com que $H(0)=-3+C=4$, $C=7$:

    $$H(x)=-3\cos x+2x+7$$

    **d)** $F(x)=\displaystyle\int x^{-1/4}\,dx=\dfrac43x^{3/4}+C$. Com que $F(1)=\dfrac43+C=3$, $C=\dfrac53$:

    $$F(x)=\frac43\sqrt[4]{x^3}+\frac53$$

    **e)** A l'exercici 3d hem vist que les primitives són $F(x)=\dfrac{x^3}{3}-\dfrac{x^2}{2}+x-\ln x+C$. Imposem $F(1)=0$:

    $$\frac13-\frac12+1-0+C=0\ \Rightarrow\ C=-\frac56$$

    $$F(x)=\frac{x^3}{3}-\frac{x^2}{2}+x-\ln x-\frac56$$

### Exercici 6

Deriva la funció $f(x)=x\ln x-x$ i fes servir el resultat per trobar la família de **primitives de $g(x)=\ln x$**.

??? note "Mostra la solució"

    Amb la regla del producte:

    $$f'(x)=1\cdot\ln x+x\cdot\frac1x-1=\ln x$$

    Per tant $f$ és una primitiva de $\ln x$, i totes les primitives són:

    $$\int\ln x\,dx=x\ln x-x+C$$

    A l'apartat d'[integració per parts](../06_integracio_parts.md) veuràs com s'obté aquest resultat sense conèixer-lo d'abans.

### Exercici 7

Troba la funció $f$ que compleix $f''(x)=6x-2$, $f'(1)=3$ i $f(0)=1$.

??? note "Mostra la solució"

    Integrem dues vegades i ajustem una constant cada vegada.

    * **Primera integració:** $f'(x)=3x^2-2x+C_1$. Com que $f'(1)=3-2+C_1=3$, $C_1=2$, i $f'(x)=3x^2-2x+2$.
    * **Segona integració:** $f(x)=x^3-x^2+2x+C_2$. Com que $f(0)=C_2=1$:

    $$f(x)=x^3-x^2+2x+1$$

    **Comprovació:** $f''(x)=6x-2$, $f'(1)=3-2+2=3$ i $f(0)=1$.
