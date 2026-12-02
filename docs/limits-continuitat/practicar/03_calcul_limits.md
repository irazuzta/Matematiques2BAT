# Càlcul de límits

Exercicis 12–26. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Escrivim $0^+$ i $0^-$ per indicar que una quantitat tendeix a zero per valors positius o negatius. En un quocient $\dfrac{L}{0}$ amb $L\neq0$, el resultat és infinit, i el signe surt de la regla dels signes.

### Exercici 12

Siguin $f$ i $g$ dues funcions tals que $\lim\limits_{x\to2}f(x)=4$, $\lim\limits_{x\to2}g(x)=-2$, $\lim\limits_{x\to+\infty}f(x)=3$ i $\lim\limits_{x\to+\infty}\big(f(x)-g(x)\big)=5$. Calcula:

- **a)** $\lim\limits_{x\to2}\big(3f(x)+2g(x)\big)$
- **b)** $\lim\limits_{x\to2}\dfrac{f(x)\cdot g(x)}{f(x)-g(x)}$
- **c)** $\lim\limits_{x\to+\infty}g(x)$

??? note "Mostra la solució"

    Els límits finits es poden sumar, multiplicar i dividir (si el denominador no tendeix a zero).

    **a)** $3\cdot4+2\cdot(-2)=12-4=8$.

    **b)** $\dfrac{4\cdot(-2)}{4-(-2)}=\dfrac{-8}{6}=-\dfrac43$.

    **c)** Com que $g(x)=f(x)-\big(f(x)-g(x)\big)$, tenim

    $$\lim_{x\to+\infty}g(x)=3-5=-2.$$

### Exercici 13

Calcula els límits següents. Comprova que no hi ha cap indeterminació.

| | |
|:--|:--|
| **a)** $\lim\limits_{x\to+\infty}\left(x^3+2x^2\right)$ | **b)** $\lim\limits_{x\to0^+}\left(5+\dfrac1x\right)$ |
| **c)** $\lim\limits_{x\to-\infty}\left(-x^4-x^2\right)$ | **d)** $\lim\limits_{x\to-\infty}\left(x^3-x^2\right)$ |
| **e)** $\lim\limits_{x\to0^-}\left(\dfrac2x-4\right)$ | **f)** $\lim\limits_{x\to-2^+}\left(\dfrac{1}{x+2}+3\right)$ |

??? note "Mostra la solució"

    Una suma només és indeterminada si els dos termes tendeixen a infinits de **signe contrari**.

    **a)** $(+\infty)+(+\infty)=+\infty$.

    **b)** $\dfrac1x\to\dfrac{1}{0^+}=+\infty$, i per tant $5+\infty=+\infty$.

    **c)** $-x^4\to-\infty$ i $-x^2\to-\infty$: $(-\infty)+(-\infty)=-\infty$.

    **d)** Quan $x\to-\infty$, $x^3\to-\infty$ i $-x^2\to-\infty$. Els dos termes van cap a $-\infty$: no hi ha indeterminació, i el límit és $-\infty$.

    **e)** $\dfrac2x\to\dfrac{2}{0^-}=-\infty$, i per tant $-\infty-4=-\infty$.

    **f)** Si $x\to-2^+$, aleshores $x+2\to0^+$ i $\dfrac{1}{x+2}\to+\infty$. El límit és $+\infty$.

### Exercici 14

Calcula els límits següents aplicant la **regla dels signes**:

| | |
|:--|:--|
| **a)** $\lim\limits_{x\to+\infty}\big(-4\left(x^2+1\right)\big)$ | **b)** $\lim\limits_{x\to-\infty}\left(x^3\cdot x^5\right)$ |
| **c)** $\lim\limits_{x\to0^-}\left(\dfrac2x\cdot(3-x)\right)$ | **d)** $\lim\limits_{x\to0^+}\left(\dfrac{-1}{x}\cdot(-2x+5)\right)$ |
| **e)** $\lim\limits_{x\to-\infty}\big((x-2)\left(1-x^2\right)\big)$ | **f)** $\lim\limits_{x\to+\infty}\big(-2x^3(x+4)\big)$ |

