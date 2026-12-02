# Concepte de límit

Exercicis 7–11. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

### Exercici 7

Calcula els límits següents per **substitució directa**, comprovant abans que el punt pertany al domini de la funció:

| | |
|:--|:--|
| **a)** $\lim\limits_{x\to3}\left(x^2-4x+7\right)$ | **b)** $\lim\limits_{x\to-1}\dfrac{2x+3}{x^2+1}$ |
| **c)** $\lim\limits_{x\to0}\dfrac{e^x}{x+2}$ | **d)** $\lim\limits_{x\to4}\sqrt{2x+1}$ |

??? note "Mostra la solució"

    Totes quatre són funcions elementals, i en un punt del domini el límit coincideix amb el valor de la funció.

    **a)** És polinòmica, definida a tot $\mathbb{R}$:

    $$\lim_{x\to3}\left(x^2-4x+7\right)=9-12+7=4.$$

    **b)** El denominador $x^2+1$ no s'anul·la mai, així que $x=-1$ és del domini:

    $$\lim_{x\to-1}\frac{2x+3}{x^2+1}=\frac{-2+3}{1+1}=\frac12.$$

    **c)** El denominador només s'anul·la en $x=-2$, i per tant $x=0$ és del domini:

    $$\lim_{x\to0}\frac{e^x}{x+2}=\frac{e^0}{0+2}=\frac12.$$

    **d)** El radicand en $x=4$ és $2\cdot4+1=9\geq0$:

    $$\lim_{x\to4}\sqrt{2x+1}=\sqrt9=3.$$

### Exercici 8

Considera la funció definida a trossos

$$f(x)=\begin{cases} 2x+1 & \text{si } x<1\\ x^2+2 & \text{si } x\geq1\end{cases}$$

- **a)** Calcula el límit lateral per l'esquerra, $\lim\limits_{x\to1^-}f(x)$.
- **b)** Calcula el límit lateral per la dreta, $\lim\limits_{x\to1^+}f(x)$.
- **c)** Existeix $\lim\limits_{x\to1}f(x)$? Raona la resposta.

??? note "Mostra la solució"

    **a)** Per l'esquerra de $1$ ($x<1$) fem servir la primera expressió:

    $$\lim_{x\to1^-}f(x)=\lim_{x\to1^-}(2x+1)=3.$$

    **b)** Per la dreta de $1$ ($x>1$) fem servir la segona:

    $$\lim_{x\to1^+}f(x)=\lim_{x\to1^+}\left(x^2+2\right)=3.$$

    **c)** Els dos límits laterals existeixen i coincideixen.

    **Resposta:** sí, $\lim\limits_{x\to1}f(x)=3$.

### Exercici 9

Límits amb **valor absolut**.

- **a)** Escriu $g(x)=|x-2|$ com una funció definida a trossos.
- **b)** Calcula $\lim\limits_{x\to2^-}\dfrac{|x-2|}{x-1}$ i $\lim\limits_{x\to2^+}\dfrac{|x-2|}{x-1}$.
- **c)** Existeix $\lim\limits_{x\to2}\dfrac{|x-2|}{x-1}$?
- **d)** Fes el mateix estudi per a $\lim\limits_{x\to2}\dfrac{|x-2|}{x-2}$.

??? note "Mostra la solució"

    **a)** El valor absolut canvia d'expressió on s'anul·la el que hi ha a dins, en $x=2$:

    $$|x-2|=\begin{cases} -(x-2)=2-x & \text{si } x<2\\ x-2 & \text{si } x\geq2\end{cases}$$

    **b)** Fem servir l'expressió que toca a cada costat:

    $$\begin{gathered}
    \lim_{x\to2^-}\frac{2-x}{x-1}=\frac{0}{1}=0,\\[5pt]
    \lim_{x\to2^+}\frac{x-2}{x-1}=\frac{0}{1}=0.
    \end{gathered}$$

    **c)** Els dos límits laterals valen $0$, i per tant $\lim\limits_{x\to2}\dfrac{|x-2|}{x-1}=0$. En aquest cas no calia separar: el denominador no s'anul·la en $x=2$ i podíem substituir directament.

    **d)** Ara el denominador s'anul·la en $x=2$, i el valor absolut sí que fa canviar el resultat:

    $$\begin{gathered}
    \lim_{x\to2^-}\frac{2-x}{x-2}=\lim_{x\to2^-}(-1)=-1,\\[5pt]
    \lim_{x\to2^+}\frac{x-2}{x-2}=\lim_{x\to2^+}1=1.
    \end{gathered}$$

    **Resposta:** els límits laterals són diferents, i per tant **no existeix** $\lim\limits_{x\to2}\dfrac{|x-2|}{x-2}$.

