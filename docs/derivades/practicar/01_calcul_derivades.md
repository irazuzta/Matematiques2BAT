# Càlcul de derivades

Exercicis 1–7. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

### Exercici 1

Calcula, **amb la definició de derivada**, la derivada de cada funció en el punt indicat:

- **a)** $f(x)=x^2-3x$ en $a=2$
- **b)** $g(x)=\sqrt x$ en $a=4$
- **c)** $h(x)=\dfrac{1}{x+1}$ en $a=1$

??? note "Mostra la solució"

    Calculem $\lim\limits_{h\to0}\dfrac{f(a+h)-f(a)}{h}$. En tots tres casos surt una indeterminació $\dfrac00$ que es resol simplificant.

    **a)** $f(2)=-2$ i $f(2+h)=(2+h)^2-3(2+h)=-2+h+h^2$:

    $$f'(2)=\lim_{h\to0}\frac{h+h^2}{h}=\lim_{h\to0}(1+h)=1$$

    **b)** Multipliquem pel conjugat:

    $$\begin{aligned}g'(4)&=\lim_{h\to0}\frac{\sqrt{4+h}-2}{h}=\lim_{h\to0}\frac{(4+h)-4}{h\left(\sqrt{4+h}+2\right)}\\[6pt]&=\lim_{h\to0}\frac{1}{\sqrt{4+h}+2}=\frac14\end{aligned}$$

    **c)** $h(1)=\dfrac12$. Fem la resta de fraccions:

    $$\begin{aligned}h'(1)&=\lim_{h\to0}\frac{\frac{1}{2+h}-\frac12}{h}=\lim_{h\to0}\frac{\frac{2-(2+h)}{2(2+h)}}{h}\\[6pt]&=\lim_{h\to0}\frac{-1}{2(2+h)}=-\frac14\end{aligned}$$

### Exercici 2

Deriva les funcions següents i simplifica el resultat:

| | |
|:--|:--|
| **a)** $f(x)=5x^4-2x^3+8x-6$ | **b)** $f(x)=4\sqrt x+2e^x-5\ln x$ |
| **c)** $f(x)=3\sin x-2\cos x+\tan x$ | **d)** $f(x)=\dfrac{2}{x^3}$ |
| **e)** $f(x)=x\sqrt x$ | **f)** $f(x)=3^x+\log x$ |

??? note "Mostra la solució"

    Es deriva terme a terme. Les arrels i els denominadors s'escriuen abans com a potències.

    **a)** $f'(x)=20x^3-6x^2+8$.

    **b)** $f'(x)=4\cdot\dfrac{1}{2\sqrt x}+2e^x-\dfrac5x=\dfrac{2}{\sqrt x}+2e^x-\dfrac5x$.

    **c)** $f'(x)=3\cos x+2\sin x+\dfrac{1}{\cos^2x}$.

    **d)** $f(x)=2x^{-3}$, de manera que $f'(x)=-6x^{-4}=-\dfrac{6}{x^4}$.

    **e)** $f(x)=x^{3/2}$, de manera que $f'(x)=\dfrac32\,x^{1/2}=\dfrac32\sqrt x$.

    **f)** $\log x$ és el logaritme en base $10$: $f'(x)=3^x\ln3+\dfrac{1}{x\ln10}$.

### Exercici 3

Aplica les regles del **producte** i del **quocient** per derivar:

| | |
|:--|:--|
| **a)** $f(x)=x^3e^x$ | **b)** $f(x)=x^2\cos x$ |
| **c)** $f(x)=\dfrac{3x-1}{x^2+2}$ | **d)** $f(x)=\dfrac{\sin x}{x}$ |
| **e)** $f(x)=\dfrac{x-1}{x+1}$ | **f)** $f(x)=\dfrac{\ln x}{x}$ |

??? note "Mostra la solució"

    **a)** $f'(x)=3x^2e^x+x^3e^x=x^2e^x\,(x+3)$.

    **b)** $f'(x)=2x\cos x-x^2\sin x$.

    **c)** Al quocient, primer es deriva el numerador:

    $$f'(x)=\frac{3\left(x^2+2\right)-(3x-1)\,2x}{\left(x^2+2\right)^2}=\frac{-3x^2+2x+6}{\left(x^2+2\right)^2}$$

    **d)** $f'(x)=\dfrac{x\cos x-\sin x}{x^2}$.

    **e)** $f'(x)=\dfrac{(x+1)-(x-1)}{(x+1)^2}=\dfrac{2}{(x+1)^2}$.

    **f)** $f'(x)=\dfrac{\frac1x\cdot x-\ln x}{x^2}=\dfrac{1-\ln x}{x^2}$.

### Exercici 4

Per a cada funció, identifica la **funció interior** $u(x)$ i deriva amb la **regla de la cadena**:

| | |
|:--|:--|
| **a)** $\left(2x^2+1\right)^5$ | **b)** $\ln(3x-1)$ |
| **c)** $e^{x^2}$ | **d)** $\tan\left(e^x\right)$ |
| **e)** $\sqrt{5x^2-3x+2}$ | **f)** $\dfrac{1}{3x^2+2}$ |
| **g)** $e^{x^2-5x}$ | **h)** $\log_5(1-4x)$ |
| **i)** $\sin\left(x^3\right)$ | **j)** $\cos(3x-2)$ |
| **k)** $2^{x^2}$ | **l)** $\tan\sqrt x$ |