??? note "Mostra la solució"

    Un producte en què un factor tendeix a infinit i l'altre a un nombre diferent de zero (o a infinit) és infinit, amb el signe que doni la regla dels signes.

    **a)** $(-4)\cdot(+\infty)=-\infty$.

    **b)** $(-\infty)\cdot(-\infty)=+\infty$. També ho veiem com $x^8\to+\infty$.

    **c)** $\dfrac2x\to-\infty$ i $3-x\to3$: $(-\infty)\cdot3=-\infty$.

    **d)** $\dfrac{-1}{x}\to-\infty$ i $-2x+5\to5$: $(-\infty)\cdot5=-\infty$.

    **e)** $x-2\to-\infty$ i $1-x^2\to-\infty$: $(-\infty)\cdot(-\infty)=+\infty$.

    **f)** $-2x^3\to-\infty$ i $x+4\to+\infty$: $(-\infty)\cdot(+\infty)=-\infty$.

### Exercici 15

Calcula els límits següents atenent als **signes** del numerador i del denominador:

| | |
|:--|:--|
| **a)** $\lim\limits_{x\to+\infty}\dfrac{12}{x^2+3}$ | **b)** $\lim\limits_{x\to1^+}\dfrac{2x+1}{x-1}$ |
| **c)** $\lim\limits_{x\to-\infty}\dfrac{x^3-1}{-5}$ | **d)** $\lim\limits_{x\to-\infty}\dfrac{7}{2-x^3}$ |
| **e)** $\lim\limits_{x\to2^-}\dfrac{x-5}{x-2}$ | **f)** $\lim\limits_{x\to0^-}\dfrac{-4}{x^2}$ |

??? note "Mostra la solució"

    **a)** $\dfrac{12}{+\infty}=0$.

    **b)** $\dfrac{3}{0^+}=+\infty$.

    **c)** $\dfrac{-\infty}{-5}=+\infty$.

    **d)** Si $x\to-\infty$, $x^3\to-\infty$ i $2-x^3\to+\infty$. Per tant, $\dfrac{7}{+\infty}=0$.

    **e)** El numerador tendeix a $-3$. Si $x<2$, $x-2$ és negatiu: $\dfrac{-3}{0^-}=+\infty$.

    **f)** $x^2$ sempre és positiu, també si $x<0$: $\dfrac{-4}{0^+}=-\infty$.

### Exercici 16

Calcula els límits següents, del tipus $\dfrac{L}{0}$. Estudia els **límits laterals** i decideix si existeix el límit.

| | |
|:--|:--|
| **a)** $\lim\limits_{x\to2}\dfrac{x+1}{x-2}$ | **b)** $\lim\limits_{x\to3}\dfrac{5}{3-x}$ |
| **c)** $\lim\limits_{x\to-1}\dfrac{x^2+1}{(x+1)^2}$ | **d)** $\lim\limits_{x\to0}\dfrac{2-x}{x^2}$ |
| **e)** $\lim\limits_{x\to-4}\dfrac{x-1}{x+4}$ | **f)** $\lim\limits_{x\to5}\dfrac{-3}{(x-5)^2}$ |

??? note "Mostra la solució"

    En tots els casos el numerador tendeix a un nombre diferent de zero i el denominador a $0$. Mirem el signe del denominador a cada costat.

    **a)** Numerador $\to3$. Per l'esquerra $\dfrac{3}{0^-}=-\infty$; per la dreta $\dfrac{3}{0^+}=+\infty$.

    **Resposta:** el límit **no existeix** (laterals diferents).

    **b)** Numerador $5$. Si $x\to3^-$, $3-x\to0^+$ i el quocient $\to+\infty$; si $x\to3^+$, $3-x\to0^-$ i el quocient $\to-\infty$.

    **Resposta:** el límit **no existeix**.

    **c)** Numerador $\to2$. El denominador és un quadrat, positiu pels dos costats: $\dfrac{2}{0^+}=+\infty$.

    **Resposta:** $\lim\limits_{x\to-1}\dfrac{x^2+1}{(x+1)^2}=+\infty$.

    **d)** Numerador $\to2$ i $x^2\to0^+$ pels dos costats.

    **Resposta:** $\lim\limits_{x\to0}\dfrac{2-x}{x^2}=+\infty$.

    **e)** Numerador $\to-5$. Per l'esquerra $\dfrac{-5}{0^-}=+\infty$; per la dreta $\dfrac{-5}{0^+}=-\infty$.

    **Resposta:** el límit **no existeix**.

    **f)** Numerador $-3$ i $(x-5)^2\to0^+$ pels dos costats.

    **Resposta:** $\lim\limits_{x\to5}\dfrac{-3}{(x-5)^2}=-\infty$.

    Quan el denominador és una potència parella, els dos laterals tenen el mateix signe i el límit existeix (és infinit).