### Exercici 10

Calcula els límits a l'infinit d'aquestes **funcions polinòmiques**, raonant el signe a partir del terme de grau més alt:

- **a)** $\lim\limits_{x\to+\infty}\left(3x^4-2x^3+5x-1\right)$
- **b)** $\lim\limits_{x\to-\infty}\left(-2x^3+4x^2-7\right)$
- **c)** $\lim\limits_{x\to-\infty}\left(5x^6-10x^3+x\right)$
- **d)** $\lim\limits_{x\to-\infty}\left(-x^5+3x^2-8x+2\right)$
- **e)** $\lim\limits_{x\to-\infty}\left(5x^4-3x^2+1\right)$

??? note "Mostra la solució"

    A l'infinit, un polinomi es comporta com el seu terme de grau més alt. El signe depèn del coeficient principal i, quan $x\to-\infty$, de si el grau és parell (la potència és positiva) o senar (la potència és negativa).

    **a)** $3x^4$: coeficient positiu i $x\to+\infty$.

    **Resposta:** $+\infty$.

    **b)** $-2x^3$: el grau és senar, i per tant $x^3\to-\infty$. Multiplicat per $-2$, canvia de signe.

    **Resposta:** $+\infty$.

    **c)** $5x^6$: el grau és parell, i per tant $x^6\to+\infty$ encara que $x$ sigui negatiu.

    **Resposta:** $+\infty$.

    **d)** $-x^5$: el grau és senar, $x^5\to-\infty$, i el signe menys el torna positiu.

    **Resposta:** $+\infty$.

    **e)** $5x^4$: grau parell i coeficient positiu.

    **Resposta:** $+\infty$.

    Fixa't que els cinc límits donen $+\infty$ per raons diferents: cal mirar sempre el signe del coeficient i la paritat del grau.

### Exercici 11

Observa les gràfiques de les funcions $f$ i $g$ i determina els límits que es demanen. Si algun no existeix, explica per què. Suposa que, fora de la finestra, la gràfica de $g$ continua amb la mateixa tendència.

<div class="figura" markdown="1">
![Gràfica de f: oscil·la cada vegada més de pressa i amb menys amplitud a mesura que s'acosta a l'origen, on hi ha el punt (0, 0)](../../img/limits-continuitat/prac_grafica_f.svg)
</div>

<div class="figura" markdown="1">
![Gràfica de g: una semirecta que arriba al punt (0, 2) per l'esquerra i una branca que puja cap a +∞ quan x tendeix a 0 per la dreta i s'acosta a y = −1 quan x creix](../../img/limits-continuitat/prac_grafica_g.svg)
</div>

- **a)** $\lim\limits_{x\to0^-}f(x)$, $\lim\limits_{x\to0^+}f(x)$ i $\lim\limits_{x\to0}f(x)$.
- **b)** $\lim\limits_{x\to0^-}g(x)$, $\lim\limits_{x\to0^+}g(x)$, $\lim\limits_{x\to0}g(x)$, $\lim\limits_{x\to+\infty}g(x)$ i $\lim\limits_{x\to-\infty}g(x)$.

??? note "Mostra la solució"

    **a)** La gràfica de $f$ oscil·la cada vegada més de pressa a mesura que $x$ s'acosta a $0$, però l'amplitud de les oscil·lacions també es fa cada vegada més petita: els valors de $f(x)$ queden atrapats en una franja que s'estreny cap a $0$. Passa el mateix per tots dos costats.

    **Resposta:** $\lim\limits_{x\to0^-}f(x)=\lim\limits_{x\to0^+}f(x)=0$, i per tant $\lim\limits_{x\to0}f(x)=0$. A més, $f(0)=0$.

    **b)** Llegim cada tros de la gràfica.

    * Per l'esquerra de $0$, la semirecta arriba a l'altura $2$: $\lim\limits_{x\to0^-}g(x)=2$.
    * Per la dreta de $0$, la branca puja sense límit: $\lim\limits_{x\to0^+}g(x)=+\infty$.
    * Els límits laterals són diferents (un ni tan sols és finit), i per tant **no existeix** $\lim\limits_{x\to0}g(x)$. Que $g(0)=2$ no hi canvia res.
    * Quan $x\to+\infty$, la branca de la dreta s'acosta a la recta $y=-1$: $\lim\limits_{x\to+\infty}g(x)=-1$.
    * Quan $x\to-\infty$, la semirecta baixa sense límit: $\lim\limits_{x\to-\infty}g(x)=-\infty$.

    Les gràfiques permeten **llegir** els límits; més endavant veurem com calcular-los a partir de l'expressió algebraica.
