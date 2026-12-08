# Curvatura i punts d'inflexió

Exercicis 31–37. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Convenció: **còncava** $\smile$ si $f''>0$ i **convexa** $\frown$ si $f''<0$. Escriu sempre el símbol al costat del nom.

### Exercici 31

Estudia la curvatura i els punts d'inflexió de les funcions següents:

| | |
|:--|:--|
| **a)** $f(x)=x^3-6x^2+5$ | **b)** $f(x)=x^4-2x^2$ |
| **c)** $f(x)=\dfrac1x$ | **d)** $f(x)=x\,e^x$ |

??? note "Mostra la solució"

    **a)** $f''(x)=6x-12$, que s'anul·la en $x=2$. Convexa $\frown$ en $(-\infty,2)$ i còncava $\smile$ en $(2,+\infty)$. **Punt d'inflexió** en $(2,-11)$.

    **b)** $f'(x)=4x^3-4x$ i $f''(x)=12x^2-4=4\left(3x^2-1\right)$, que s'anul·la en $x=\pm\dfrac{1}{\sqrt3}=\pm\dfrac{\sqrt3}{3}$. Còncava $\smile$ en $\left(-\infty,-\dfrac{\sqrt3}{3}\right)\cup\left(\dfrac{\sqrt3}{3},+\infty\right)$ i convexa $\frown$ en $\left(-\dfrac{\sqrt3}{3},\dfrac{\sqrt3}{3}\right)$. Com que $x^2=\dfrac13$ en aquests punts, $f=\dfrac19-\dfrac23=-\dfrac59$. **Punts d'inflexió** en $\left(\pm\dfrac{\sqrt3}{3},-\dfrac59\right)$.

    **c)** $f''(x)=\dfrac{2}{x^3}$. Convexa $\frown$ en $(-\infty,0)$ i còncava $\smile$ en $(0,+\infty)$. La curvatura canvia en $x=0$, però **no hi ha punt d'inflexió**, perquè $0$ no és del domini.

    **d)** $f'(x)=(x+1)\,e^x$ i $f''(x)=(x+2)\,e^x$. Convexa $\frown$ en $(-\infty,-2)$ i còncava $\smile$ en $(-2,+\infty)$. **Punt d'inflexió** en $\left(-2,-\dfrac{2}{e^2}\right)$.

### Exercici 32

Considera la funció $f(x)=x^4-4x^3+10$.

- **a)** Troba els candidats a extrem relatiu ($f'(x)=0$) i a punt d'inflexió ($f''(x)=0$).
- **b)** Estudia el punt $x=0$. És un extrem? És un punt d'inflexió? Què té d'especial la tangent en aquest punt?
- **c)** Classifica la resta de punts trobats.

??? note "Mostra la solució"

    **a)** $f'(x)=4x^3-12x^2=4x^2(x-3)$: candidats a extrem $x=0$ i $x=3$. $\ f''(x)=12x^2-24x=12x(x-2)$: candidats a inflexió $x=0$ i $x=2$.

    **b)** El factor $x^2$ no canvia de signe: $f'<0$ a banda i banda de $0$, i $f$ és decreixent abans i després. En $x=0$ **no hi ha extrem**. En canvi, $f''$ passa de positiva a negativa: hi ha un **punt d'inflexió** en $(0,10)$, i com que $f'(0)=0$, la tangent hi és **horitzontal**.

    **c)** En $x=2$, $f''$ passa de negativa a positiva: **punt d'inflexió** en $(2,-6)$. En $x=3$, $f'$ passa de negativa a positiva (o bé $f''(3)=36>0$): **mínim relatiu** en $(3,-17)$.

### Exercici 33

Estudia la curvatura de $f(x)=x^3$ i de $g(x)=x^6$ al voltant de $x=0$. En tots dos casos la derivada segona s'anul·la en $0$. Hi ha punt d'inflexió?

??? note "Mostra la solució"

    * $f''(x)=6x$: negativa si $x<0$ i positiva si $x>0$. La curvatura canvia: $x=0$ **és** un punt d'inflexió.
    * $g''(x)=30x^4$: positiva a banda i banda de $0$. La funció és còncava $\smile$ a tots dos costats: $x=0$ **no és** un punt d'inflexió. De fet, és el mínim de $g$.

    Que $f''(a)=0$ és necessari però no suficient: cal que $f''$ **canviï de signe**.