### Exercici 17

Resol les indeterminacions $\dfrac00$ següents **factoritzant** i simplificant:

| | |
|:--|:--|
| **a)** $\lim\limits_{x\to2}\dfrac{x^2-4}{x^2-2x}$ | **b)** $\lim\limits_{x\to-3}\dfrac{x^2+5x+6}{x^2-9}$ |
| **c)** $\lim\limits_{x\to1}\dfrac{x^3-1}{x^2-1}$ | **d)** $\lim\limits_{x\to0}\dfrac{x^3-4x}{x^2+2x}$ |
| **e)** $\lim\limits_{x\to-1}\dfrac{x^2-1}{x^2+3x+2}$ | **f)** $\lim\limits_{x\to3}\dfrac{x^2-6x+9}{x^2-9}$ |

??? note "Mostra la solució"

    Si numerador i denominador s'anul·len en $x=a$, tots dos són divisibles per $(x-a)$. Factoritzem, simplifiquem aquest factor i tornem a substituir.

    **a)** $\dfrac{(x-2)(x+2)}{x(x-2)}=\dfrac{x+2}{x}\to\dfrac42=2$.

    **b)** $\dfrac{(x+2)(x+3)}{(x-3)(x+3)}=\dfrac{x+2}{x-3}\to\dfrac{-1}{-6}=\dfrac16$.

    **c)** $\dfrac{(x-1)\left(x^2+x+1\right)}{(x-1)(x+1)}=\dfrac{x^2+x+1}{x+1}\to\dfrac32$.

    **d)** $\dfrac{x(x-2)(x+2)}{x(x+2)}=x-2\to-2$.

    **e)** $\dfrac{(x-1)(x+1)}{(x+1)(x+2)}=\dfrac{x-1}{x+2}\to\dfrac{-2}{1}=-2$.

    **f)** $\dfrac{(x-3)^2}{(x-3)(x+3)}=\dfrac{x-3}{x+3}\to\dfrac06=0$.

    A l'apartat c) hem factoritzat $x^3-1$ amb la regla de Ruffini (o amb la identitat $a^3-b^3=(a-b)\left(a^2+ab+b^2\right)$).

### Exercici 18

Resol els límits següents multiplicant pel **conjugat**:

- **a)** $\lim\limits_{x\to+\infty}\left(\sqrt{x}-\sqrt{2x+1}\right)$
- **b)** $\lim\limits_{x\to+\infty}\left(\sqrt{x^2+5x}-x\right)$
- **c)** $\lim\limits_{x\to2}\dfrac{\sqrt{x+2}-2}{x-2}$

