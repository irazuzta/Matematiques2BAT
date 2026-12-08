# Monotonia i extrems

Exercicis 24–30. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

### Exercici 24

Estudia els intervals de creixement i de decreixement i els extrems relatius de les funcions següents:

| | |
|:--|:--|
| **a)** $f(x)=x^3-12x+6$ | **b)** $f(x)=x^4-2x^2$ |
| **c)** $f(x)=\dfrac{x}{x-1}$ | **d)** $f(x)=\dfrac{2x}{x^2+1}$ |
| **e)** $f(x)=e^x-x$ | **f)** $f(x)=\dfrac x2-\ln x$ |
| **g)** $f(x)=x\,e^x$ | **h)** $f(x)=\sqrt x-x$ |

??? note "Mostra la solució"

    En cada cas: domini, derivada factoritzada, punts crítics i signe de $f'$ en cada interval.

    **a)** $f'(x)=3x^2-12=3(x-2)(x+2)$. Creixent en $(-\infty,-2)\cup(2,+\infty)$ i decreixent en $(-2,2)$. **Màxim** en $(-2,22)$ i **mínim** en $(2,-10)$.

    **b)** $f'(x)=4x^3-4x=4x(x-1)(x+1)$.

    | Interval | Signe de $f'$ | $f$ |
    |:--|:--|:--|
    | $(-\infty,-1)$ | $-$ | $\searrow$ |
    | $(-1,0)$ | $+$ | $\nearrow$ |
    | $(0,1)$ | $-$ | $\searrow$ |
    | $(1,+\infty)$ | $+$ | $\nearrow$ |

    **Mínims** en $(-1,-1)$ i $(1,-1)$, i **màxim** en $(0,0)$.

    **c)** Domini: $\mathbb{R}\setminus\{1\}$. $f'(x)=\dfrac{(x-1)-x}{(x-1)^2}=\dfrac{-1}{(x-1)^2}<0$. Decreixent en $(-\infty,1)$ i en $(1,+\infty)$; no té extrems.

    **d)** $f'(x)=\dfrac{2\left(x^2+1\right)-2x\cdot2x}{\left(x^2+1\right)^2}=\dfrac{2\left(1-x^2\right)}{\left(x^2+1\right)^2}$. El signe és el de $1-x^2$: decreixent en $(-\infty,-1)\cup(1,+\infty)$ i creixent en $(-1,1)$. **Mínim** en $(-1,-1)$ i **màxim** en $(1,1)$.

    **e)** $f'(x)=e^x-1$, que s'anul·la en $x=0$, és negativa si $x<0$ i positiva si $x>0$. Decreixent en $(-\infty,0)$ i creixent en $(0,+\infty)$. **Mínim** en $(0,1)$.

    **f)** Domini: $(0,+\infty)$. $f'(x)=\dfrac12-\dfrac1x=\dfrac{x-2}{2x}$. Decreixent en $(0,2)$ i creixent en $(2,+\infty)$. **Mínim** en $(2,\,1-\ln2)$.

    **g)** $f'(x)=e^x+x\,e^x=(x+1)\,e^x$. Com que $e^x>0$, el signe és el de $x+1$. Decreixent en $(-\infty,-1)$ i creixent en $(-1,+\infty)$. **Mínim** en $\left(-1,-\dfrac1e\right)$.

    **h)** Domini: $[0,+\infty)$. $f'(x)=\dfrac{1}{2\sqrt x}-1=\dfrac{1-2\sqrt x}{2\sqrt x}$, que s'anul·la si $\sqrt x=\dfrac12$, és a dir, $x=\dfrac14$. Creixent en $\left(0,\dfrac14\right)$ i decreixent en $\left(\dfrac14,+\infty\right)$. **Màxim** en $\left(\dfrac14,\dfrac14\right)$.

### Exercici 25

Estudia la monotonia de la funció següent, amb atenció especial al punt $x=1$:

$$f(x)=\begin{cases}x^2-4x+5, & x\le1\\[4pt] \dfrac2x, & x>1\end{cases}$$

- **a)** Estudia la monotonia per a $x<1$ i per a $x>1$.
- **b)** Estudia la continuïtat i la derivabilitat en $x=1$.
- **c)** Té algun extrem relatiu? Resumeix els intervals de creixement i de decreixement.

