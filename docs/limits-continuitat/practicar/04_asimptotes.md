# Asímptotes

Exercicis 27–29. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> En una funció racional, les candidates a asímptota vertical són les arrels del denominador. Si el numerador no s'anul·la en aquell punt, és una asímptota vertical; si també s'anul·la, cal calcular el límit, perquè pot ser una discontinuïtat evitable.

### Exercici 27

Troba les **asímptotes verticals i horitzontals** de les funcions següents. Si alguna no en té o presenta una discontinuïtat evitable, indica-ho.

| | |
|:--|:--|
| **a)** $f(x)=\dfrac{3x-2}{x+4}$ | **b)** $f(x)=\dfrac{2x^2}{x^2-9}$ |
| **c)** $f(x)=\dfrac{x+1}{x^2+2}$ | **d)** $f(x)=\dfrac{x^2-4}{x-2}$ |
| **e)** $f(x)=\dfrac{5}{x-1}$ | **f)** $f(x)=\dfrac{2x^3+1}{x^2+1}$ |

??? note "Mostra la solució"

    **a)** El denominador s'anul·la en $x=-4$, i el numerador hi val $-14\neq0$: és del tipus $\dfrac{L}{0}$. Les dues expressions són del mateix grau, i el límit a l'infinit és el quocient dels coeficients principals.

    **Resposta:** asímptota vertical $x=-4$ i asímptota horitzontal $y=3$.

    **b)** El denominador s'anul·la en $x=\pm3$, i el numerador hi val $18\neq0$. Mateix grau: $\dfrac{2x^2}{x^2}\to2$.

    **Resposta:** asímptotes verticals $x=-3$ i $x=3$, i asímptota horitzontal $y=2$.

    **c)** El denominador $x^2+2$ no s'anul·la mai: no hi ha asímptotes verticals. El grau del denominador és més gran, i el límit a l'infinit és $0$.

    **Resposta:** cap asímptota vertical; asímptota horitzontal $y=0$.

    **d)** El denominador s'anul·la en $x=2$, però el numerador també: és $\dfrac00$.

    $$\lim_{x\to2}\frac{(x-2)(x+2)}{x-2}=\lim_{x\to2}(x+2)=4.$$

    El límit és finit: en $x=2$ hi ha una **discontinuïtat evitable**, no una asímptota. Com que el numerador és de grau més alt, tampoc no hi ha asímptota horitzontal.

    **Resposta:** cap asímptota vertical ni horitzontal. De fet, la gràfica és la recta $y=x+2$ sense el punt $(2,4)$.

    **e)** El denominador s'anul·la en $x=1$ i el numerador és $5\neq0$. A l'infinit, $\dfrac{5}{\pm\infty}=0$.

    **Resposta:** asímptota vertical $x=1$ i asímptota horitzontal $y=0$.

    **f)** El denominador $x^2+1$ no s'anul·la mai, i el numerador és de grau més alt, de manera que $f(x)\to\pm\infty$ a l'infinit.

    **Resposta:** cap asímptota vertical ni horitzontal. Com que el grau del numerador supera en $1$ el del denominador, té una asímptota obliqua (és $y=2x$, com veurem a l'exercici següent).

### Exercici 28

Justifica si les funcions següents tenen **asímptota obliqua** i, si és així, calcula-la:

| | |
|:--|:--|
| **a)** $f(x)=\dfrac{2x^2+3x-1}{x-1}$ | **b)** $f(x)=\dfrac{x^3}{x^2+1}$ |
| **c)** $f(x)=\dfrac{x^3+2}{x-3}$ | **d)** $f(x)=\dfrac{3x-5}{x+2}$ |
| **e)** $f(x)=\dfrac{x^2-5x+4}{x}$ | **f)** $f(x)=\dfrac{-x^2+4x+1}{2x-1}$ |