??? note "Mostra la solució"

    **a)** És $\infty-\infty$. Multipliquem i dividim per $\sqrt x+\sqrt{2x+1}$:

    $$\begin{aligned}
    &\lim_{x\to+\infty}\frac{x-(2x+1)}{\sqrt x+\sqrt{2x+1}}\\[5pt]
    &\quad=\lim_{x\to+\infty}\frac{-x-1}{\sqrt x+\sqrt{2x+1}}.
    \end{aligned}$$

    El numerador és de grau $1$ i el denominador es comporta com $\sqrt x$, de grau $\dfrac12$. Domina el numerador, que és negatiu.

    **Resposta:** $-\infty$.

    **b)** També és $\infty-\infty$. Multipliquem i dividim per $\sqrt{x^2+5x}+x$:

    $$\begin{aligned}
    &\lim_{x\to+\infty}\frac{x^2+5x-x^2}{\sqrt{x^2+5x}+x}\\[5pt]
    &\quad=\lim_{x\to+\infty}\frac{5x}{\sqrt{x^2+5x}+x}=\frac{5}{1+1}=\frac52.
    \end{aligned}$$

    Al denominador, $\sqrt{x^2+5x}$ es comporta com $x$, i per tant el denominador es comporta com $2x$.

    **c)** És $\dfrac00$. Multipliquem i dividim per $\sqrt{x+2}+2$:

    $$\begin{aligned}
    &\lim_{x\to2}\frac{(x+2)-4}{(x-2)\left(\sqrt{x+2}+2\right)}\\[5pt]
    &\quad=\lim_{x\to2}\frac{1}{\sqrt{x+2}+2}=\frac14.
    \end{aligned}$$

### Exercici 19

Resol les indeterminacions $\dfrac{\infty}{\infty}$ següents comparant els **termes dominants**:

| | |
|:--|:--|
| **a)** $\lim\limits_{x\to+\infty}\dfrac{6x^2-4x+1}{2x^2+3}$ | **b)** $\lim\limits_{x\to-\infty}\dfrac{3x+5}{x^3-2x}$ |
| **c)** $\lim\limits_{x\to-\infty}\dfrac{-x^5+2x}{4x^2+1}$ | **d)** $\lim\limits_{x\to+\infty}\dfrac{5x^3-2x+1}{-x^3+4}$ |
| **e)** $\lim\limits_{x\to+\infty}\dfrac{x^4-3x}{2x^2+7}$ | **f)** $\lim\limits_{x\to-\infty}\dfrac{4x^2+1}{x^3-x^2}$ |

??? note "Mostra la solució"

    Ens quedem amb el terme de grau més alt de dalt i de baix i simplifiquem.

    **a)** Mateix grau: $\dfrac{6x^2}{2x^2}=3$. **Resposta:** $3$.

    **b)** Grau de baix més gran: $\dfrac{3x}{x^3}=\dfrac{3}{x^2}\to0$. **Resposta:** $0$.

    **c)** Grau de dalt més gran: $\dfrac{-x^5}{4x^2}=-\dfrac{x^3}{4}$. Si $x\to-\infty$, $x^3\to-\infty$ i el signe menys el torna positiu. **Resposta:** $+\infty$.

    **d)** Mateix grau: $\dfrac{5x^3}{-x^3}=-5$. **Resposta:** $-5$.

    **e)** Grau de dalt més gran: $\dfrac{x^4}{2x^2}=\dfrac{x^2}{2}\to+\infty$. **Resposta:** $+\infty$.

    **f)** Grau de baix més gran: $\dfrac{4x^2}{x^3}=\dfrac4x\to0$. **Resposta:** $0$.

### Exercici 20

Resol les indeterminacions $\infty-\infty$ següents fent **comú denominador**:

- **a)** $\lim\limits_{x\to+\infty}\left(\dfrac{x^2}{x-1}-x\right)$
- **b)** $\lim\limits_{x\to1}\left(\dfrac{1}{x-1}-\dfrac{2}{x^2-1}\right)$

??? note "Mostra la solució"

    **a)** Fem la resta:

    $$\frac{x^2}{x-1}-x=\frac{x^2-x(x-1)}{x-1}=\frac{x}{x-1}.$$

    Mateix grau a dalt i a baix: el límit és $\dfrac11$. **Resposta:** $1$.

    **b)** Quan $x\to1$, els dos termes tendeixen a infinit. Com que $x^2-1=(x-1)(x+1)$, el denominador comú és $x^2-1$:

    $$\begin{aligned}
    &\frac{1}{x-1}-\frac{2}{x^2-1}=\frac{x+1-2}{(x-1)(x+1)}\\[5pt]
    &\quad=\frac{x-1}{(x-1)(x+1)}=\frac{1}{x+1}.
    \end{aligned}$$

    **Resposta:** $\lim\limits_{x\to1}\dfrac{1}{x+1}=\dfrac12$.

