# Derivabilitat

Exercicis 17–23. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Per estudiar la derivabilitat d'una funció a trossos en el punt de canvi $a$: primer, la **continuïtat** (si no és contínua, no és derivable); després, les **derivades laterals** $f'(a^-)$ i $f'(a^+)$, que han de coincidir.

### Exercici 17

Considera la funció $f(x)=\begin{cases}x+1, & x\le1\\[4pt] x+2, & x>1\end{cases}$

- **a)** Estudia la continuïtat de $f$ en $x=1$.
- **b)** És derivable en $x=1$? Justifica-ho.

??? note "Mostra la solució"

    **a)** $\lim\limits_{x\to1^-}f(x)=2$ i $\lim\limits_{x\to1^+}f(x)=3$. Els límits laterals són diferents: $f$ té una **discontinuïtat de salt** en $x=1$.

    **b)** **No** és derivable, perquè una funció derivable en un punt hi ha de ser contínua. Fixa't que els dos trossos tenen derivada $1$: les derivades «de les fórmules» coincideixen, però això no serveix de res si la funció no és contínua.

### Exercici 18

Determina si $f(x)=\begin{cases}x^2+1, & x\le1\\[4pt] 3x-1, & x>1\end{cases}$ és derivable en $x=1$. Si no ho és, de quin tipus de punt es tracta?

??? note "Mostra la solució"

    * **Continuïtat:** $f(1)=2$, $\lim\limits_{x\to1^-}\left(x^2+1\right)=2$ i $\lim\limits_{x\to1^+}(3x-1)=2$. És contínua.
    * **Derivades laterals:** a l'esquerra $f'(x)=2x$ i a la dreta $f'(x)=3$. Per tant, $f'(1^-)=2$ i $f'(1^+)=3$.

    Les derivades laterals no coincideixen: $f$ **no és derivable** en $x=1$. La gràfica hi fa una punxa: és un **punt angulós**.

### Exercici 19

Estudia la continuïtat i la derivabilitat de cada funció en el punt on canvia la fórmula:

- **a)** $f(x)=\begin{cases}x^2, & x\le1\\[4pt] 2x+1, & x>1\end{cases}$
- **b)** $f(x)=\begin{cases}\sin x, & x<0\\[4pt] x, & x\ge0\end{cases}$
- **c)** $f(x)=\begin{cases}x^2-1, & x<-1\\[4pt] \sqrt{x+1}, & x\ge-1\end{cases}$
- **d)** $f(x)=\begin{cases}e^{2x}, & x\le0\\[4pt] \ln(1+x), & x>0\end{cases}$

??? note "Mostra la solució"

    **a)** En $x=1$: $\lim\limits_{x\to1^-}x^2=1$ i $\lim\limits_{x\to1^+}(2x+1)=3$. No és contínua i, per tant, **no és derivable**.

    **b)** En $x=0$: $\lim\limits_{x\to0^-}\sin x=0=f(0)$ i $\lim\limits_{x\to0^+}x=0$. És contínua. Les derivades laterals són $f'(0^-)=\cos0=1$ i $f'(0^+)=1$. Coincideixen: **és derivable** i $f'(0)=1$.

    **c)** En $x=-1$: $\lim\limits_{x\to-1^-}\left(x^2-1\right)=0$ i $f(-1)=\sqrt0=0$. És contínua. A l'esquerra $f'(x)=2x$, i $f'(-1^-)=-2$. A la dreta $f'(x)=\dfrac{1}{2\sqrt{x+1}}$, que tendeix a $+\infty$ quan $x\to-1^+$. **No és derivable**: per la dreta la gràfica arriba amb tangent vertical.

    **d)** En $x=0$: $\lim\limits_{x\to0^-}e^{2x}=1$ i $\lim\limits_{x\to0^+}\ln(1+x)=0$. No és contínua i, per tant, **no és derivable**.

### Exercici 20

