# Recta tangent

Exercicis 8–16. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> La recta tangent a $y=f(x)$ en $x=a$ és $y-f(a)=f'(a)(x-a)$. Si la tangent té pendent $m$, l'angle $\alpha$ que forma amb l'eix $OX$ compleix $m=\tan\alpha$.

### Exercici 8

Calcula l'equació de la **recta tangent** en el punt d'abscissa indicat. En els apartats **a)** i **f)**, calcula també l'angle que forma la tangent amb l'eix $OX$.

| | |
|:--|:--|
| **a)** $f(x)=x^2$ en $x=6$ | **b)** $f(x)=\sin x$ en $x=\pi$ |
| **c)** $f(x)=x^2-5x+6$ en $x=1$ | **d)** $f(x)=\dfrac1x$ en $x=2$ |
| **e)** $f(x)=\ln(3x-1)$ en $x=1$ | **f)** $f(x)=e^{2x}$ en $x=0$ |

??? note "Mostra la solució"

    En cada cas calculem $f(a)$ i $f'(a)$ i substituïm a $y-f(a)=f'(a)(x-a)$.

    **a)** $f(6)=36$, $f'(x)=2x$, $f'(6)=12$: $\ y-36=12(x-6)$, és a dir, $y=12x-36$. L'angle és $\alpha=\arctan12\approx85{,}24^\circ$.

    **b)** $f(\pi)=0$, $f'(x)=\cos x$, $f'(\pi)=-1$: $\ y=-(x-\pi)$, és a dir, $y=-x+\pi$.

    **c)** $f(1)=2$, $f'(x)=2x-5$, $f'(1)=-3$: $\ y-2=-3(x-1)$, és a dir, $y=-3x+5$.

    **d)** $f(2)=\dfrac12$, $f'(x)=-\dfrac{1}{x^2}$, $f'(2)=-\dfrac14$: $\ y-\dfrac12=-\dfrac14(x-2)$, és a dir, $y=-\dfrac14\,x+1$.

    **e)** $f(1)=\ln2$, $f'(x)=\dfrac{3}{3x-1}$, $f'(1)=\dfrac32$: $\ y=\dfrac32\,(x-1)+\ln2$.

    **f)** $f(0)=1$, $f'(x)=2e^{2x}$, $f'(0)=2$: $\ y=2x+1$. L'angle és $\alpha=\arctan2\approx63{,}43^\circ$.

### Exercici 9

Troba el punt de la corba amb l'**ordenada** indicada i l'equació de la tangent en aquest punt:

- **a)** $f(x)=x\sqrt x$, en el punt d'ordenada $y=27$
- **b)** $f(x)=\sqrt{x+2}$, en el punt d'ordenada $y=3$
- **c)** $f(x)=\dfrac{x-1}{x+1}$, en el punt d'ordenada $y=\dfrac12$

??? note "Mostra la solució"

    Ara la incògnita és l'abscissa: primer resolem $f(x)=y$ i després fem com a l'exercici anterior.

    **a)** $x\sqrt x=x^{3/2}=27\ \Rightarrow\ x=27^{2/3}=9$. Com que $f'(x)=\dfrac32\sqrt x$, $f'(9)=\dfrac92$:

    $$y-27=\frac92\,(x-9)\quad\Leftrightarrow\quad y=\frac92\,x-\frac{27}{2}$$

    **b)** $\sqrt{x+2}=3\ \Rightarrow\ x=7$. Com que $f'(x)=\dfrac{1}{2\sqrt{x+2}}$, $f'(7)=\dfrac16$: $\ y=3+\dfrac16\,(x-7)=\dfrac16\,x+\dfrac{11}{6}$.

    **c)** $\dfrac{x-1}{x+1}=\dfrac12\ \Rightarrow\ 2x-2=x+1\ \Rightarrow\ x=3$. Com que $f'(x)=\dfrac{2}{(x+1)^2}$, $f'(3)=\dfrac18$: $\ y=\dfrac12+\dfrac18\,(x-3)=\dfrac18\,x+\dfrac18$.