### Exercici 34

Troba $a$ i $b$ perquè $f(x)=x^4+ax^3+b$ tingui un punt d'inflexió en $x=1$ i la seva gràfica passi pel punt $(1,2)$.

??? note "Mostra la solució"

    * Inflexió en $x=1$: $\ f''(x)=12x^2+6ax$, i $f''(1)=12+6a=0\ \Rightarrow\ a=-2$.
    * Passa per $(1,2)$: $\ f(1)=1-2+b=2\ \Rightarrow\ b=3$.

    **Comprovació:** $f''(x)=12x^2-12x=12x(x-1)$ canvia de signe en $x=1$, de manera que és un punt d'inflexió de veritat.

### Exercici 35

Estudia la curvatura de la funció

$$f(x)=\begin{cases}x^3, & x\le1\\[4pt] (x-1)^2+1, & x>1\end{cases}$$

- **a)** Estudia la continuïtat i la derivabilitat en $x=1$.
- **b)** Estudia la curvatura per a $x<1$ i per a $x>1$.
- **c)** Indica els punts d'inflexió. És $x=1$ un punt d'inflexió?

??? note "Mostra la solució"

    **a)** $f(1)=1$ i $\lim\limits_{x\to1^+}\left((x-1)^2+1\right)=1$: és contínua. $f'(1^-)=3\cdot1^2=3$ i $f'(1^+)=2(1-1)=0$: **no és derivable** (punt angulós).

    **b)** Per a $x<1$, $f''(x)=6x$: convexa $\frown$ en $(-\infty,0)$ i còncava $\smile$ en $(0,1)$. Per a $x>1$, $f''(x)=2>0$: còncava $\smile$ en $(1,+\infty)$.

    **c)** En $x=0$ la curvatura canvia: **punt d'inflexió** en $(0,0)$. En $x=1$ la funció és còncava $\smile$ a tots dos costats: **no** és un punt d'inflexió.

### Exercici 36

Fes servir el **criteri de la derivada segona** per trobar i classificar l'extrem relatiu de $g(x)=x\,e^{-x}$.

??? note "Mostra la solució"

    $g'(x)=e^{-x}-x\,e^{-x}=(1-x)\,e^{-x}$, que només s'anul·la en $x=1$. Derivem una altra vegada:

    $$g''(x)=-e^{-x}-(1-x)\,e^{-x}=(x-2)\,e^{-x}$$

    $g''(1)=-\dfrac1e<0$: en $x=1$ hi ha un **màxim relatiu**, el punt $\left(1,\dfrac1e\right)$.

### Exercici 37

Considera la funció $f(x)=3x^{13}+5x^3+2$.

- **a)** Estudia'n la monotonia i els extrems. Quants punts de tall té la gràfica amb l'eix $OX$? Justifica-ho.
- **b)** Estudia'n la curvatura i els punts d'inflexió. Té tangent horitzontal en algun d'aquests punts?

??? note "Mostra la solució"

    **a)** $f'(x)=39x^{12}+15x^2=3x^2\left(13x^{10}+5\right)$. El segon factor és sempre positiu, i $x^2>0$ si $x\neq0$. Per tant, $f'(x)>0$ per a tot $x\neq0$: $f$ és **creixent** a tot $\mathbb{R}$ i no té extrems.

    Com que $f(-1)=-3-5+2=-6<0$ i $f(0)=2>0$, per Bolzano hi ha un tall a $(-1,0)$; i com que $f$ és estrictament creixent, no n'hi pot haver cap altre. Talla l'eix $OX$ en **exactament un** punt.

    **b)** $f''(x)=468x^{11}+30x=6x\left(78x^{10}+5\right)$. El signe és el de $x$: convexa $\frown$ en $(-\infty,0)$ i còncava $\smile$ en $(0,+\infty)$. **Punt d'inflexió** en $(0,2)$, i com que $f'(0)=0$, hi té **tangent horitzontal**.