??? note "Mostra la solució"

    Una funció racional té asímptota obliqua quan el grau del numerador és **exactament una unitat** més gran que el del denominador. Aleshores calculem

    $$m=\lim_{x\to\pm\infty}\frac{f(x)}{x},\qquad n=\lim_{x\to\pm\infty}\big(f(x)-mx\big).$$

    **a)** Graus $2$ i $1$: n'hi ha. $m=\lim\dfrac{2x^2+3x-1}{x^2-x}=2$, i

    $$\begin{aligned}
    n&=\lim_{x\to\pm\infty}\frac{2x^2+3x-1-2x(x-1)}{x-1}\\[5pt]
    &=\lim_{x\to\pm\infty}\frac{5x-1}{x-1}=5.
    \end{aligned}$$

    **Resposta:** $y=2x+5$.

    **b)** Graus $3$ i $2$: n'hi ha. $m=\lim\dfrac{x^3}{x^3+x}=1$ i $n=\lim\dfrac{x^3-x\left(x^2+1\right)}{x^2+1}=\lim\dfrac{-x}{x^2+1}=0$.

    **Resposta:** $y=x$.

    **c)** Graus $3$ i $1$: la diferència és $2$. En aquest cas $m=\lim\dfrac{x^3+2}{x^2-3x}=+\infty$, que no és finit.

    **Resposta:** no té asímptota obliqua.

    **d)** Mateix grau: $\lim\dfrac{3x-5}{x+2}=3$, és a dir, té una asímptota horitzontal, $y=3$. Aleshores $m=\lim\dfrac{3x-5}{x^2+2x}=0$.

    **Resposta:** no té asímptota obliqua (té l'horitzontal $y=3$).

    **e)** Graus $2$ i $1$: n'hi ha. $m=\lim\dfrac{x^2-5x+4}{x^2}=1$ i $n=\lim\dfrac{x^2-5x+4-x^2}{x}=\lim\dfrac{-5x+4}{x}=-5$.

    **Resposta:** $y=x-5$.

    **f)** Graus $2$ i $1$: n'hi ha. $m=\lim\dfrac{-x^2+4x+1}{2x^2-x}=-\dfrac12$, i

    $$\begin{aligned}
    n&=\lim_{x\to\pm\infty}\left(\frac{-x^2+4x+1}{2x-1}+\frac x2\right)\\[5pt]
    &=\lim_{x\to\pm\infty}\frac{7x+2}{2(2x-1)}=\frac74.
    \end{aligned}$$

    **Resposta:** $y=-\dfrac12x+\dfrac74$.

    Ho podem comprovar fent la divisió: a l'apartat a), $2x^2+3x-1=(x-1)(2x+5)+4$, i el quocient és $2x+5$.

### Exercici 29

Fes un **estudi complet de les asímptotes** (verticals, horitzontals i obliqües) de les funcions següents:

| | |
|:--|:--|
| **a)** $f(x)=\dfrac{x^2-4}{x+1}$ | **b)** $f(x)=\dfrac{2x^2+1}{x^2-1}$ |
| **c)** $f(x)=\dfrac{x^3+1}{x-2}$ | **d)** $f(x)=\dfrac{x^3-1}{x^2-4}$ |
| **e)** $f(x)=\dfrac{4}{x^2+3}$ | **f)** $f(x)=\dfrac{x^3-3x}{x^2+1}$ |

??? note "Mostra la solució"

    Per a cada funció mirem: arrels del denominador (verticals), límit a l'infinit (horitzontal) i, si el grau del numerador supera en $1$ el del denominador, l'obliqua. Una funció no pot tenir alhora horitzontal i obliqua pel mateix costat.

    **a)**

    * Vertical: $x=-1$ (numerador $-3\neq0$). Laterals: $\dfrac{-3}{0^-}=+\infty$ i $\dfrac{-3}{0^+}=-\infty$.
    * Horitzontal: no, perquè $f(x)\to\pm\infty$.
    * Obliqua: $m=1$ i $n=\lim\dfrac{x^2-4-x(x+1)}{x+1}=\lim\dfrac{-x-4}{x+1}=-1$.

    **Resposta:** $x=-1$ i $y=x-1$.

    **b)**

    * Verticals: $x=-1$ i $x=1$ (numerador $3\neq0$ en tots dos).
    * Horitzontal: mateix grau, $y=2$.
    * Obliqua: no, perquè ja té horitzontal.

    **Resposta:** $x=-1$, $x=1$ i $y=2$.

    **c)**

    * Vertical: $x=2$ (numerador $9\neq0$). Laterals: $-\infty$ per l'esquerra i $+\infty$ per la dreta.
    * Horitzontal: no, perquè $f(x)\to+\infty$ pels dos costats.
    * Obliqua: no, perquè els graus difereixen en $2$.

    **Resposta:** només $x=2$.

    **d)**

    * Verticals: $x=-2$ (numerador $-9\neq0$) i $x=2$ (numerador $7\neq0$).
    * Horitzontal: no.
    * Obliqua: $m=\lim\dfrac{x^3-1}{x^3-4x}=1$ i $n=\lim\dfrac{x^3-1-x\left(x^2-4\right)}{x^2-4}=\lim\dfrac{4x-1}{x^2-4}=0$.

    **Resposta:** $x=-2$, $x=2$ i $y=x$.

    **e)**

    * Verticals: no, perquè $x^2+3$ no s'anul·la mai.
    * Horitzontal: $\dfrac{4}{+\infty}=0$, és a dir, $y=0$.

    **Resposta:** només $y=0$.

    **f)**

    * Verticals: no, perquè $x^2+1$ no s'anul·la mai.
    * Horitzontal: no.
    * Obliqua: $m=1$ i $n=\lim\dfrac{x^3-3x-x\left(x^2+1\right)}{x^2+1}=\lim\dfrac{-4x}{x^2+1}=0$.

    **Resposta:** només $y=x$.