### Exercici 10

- **a)** Troba els punts de la gràfica de $f(x)=x^4-2x^2$ en què la tangent és **horitzontal**.
- **b)** Comprova, amb la definició de derivada, que la gràfica de $g(x)=\sqrt[3]{x}$ té una tangent **vertical** en $x=0$.

??? note "Mostra la solució"

    **a)** Tangent horitzontal $\Leftrightarrow$ $f'(x)=0$:

    $$\begin{gathered}f'(x)=4x^3-4x=4x\,(x-1)(x+1)=0\\[6pt]\Leftrightarrow\quad x=0,\ x=1,\ x=-1\end{gathered}$$

    Les ordenades són $f(0)=0$ i $f(\pm1)=1-2=-1$. Els punts són $(0,0)$, $(1,-1)$ i $(-1,-1)$.

    **b)** El quocient incremental en $0$ és

    $$\frac{g(h)-g(0)}{h}=\frac{\sqrt[3]{h}}{h}=\frac{1}{\sqrt[3]{h^2}}\ \xrightarrow[h\to0]{}\ +\infty$$

    El pendent de les secants creix sense límit: $g$ no és derivable en $0$, però la gràfica hi té la **tangent vertical** $x=0$.

### Exercici 11

- **a)** Troba la recta tangent a $f(x)=x^2-5x+6$ que és **paral·lela** a la recta $y=x$.
- **b)** Troba la recta tangent a $g(x)=x^3-x^2$ que és **paral·lela** a la recta $x+3y=0$.

??? note "Mostra la solució"

    Paral·leles $\Leftrightarrow$ mateix pendent. Busquem on la derivada val el pendent de la recta donada.

    **a)** La recta $y=x$ té pendent $1$: $\ f'(x)=2x-5=1\ \Rightarrow\ x=3$. Com que $f(3)=0$, la tangent és $y=x-3$.

    **b)** La recta $x+3y=0$ és $y=-\dfrac13\,x$, de pendent $-\dfrac13$:

    $$\begin{gathered}3x^2-2x=-\frac13\quad\Leftrightarrow\quad9x^2-6x+1=0\\[6pt]\Leftrightarrow\quad(3x-1)^2=0\quad\Leftrightarrow\quad x=\frac13\end{gathered}$$

    $g\left(\frac13\right)=\dfrac{1}{27}-\dfrac19=-\dfrac{2}{27}$. La tangent és

    $$y+\frac{2}{27}=-\frac13\left(x-\frac13\right)\quad\Leftrightarrow\quad y=-\frac13\,x+\frac{1}{27}$$

### Exercici 12

Troba els punts de la gràfica de $f(x)=\dfrac{x-1}{x+1}$ en què la tangent és **perpendicular** a la recta $y=-2x-3$, i escriu l'equació de cada tangent.

??? note "Mostra la solució"

    La recta donada té pendent $-2$. Una perpendicular té pendent $m'=-\dfrac{1}{-2}=\dfrac12$. Busquem on $f'(x)=\dfrac12$:

    $$\begin{gathered}\frac{2}{(x+1)^2}=\frac12\quad\Leftrightarrow\quad(x+1)^2=4\\[6pt]\Leftrightarrow\quad x=1\ \text{ o }\ x=-3\end{gathered}$$

    * En $x=1$: $f(1)=0$ i la tangent és $y=\dfrac12\,(x-1)$.
    * En $x=-3$: $f(-3)=\dfrac{-4}{-2}=2$ i la tangent és $y=2+\dfrac12\,(x+3)=\dfrac12\,x+\dfrac72$.

### Exercici 13

Calcula la recta tangent i la recta **normal** a la corba en el punt indicat:

- **a)** $f(x)=\sin x+\cos x$ en $x=0$
- **b)** $g(x)=x^2+2x$ en $x=-1$