??? note "Mostra la solució"

    **a)** Per a $x<1$, $f'(x)=2x-4<0$ (perquè $x<1<2$): decreixent. Per a $x>1$, $f'(x)=-\dfrac{2}{x^2}<0$: decreixent.

    **b)** $f(1)=1-4+5=2$ i $\lim\limits_{x\to1^+}\dfrac2x=2$: és contínua. Les derivades laterals són $f'(1^-)=2-4=-2$ i $f'(1^+)=-2$: coincideixen, i $f$ és **derivable** en $x=1$ amb $f'(1)=-2$.

    **c)** $f$ és decreixent a l'esquerra i a la dreta d'$1$ i contínua en $1$: és **decreixent a tot** $\mathbb{R}$. No té cap extrem relatiu, i $x=1$ no és un punt angulós.

### Exercici 26

Considera la funció $f(x)=2x^3+x-5$.

- **a)** Demostra que és creixent a tot $\mathbb{R}$.
- **b)** Justifica que totes les rectes tangents a la gràfica formen amb l'eix $OX$ un angle de $45^\circ$ o més.

??? note "Mostra la solució"

    **a)** $f'(x)=6x^2+1$. Com que $6x^2\ge0$, tenim $f'(x)\ge1>0$ per a tot $x$: la funció és estrictament **creixent** a tot $\mathbb{R}$.

    **b)** El pendent de la tangent en $x$ és $m=\tan\alpha=f'(x)\ge1$. Com que $\tan45^\circ=1$ i la tangent és creixent entre $0^\circ$ i $90^\circ$, tenim $\alpha\ge45^\circ$. L'angle mínim, $45^\circ$, correspon a la tangent en $x=0$.

### Exercici 27

Demostra que l'equació $x^5+2x+1=0$ té **exactament una** solució real, i troba un interval de longitud $1$ que la contingui.

??? note "Mostra la solució"

    Sigui $f(x)=x^5+2x+1$. Hi ha dues coses a demostrar:

    * **Com a mínim una solució.** $f$ és contínua, $f(-1)=-1-2+1=-2<0$ i $f(0)=1>0$. Pel teorema de Bolzano, hi ha una solució a l'interval $(-1,0)$.
    * **Com a molt una solució.** $f'(x)=5x^4+2>0$ per a tot $x$: $f$ és estrictament creixent, i una funció estrictament creixent no pot prendre el valor $0$ dues vegades.

    Per tant, hi ha **exactament una** solució, que és a l'interval $(-1,0)$.

### Exercici 28

Troba $a$ i $b$ perquè $f(x)=x^3+ax+b$ tingui un extrem relatiu en el punt $(1,0)$. És un màxim o un mínim?

??? note "Mostra la solució"

    * Extrem en $x=1$: $\ f'(x)=3x^2+a$, i $f'(1)=3+a=0\ \Rightarrow\ a=-3$.
    * Passa per $(1,0)$: $\ f(1)=1-3+b=0\ \Rightarrow\ b=2$.

    La funció és $f(x)=x^3-3x+2$. Com que $f''(x)=6x$ i $f''(1)=6>0$, en $(1,0)$ hi ha un **mínim relatiu**.

### Exercici 29

Troba el valor de $k$ perquè la funció $f(x)=\dfrac{e^x}{x+k}$ tingui un punt crític en $x=2$. Classifica'l.

??? note "Mostra la solució"

    $$f'(x)=\frac{e^x(x+k)-e^x}{(x+k)^2}=\frac{e^x\,(x+k-1)}{(x+k)^2}$$

    Com que $e^x>0$, l'únic punt crític és $x=1-k$. Perquè sigui $x=2$: $\ 1-k=2\ \Rightarrow\ k=-1$.

    Amb $k=-1$, $f(x)=\dfrac{e^x}{x-1}$ i el signe de $f'$ és el de $x-2$ (fora de $x=1$): negatiu a l'esquerra de $2$ i positiu a la dreta. Hi ha un **mínim relatiu** en $\left(2,e^2\right)$.

### Exercici 30

Troba el màxim i el mínim **absoluts** de $f(x)=x^3-3x^2+1$ a l'interval $[-1,4]$.

??? note "Mostra la solució"

    $f$ és contínua en $[-1,4]$. Punts crítics: $f'(x)=3x^2-6x=3x(x-2)=0\ \Leftrightarrow\ x=0$ o $x=2$, tots dos dins de l'interval. Comparem els valors:

    | $x$ | $f(x)$ |
    |:--|:--|
    | $-1$ (extrem de l'interval) | $-3$ |
    | $0$ (punt crític) | $1$ |
    | $2$ (punt crític) | $-3$ |
    | $4$ (extrem de l'interval) | $17$ |

    El **màxim absolut** és $17$, en $x=4$, i el **mínim absolut** és $-3$, que s'assoleix en $x=-1$ i en $x=2$.