### Exercici 21

Resol les indeterminacions $1^\infty$ següents amb la fórmula del **nombre $e$**:

- **a)** $\lim\limits_{x\to+\infty}\left(1+\dfrac2x\right)^{x}$
- **b)** $\lim\limits_{x\to+\infty}\left(\dfrac{x+3}{x+1}\right)^{2x}$
- **c)** $\lim\limits_{x\to+\infty}\left(\dfrac{x^2+1}{x^2-2}\right)^{x^2}$

??? note "Mostra la solució"

    En els tres casos la base tendeix a $1$ i l'exponent a $+\infty$. Fem servir $\lim f^{\,g}=e^{\lim g\,(f-1)}$ i calculem només el límit de l'exponent.

    **a)** $\lim\limits_{x\to+\infty}x\cdot\dfrac2x=2$. **Resposta:** $e^2$.

    **b)** Primer, $\dfrac{x+3}{x+1}-1=\dfrac{2}{x+1}$. Aleshores

    $$\lim_{x\to+\infty}2x\cdot\frac{2}{x+1}=\lim_{x\to+\infty}\frac{4x}{x+1}=4.$$

    **Resposta:** $e^4$.

    **c)** Primer, $\dfrac{x^2+1}{x^2-2}-1=\dfrac{3}{x^2-2}$. Aleshores

    $$\lim_{x\to+\infty}x^2\cdot\frac{3}{x^2-2}=\lim_{x\to+\infty}\frac{3x^2}{x^2-2}=3.$$

    **Resposta:** $e^3$.

### Exercici 22

Calcula els límits següents de **funcions amb radicals**. Si algun no té sentit, explica per què.

| | |
|:--|:--|
| **a)** $\lim\limits_{x\to4}\sqrt{\dfrac{2x+1}{x-3}}$ | **b)** $\lim\limits_{x\to-\infty}\sqrt[3]{2x-5}$ |
| **c)** $\lim\limits_{x\to+\infty}\sqrt{3x-1}$ | **d)** $\lim\limits_{x\to-\infty}\sqrt{5-2x^2}$ |
| **e)** $\lim\limits_{x\to1}\sqrt{\dfrac{x-3}{x+1}}$ | **f)** $\lim\limits_{x\to-2}\sqrt[3]{x-6}$ |

??? note "Mostra la solució"

    Calculem el límit del radicand i hi apliquem l'arrel. Si l'índex és parell, cal que el radicand no sigui negatiu a prop del punt.

    **a)** El radicand tendeix a $\dfrac91=9$. **Resposta:** $\sqrt9=3$.

    **b)** El radicand tendeix a $-\infty$, i l'arrel cúbica d'un nombre negatiu existeix. **Resposta:** $-\infty$.

    **c)** El radicand tendeix a $+\infty$. **Resposta:** $+\infty$.

    **d)** El radicand tendeix a $-\infty$. L'arrel quadrada només està definida si $5-2x^2\geq0$, és a dir, a l'interval $\left[-\sqrt{\tfrac52},\sqrt{\tfrac52}\right]$. **Resposta:** el límit **no té sentit**, perquè la funció no està definida per a valors grans de $|x|$.

    **e)** El radicand tendeix a $\dfrac{-2}{2}=-1<0$. De fet, $\dfrac{x-3}{x+1}\geq0$ només per a $x<-1$ o $x\geq3$, i $x=1$ no és a prop d'aquests intervals. **Resposta:** el límit **no existeix**.

    **f)** El radicand tendeix a $-8$. **Resposta:** $\sqrt[3]{-8}=-2$.

### Exercici 23

Calcula els límits següents de **funcions exponencials**:

