# Regla de L'Hôpital

Exercicis 51–55. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Abans de cada aplicació de la regla, **comprova** que el límit és una indeterminació $\dfrac00$ o $\dfrac{\infty}{\infty}$.

### Exercici 51

Calcula els límits següents:

| | |
|:--|:--|
| **a)** $\lim\limits_{x\to0}\dfrac{e^x-1}{x}$ | **b)** $\lim\limits_{x\to0}\dfrac{\sin 3x}{x}$ |
| **c)** $\lim\limits_{x\to1}\dfrac{\ln x}{x-1}$ | **d)** $\lim\limits_{x\to0}\dfrac{1-\cos x}{x^2}$ |

??? note "Mostra la solució"

    Tots quatre són del tipus $\dfrac00$.

    **a)** $\lim\limits_{x\to0}\dfrac{e^x-1}{x}=\lim\limits_{x\to0}\dfrac{e^x}{1}=1$. És a dir, per a $x$ petit, $e^x\approx1+x$.

    **b)** $\lim\limits_{x\to0}\dfrac{\sin3x}{x}=\lim\limits_{x\to0}\dfrac{3\cos3x}{1}=3$.

    **c)** $\lim\limits_{x\to1}\dfrac{\ln x}{x-1}=\lim\limits_{x\to1}\dfrac{1/x}{1}=1$.

    **d)** Cal aplicar la regla dues vegades:

    $$\lim_{x\to0}\frac{1-\cos x}{x^2}\overset{\left(\frac00\right)}{=}\lim_{x\to0}\frac{\sin x}{2x}\overset{\left(\frac00\right)}{=}\lim_{x\to0}\frac{\cos x}{2}=\frac12$$

### Exercici 52

Calcula els límits següents quan $x\to+\infty$ i interpreta'ls en termes de comparació d'infinits:

| | |
|:--|:--|
| **a)** $\lim\limits_{x\to+\infty}\dfrac{\ln x}{\sqrt x}$ | **b)** $\lim\limits_{x\to+\infty}\dfrac{e^x}{x^3}$ |
| **c)** $\lim\limits_{x\to+\infty}\dfrac{(\ln x)^2}{x}$ | |

??? note "Mostra la solució"

    Tots tres són del tipus $\dfrac{\infty}{\infty}$.

    **a)** $\lim\limits_{x\to+\infty}\dfrac{\ln x}{\sqrt x}=\lim\limits_{x\to+\infty}\dfrac{1/x}{\frac{1}{2\sqrt x}}=\lim\limits_{x\to+\infty}\dfrac{2\sqrt x}{x}=\lim\limits_{x\to+\infty}\dfrac{2}{\sqrt x}=0$. L'arrel creix més de pressa que el logaritme.

    **b)** Aplicant la regla tres vegades, sempre amb $\dfrac{\infty}{\infty}$:

    $$\begin{aligned}\lim_{x\to+\infty}\frac{e^x}{x^3}&=\lim_{x\to+\infty}\frac{e^x}{3x^2}=\lim_{x\to+\infty}\frac{e^x}{6x}\\[6pt]&=\lim_{x\to+\infty}\frac{e^x}{6}=+\infty\end{aligned}$$

    L'exponencial creix més de pressa que qualsevol potència.

    **c)** Dues vegades:

    $$\begin{aligned}\lim_{x\to+\infty}\frac{(\ln x)^2}{x}&=\lim_{x\to+\infty}\frac{2\ln x\cdot\frac1x}{1}=\lim_{x\to+\infty}\frac{2\ln x}{x}\\[6pt]&=\lim_{x\to+\infty}\frac{2/x}{1}=0\end{aligned}$$

    Fins i tot el quadrat del logaritme creix més a poc a poc que $x$.

### Exercici 53

Calcula els límits següents, que són indeterminacions del tipus $0\cdot\infty$:

- **a)** $\lim\limits_{x\to0^+}x^2\ln x$
- **b)** $\lim\limits_{x\to+\infty}x\,e^{-x}$

??? note "Mostra la solució"

    **a)** Escrivim el producte com un quocient $\dfrac{\infty}{\infty}$:

    $$\begin{aligned}\lim_{x\to0^+}x^2\ln x&=\lim_{x\to0^+}\frac{\ln x}{1/x^2}=\lim_{x\to0^+}\frac{1/x}{-2/x^3}\\[6pt]&=\lim_{x\to0^+}\left(-\frac{x^2}{2}\right)=0\end{aligned}$$

    **b)** $\lim\limits_{x\to+\infty}x\,e^{-x}=\lim\limits_{x\to+\infty}\dfrac{x}{e^x}=\lim\limits_{x\to+\infty}\dfrac{1}{e^x}=0$.

### Exercici 54

Un alumne ha calculat aquest límit així:

$$\lim_{x\to0}\frac{x+\sin x}{x+\cos x}=\lim_{x\to0}\frac{1+\cos x}{1-\sin x}=\frac{2}{1}=2$$

On és l'error? Quin és el valor correcte del límit?

??? note "Mostra la solució"

    Substituint, el numerador val $0+\sin0=0$ i el denominador, $0+\cos0=1$: el límit **no és indeterminat** i val directament $\dfrac01=0$.

    L'error és aplicar la regla de L'Hôpital sense comprovar abans que hi ha una indeterminació $\dfrac00$ o $\dfrac{\infty}{\infty}$. Fora d'aquests casos, la regla dona resultats falsos.

### Exercici 55

Troba les asímptotes horitzontals de la funció $f(x)=(x+1)\,e^{-x}$.

??? note "Mostra la solució"

    * Quan $x\to+\infty$: $(x+1)\to+\infty$ i $e^{-x}\to0$, una indeterminació $0\cdot\infty$.

    $$\lim_{x\to+\infty}(x+1)\,e^{-x}=\lim_{x\to+\infty}\frac{x+1}{e^x}=\lim_{x\to+\infty}\frac{1}{e^x}=0$$

    Hi ha una **asímptota horitzontal** $y=0$ a $+\infty$.

    * Quan $x\to-\infty$: $(x+1)\to-\infty$ i $e^{-x}\to+\infty$. No hi ha indeterminació: el producte tendeix a $-\infty$, i no hi ha asímptota horitzontal per aquest costat.