La funció $f(x)=\sqrt x$ existeix en $x=0$, però la fórmula de la seva derivada no. Comprova amb la definició (amb el límit lateral per la dreta) si $f$ és derivable en $x=0$. Què passa amb la tangent?

??? note "Mostra la solució"

    Només podem acostar-nos a $0$ per la dreta, perquè $f$ no existeix per a $x<0$:

    $$\lim_{h\to0^+}\frac{\sqrt h-0}{h}=\lim_{h\to0^+}\frac{1}{\sqrt h}=+\infty$$

    El límit no és finit: $f$ **no és derivable** en $x=0$. La gràfica hi arriba amb una **tangent vertical**, la recta $x=0$.

### Exercici 21

Troba $a$ i $b$ perquè la funció següent sigui **contínua i derivable** a tot $\mathbb{R}$:

$$f(x)=\begin{cases}x^2+ax+b, & x\le2\\[4pt] x-a, & x>2\end{cases}$$

??? note "Mostra la solució"

    Cada tros és un polinomi, de manera que només cal estudiar $x=2$. Cada condició dona una equació.

    * **Continuïtat:** $\ 4+2a+b=2-a\ \Rightarrow\ 3a+b=-2$.
    * **Derivabilitat:** a l'esquerra $f'(x)=2x+a$ i a la dreta $f'(x)=1$. Per tant, $4+a=1\ \Rightarrow\ a=-3$.

    Substituint a la primera equació, $b=-2-3a=7$. **Solució:** $a=-3$ i $b=7$.

### Exercici 22

Troba els valors dels paràmetres perquè cada funció sigui derivable en $x=1$:

- **a)** $f(x)=\begin{cases}x^2+ax+3, & x<1\\[4pt] 2x+b, & x\ge1\end{cases}$
- **b)** $f(x)=\begin{cases}x^3+ax^2, & x<1\\[4pt] bx+\ln x, & x\ge1\end{cases}$

??? note "Mostra la solució"

    Imposem la continuïtat i la igualtat de les derivades laterals.

    **a)** Continuïtat: $1+a+3=2+b$. Derivabilitat: $2x+a$ i $2$ han de coincidir en $x=1$, és a dir, $2+a=2\ \Rightarrow\ a=0$. Aleshores $b=2$. **Solució:** $a=0$ i $b=2$.

    **b)** Continuïtat: $1+a=b+\ln1=b$. Derivabilitat: a l'esquerra $f'(x)=3x^2+2ax$, i a la dreta $f'(x)=b+\dfrac1x$. En $x=1$: $3+2a=b+1$. Substituint $b=1+a$: $\ 3+2a=2+a\ \Rightarrow\ a=-1$, i $b=0$. **Solució:** $a=-1$ i $b=0$.

### Exercici 23

Considera la funció $f(x)=\begin{cases}e^{x-1}, & x<1\\[4pt] (x+a)^2, & x\ge1\end{cases}$

- **a)** Calcula els valors de $a$ perquè $f$ sigui contínua en $x=1$.
- **b)** Per a cada valor obtingut, estudia si $f$ és derivable en $x=1$.

??? note "Mostra la solució"

    **a)** $\lim\limits_{x\to1^-}e^{x-1}=e^0=1$ i $f(1)=(1+a)^2$. Ha de ser $(1+a)^2=1$, és a dir, $1+a=\pm1$: $\ a=0$ o $a=-2$.

    **b)** A l'esquerra $f'(x)=e^{x-1}$, i $f'(1^-)=1$. A la dreta $f'(x)=2(x+a)$, i $f'(1^+)=2(1+a)$.

    * Si $a=0$: $f'(1^+)=2\neq1$. No és derivable.
    * Si $a=-2$: $f'(1^+)=-2\neq1$. No és derivable.

    Per a cap dels dos valors la funció és derivable en $x=1$: en tots dos casos hi ha un punt angulós.