| | |
|:--|:--|
| **a)** $\lim\limits_{x\to+\infty}\left(\dfrac52\right)^x$ | **b)** $\lim\limits_{x\to+\infty}\left(\dfrac23\right)^x$ |
| **c)** $\lim\limits_{x\to-\infty}3^x$ | **d)** $\lim\limits_{x\to+\infty}3^{\frac{2x+1}{x-1}}$ |
| **e)** $\lim\limits_{x\to+\infty}\left(\dfrac12\right)^{x^2-4x}$ | **f)** $\lim\limits_{x\to-\infty}e^{5x-2}$ |

??? note "Mostra la solució"

    Si la base és més gran que $1$, $a^{+\infty}=+\infty$ i $a^{-\infty}=0$. Si la base és entre $0$ i $1$, passa al revés.

    **a)** Base $\dfrac52>1$ i exponent $\to+\infty$. **Resposta:** $+\infty$.

    **b)** Base $\dfrac23<1$ i exponent $\to+\infty$. **Resposta:** $0$.

    **c)** Base $3>1$ i exponent $\to-\infty$. **Resposta:** $0$.

    **d)** L'exponent tendeix a $\dfrac21=2$ (mateix grau). **Resposta:** $3^2=9$.

    **e)** L'exponent $x^2-4x\to+\infty$ i la base és $\dfrac12<1$. **Resposta:** $0$.

    **f)** L'exponent $5x-2\to-\infty$ i la base és $e>1$. **Resposta:** $0$.

### Exercici 24

Calcula els límits següents de **funcions logarítmiques**. Si algun límit lateral no té sentit, explica per què.

| | |
|:--|:--|
| **a)** $\lim\limits_{x\to2}\ln\left(x^2-4\right)$ | **b)** $\lim\limits_{x\to+\infty}\ln\dfrac{x+3}{2x-1}$ |
| **c)** $\lim\limits_{x\to1}\log_{1/2}\left(x^2-1\right)$ | **d)** $\lim\limits_{x\to-1}\log_{5/4}\left(x^2-1\right)$ |
| **e)** $\lim\limits_{x\to+\infty}\ln(2-5x)$ | **f)** $\lim\limits_{x\to-\infty}\log(3-x)$ |

??? note "Mostra la solució"

    El logaritme només està definit si l'argument és positiu. Si l'argument tendeix a $0^+$, el logaritme tendeix a $-\infty$ si la base és més gran que $1$, i a $+\infty$ si la base és entre $0$ i $1$.

    **a)** Cal $x^2-4>0$, és a dir, $x<-2$ o $x>2$. Per l'esquerra de $2$ la funció no està definida; només té sentit el límit per la dreta, on l'argument $\to0^+$. **Resposta:** $\lim\limits_{x\to2^+}\ln\left(x^2-4\right)=-\infty$.

    **b)** L'argument tendeix a $\dfrac12$. **Resposta:** $\ln\dfrac12=-\ln2\approx-0{,}69$.

    **c)** Cal $x^2-1>0$: només té sentit el límit per la dreta de $1$, on l'argument $\to0^+$. La base és $\dfrac12<1$. **Resposta:** $\lim\limits_{x\to1^+}\log_{1/2}\left(x^2-1\right)=+\infty$.

    **d)** Ara només té sentit el límit per l'esquerra de $-1$ (on $x^2>1$), i l'argument $\to0^+$. La base és $\dfrac54>1$. **Resposta:** $\lim\limits_{x\to-1^-}\log_{5/4}\left(x^2-1\right)=-\infty$.

    **e)** L'argument $2-5x$ es fa negatiu quan $x>\dfrac25$. **Resposta:** el límit **no té sentit**, perquè la funció no està definida per a valors grans de $x$.

    **f)** L'argument $3-x\to+\infty$. **Resposta:** $+\infty$.

### Exercici 25

**Miscel·lània.** Identifica el tipus de límit en cada cas i resol-lo. Decideix si cal estudiar els límits laterals.

- **a)** $\lim\limits_{x\to4}\sqrt{2x-8}$
- **b)** $\lim\limits_{x\to+\infty}\ln\dfrac{6x+2}{2x-1}$
- **c)** $\lim\limits_{x\to2}g(x)$, on $g(x)=\begin{cases}\dfrac{x^2-4}{x-2} & \text{si } x<2\\[6pt] 3x-2 & \text{si } x\geq2\end{cases}$