??? note "Mostra la solució"

    En cada cas: derivada de l'exterior, avaluada en $u$, per $u'$.

    **a)** $u=2x^2+1$: $\ 5\left(2x^2+1\right)^4\cdot4x=20x\left(2x^2+1\right)^4$.

    **b)** $u=3x-1$: $\ \dfrac{3}{3x-1}$.

    **c)** $u=x^2$: $\ 2x\,e^{x^2}$.

    **d)** $u=e^x$: $\ \left(1+\tan^2\left(e^x\right)\right)e^x$.

    **e)** $u=5x^2-3x+2$: $\ \dfrac{10x-3}{2\sqrt{5x^2-3x+2}}$.

    **f)** $u=3x^2+2$: $\ -\dfrac{6x}{\left(3x^2+2\right)^2}$.

    **g)** $u=x^2-5x$: $\ (2x-5)\,e^{x^2-5x}$.

    **h)** $u=1-4x$: $\ \dfrac{-4}{(1-4x)\ln5}$.

    **i)** $u=x^3$: $\ 3x^2\cos\left(x^3\right)$.

    **j)** $u=3x-2$: $\ -3\sin(3x-2)$.

    **k)** $u=x^2$: $\ 2^{x^2}\ln2\cdot2x$.

    **l)** $u=\sqrt x$: $\ \dfrac{1+\tan^2\sqrt x}{2\sqrt x}$.

### Exercici 5

Deriva combinant la regla de la cadena amb les del producte i del quocient. Simplifica el resultat.

| | |
|:--|:--|
| **a)** $f(x)=x^2e^{3x}$ | **b)** $f(x)=\dfrac{\ln\left(x^2+1\right)}{x}$ |
| **c)** $f(x)=\sqrt x\,\left(x^2+1\right)$ | **d)** $f(x)=\ln\dfrac{1+x}{1-x}$ |

??? note "Mostra la solució"

    **a)** $f'(x)=2x\,e^{3x}+x^2\cdot3e^{3x}=x\,e^{3x}\,(3x+2)$.

    **b)** La derivada del numerador és $\dfrac{2x}{x^2+1}$:

    $$\begin{aligned}f'(x)&=\frac{\frac{2x}{x^2+1}\cdot x-\ln\left(x^2+1\right)}{x^2}\\[6pt]&=\frac{2x^2-\left(x^2+1\right)\ln\left(x^2+1\right)}{x^2\left(x^2+1\right)}\end{aligned}$$

    **c)** $f'(x)=\dfrac{x^2+1}{2\sqrt x}+\sqrt x\cdot2x=\dfrac{x^2+1+4x^2}{2\sqrt x}=\dfrac{5x^2+1}{2\sqrt x}$.

    **d)** Abans de derivar convé aplicar les propietats dels logaritmes: $f(x)=\ln(1+x)-\ln(1-x)$. Aleshores

    $$\begin{aligned}f'(x)&=\frac{1}{1+x}+\frac{1}{1-x}\\[6pt]&=\frac{(1-x)+(1+x)}{1-x^2}=\frac{2}{1-x^2}\end{aligned}$$

### Exercici 6

Considera les funcions $f(x)=\ln\left(x^2-4\right)$ i $g(x)=\ln(x-2)+\ln(x+2)$.

- **a)** Calcula el domini de cada funció. Són iguals?
- **b)** Calcula $f'(x)$ i $g'(x)$. Què observes?
- **c)** Quin és el domini de $f'$ i el de $g'$? Per què no coincideixen?

??? note "Mostra la solució"

    **a)** $f$ existeix si $x^2-4>0$, és a dir, en $(-\infty,-2)\cup(2,+\infty)$. En canvi, $g$ necessita **alhora** $x-2>0$ i $x+2>0$, és a dir, $x>2$: el seu domini és $(2,+\infty)$. **No són iguals**.

    **b)** $f'(x)=\dfrac{2x}{x^2-4}$ i $g'(x)=\dfrac{1}{x-2}+\dfrac{1}{x+2}=\dfrac{2x}{x^2-4}$. Les dues derivades tenen **la mateixa fórmula**.

    **c)** La derivada només existeix on existeix la funció: el domini de $f'$ és $(-\infty,-2)\cup(2,+\infty)$ i el de $g'$, $(2,+\infty)$. Les funcions $f$ i $g$ només coincideixen per a $x>2$; per a $x<-2$, $g$ no existeix, encara que la fórmula de $g'$ hi tingui sentit.

### Exercici 7

- **a)** La posició d'un mòbil és $s(t)=t^3-6t^2+9t$ (en metres, amb $t$ en segons). Calcula la velocitat i l'acceleració en l'instant $t=2$. En quins instants el mòbil està aturat?
- **b)** Calcula les tres primeres derivades de $f(x)=e^{2x}$ i dedueix una fórmula per a la derivada $n$-èsima.

??? note "Mostra la solució"

    **a)** La velocitat és la derivada de la posició, i l'acceleració, la derivada de la velocitat:

    $$\begin{gathered}v(t)=s'(t)=3t^2-12t+9\\[6pt]a(t)=v'(t)=6t-12\end{gathered}$$

    En $t=2$: $v(2)=12-24+9=-3\ \text{m/s}$ (el signe negatiu vol dir que es mou cap enrere) i $a(2)=0\ \text{m/s}^2$.

    Està aturat quan $v(t)=0$: $3\left(t^2-4t+3\right)=3(t-1)(t-3)=0$, és a dir, en $t=1\ \text{s}$ i en $t=3\ \text{s}$.

    **b)** Cada derivació multiplica per $2$ (regla de la cadena):

    $$f'(x)=2e^{2x},\qquad f''(x)=4e^{2x},\qquad f'''(x)=8e^{2x}$$

    Per tant, $f^{(n)}(x)=2^n\,e^{2x}$.