??? note "Mostra la solució"

    La normal és perpendicular a la tangent: si la tangent té pendent $m\neq0$, la normal té pendent $-\dfrac1m$.

    **a)** $f(0)=1$, $f'(x)=\cos x-\sin x$, $f'(0)=1$. Tangent: $y=x+1$. Normal (pendent $-1$): $y=-x+1$.

    **b)** $g(-1)=-1$, $g'(x)=2x+2$, $g'(-1)=0$. La tangent és horitzontal, $y=-1$, i la normal és la recta **vertical** $x=-1$.

### Exercici 14

- **a)** Troba les rectes tangents a $f(x)=x^3-3x$ que **passen pel punt** $P(0,2)$.
- **b)** Troba les rectes tangents a $g(x)=x^2$ que passen pel punt $Q(0,-1)$.

??? note "Mostra la solució"

    El punt donat **no** és de la corba, de manera que no en coneixem el punt de tangència. L'anomenem $a$, escrivim la tangent en $a$ i imposem que passi pel punt.

    **a)** La tangent en $a$ és $y=\left(a^3-3a\right)+\left(3a^2-3\right)(x-a)$. Imposem que passi per $(0,2)$:

    $$\begin{gathered}2=a^3-3a-3a^3+3a=-2a^3\\[6pt]\Rightarrow\quad a^3=-1\quad\Rightarrow\quad a=-1\end{gathered}$$

    Com que $f(-1)=2$ i $f'(-1)=0$, hi ha **una sola tangent**: la recta horitzontal $y=2$.

    **b)** La tangent en $a$ és $y=a^2+2a(x-a)=2ax-a^2$. Passa per $(0,-1)$ si $-a^2=-1$, és a dir, $a=\pm1$. Hi ha **dues tangents**: $y=2x-1$ i $y=-2x-1$.

### Exercici 15

Fes servir la recta tangent per aproximar:

- **a)** $\sqrt{1{,}08}$, a partir de la tangent a $f(x)=\sqrt x$ en $x=1$.
- **b)** $e^{0{,}05}$, a partir de la tangent a $g(x)=e^x$ en $x=0$.

Compara-ho amb el valor de la calculadora.

??? note "Mostra la solució"

    Fem servir $f(a+h)\approx f(a)+f'(a)\cdot h$.

    **a)** $f(1)=1$ i $f'(1)=\dfrac12$: $\ \sqrt{1{,}08}\approx1+\dfrac12\cdot0{,}08=1{,}04$. La calculadora dona $1{,}0392\ldots$

    **b)** $g(0)=1$ i $g'(0)=1$: $\ e^{0{,}05}\approx1+0{,}05=1{,}05$. La calculadora dona $1{,}0513\ldots$

    En tots dos casos l'error és inferior a dues mil·lèsimes, perquè $h$ és petit.

### Exercici 16

- **a)** Troba $k$ perquè la tangent a $f(x)=x^3-5x^2+kx-1$ en $x=1$ sigui horitzontal, i escriu-ne l'equació.
- **b)** La funció $g(x)=x^4+bx^2+c$ és tangent a l'eix $OX$ a l'origen, i les seves tangents en $x=\pm1$ són paral·leles a l'eix $OX$. Troba $b$ i $c$.

??? note "Mostra la solució"

    **a)** $f'(x)=3x^2-10x+k$ i $f'(1)=k-7=0\ \Rightarrow\ k=7$. Aleshores $f(1)=1-5+7-1=2$ i la tangent és $y=2$.

    **b)** Que sigui tangent a l'eix $OX$ a l'origen vol dir que passa per $(0,0)$ i que hi té tangent horitzontal. De $g(0)=c=0$ obtenim $c=0$ (i $g'(0)=0$ es compleix sempre). Tangents horitzontals en $x=\pm1$:

    $$\begin{gathered}g'(x)=4x^3+2bx\\[6pt]g'(1)=4+2b=0\quad\Rightarrow\quad b=-2\end{gathered}$$

    Per simetria, $g'(-1)=0$ també. La funció és $g(x)=x^4-2x^2$, la de l'exercici 10.