??? note "Mostra la solució"

    **a)** La funció només està definida si $2x-8\geq0$, és a dir, $x\geq4$. Per tant, només té sentit el límit per la dreta. **Resposta:** $\lim\limits_{x\to4^+}\sqrt{2x-8}=0$.

    **b)** L'argument és $\dfrac{\infty}{\infty}$ amb el mateix grau i tendeix a $\dfrac62=3$. **Resposta:** $\ln3\approx1{,}10$.

    **c)** És una funció a trossos que canvia d'expressió en $x=2$: cal estudiar els laterals.

    * Per l'esquerra hi ha una indeterminació $\dfrac00$: $\dfrac{(x-2)(x+2)}{x-2}=x+2\to4$.
    * Per la dreta: $3\cdot2-2=4$.

    **Resposta:** els laterals coincideixen, i $\lim\limits_{x\to2}g(x)=4$.

### Exercici 26

**Recapitulació.** Identifica la tipologia de cada límit i resol-lo amb la tècnica adequada:

| | |
|:--|:--|
| **a)** $\lim\limits_{x\to3}\dfrac{2x+1}{x-3}$ | **b)** $\lim\limits_{x\to-2}\dfrac{x^2+5}{(x+2)^2}$ |
| **c)** $\lim\limits_{x\to1}\dfrac{x^2-3x+2}{x^3-1}$ | **d)** $\lim\limits_{x\to-4}\dfrac{x^2+4x}{x^2-16}$ |
| **e)** $\lim\limits_{x\to-\infty}\left(-3x^5+2x^2-7\right)$ | **f)** $\lim\limits_{x\to+\infty}\left(4x^3-10x^4+1\right)$ |
| **g)** $\lim\limits_{x\to+\infty}\left(\dfrac35\right)^{-2x+1}$ | **h)** $\lim\limits_{x\to-\infty}e^{\frac{x+1}{x^2+2}}$ |
| **i)** $\lim\limits_{x\to0^+}\ln\dfrac{x}{x^2+1}$ | **j)** $\lim\limits_{x\to+\infty}\log_2\dfrac{4x^2-1}{x^2+3}$ |

??? note "Mostra la solució"

    **a)** $\dfrac{L}{0}$ amb $L=7$. Per l'esquerra $\dfrac{7}{0^-}=-\infty$ i per la dreta $\dfrac{7}{0^+}=+\infty$. **Resposta:** no existeix.

    **b)** $\dfrac{L}{0}$ amb $L=9$ i denominador quadrat: $\dfrac{9}{0^+}$. **Resposta:** $+\infty$.

    **c)** $\dfrac00$. Factoritzem: $\dfrac{(x-1)(x-2)}{(x-1)\left(x^2+x+1\right)}=\dfrac{x-2}{x^2+x+1}\to\dfrac{-1}{3}$. **Resposta:** $-\dfrac13$.

    **d)** $\dfrac00$. Factoritzem: $\dfrac{x(x+4)}{(x-4)(x+4)}=\dfrac{x}{x-4}\to\dfrac{-4}{-8}$. **Resposta:** $\dfrac12$.

    **e)** Polinomi: domina $-3x^5$, amb grau senar, i $x^5\to-\infty$. **Resposta:** $+\infty$.

    **f)** Polinomi: domina $-10x^4$. **Resposta:** $-\infty$.

    **g)** Exponencial: la base és $\dfrac35<1$ i l'exponent $-2x+1\to-\infty$. Una base menor que $1$ elevada a $-\infty$ dona $+\infty$. **Resposta:** $+\infty$.

    **h)** Exponencial: l'exponent tendeix a $0$ (grau de baix més gran). **Resposta:** $e^0=1$.

    **i)** Logaritme: l'argument tendeix a $\dfrac{0^+}{1}=0^+$. **Resposta:** $-\infty$.

    **j)** Logaritme: l'argument tendeix a $\dfrac41=4$. **Resposta:** $\log_24=2$.
