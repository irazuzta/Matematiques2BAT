# Continuïtat

Exercicis 30–42. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Una funció és contínua en $x=a$ si existeix $f(a)$, existeix $\lim\limits_{x\to a}f(x)$ i tots dos coincideixen. Si no ho és, la discontinuïtat és **evitable** (el límit existeix i és finit), **de salt finit** (els laterals són finits i diferents) o **de salt infinit** (algun lateral és infinit).

### Exercici 30

Comprova si les funcions següents són contínues en el punt indicat, verificant les **tres condicions** de continuïtat:

- **a)** $f(x)=x^3-2x+5$ en $x=2$
- **b)** $f(x)=\dfrac{x+2}{x-1}$ en $x=1$
- **c)** $f(x)=\dfrac{x^2-9}{x-3}$ en $x=3$
- **d)** $f(x)=\begin{cases} x+1 & \text{si } x<0\\ 1 & \text{si } x\geq0\end{cases}$ en $x=0$

??? note "Mostra la solució"

    **a)** $f(2)=8-4+5=9$, i com que és polinòmica, $\lim\limits_{x\to2}f(x)=9$. **Resposta:** és contínua en $x=2$.

    **b)** $f(1)$ no existeix (denominador zero). A més, els laterals són $\dfrac{3}{0^-}=-\infty$ i $\dfrac{3}{0^+}=+\infty$. **Resposta:** no és contínua; és una discontinuïtat de salt infinit.

    **c)** $f(3)$ no existeix, però $\lim\limits_{x\to3}\dfrac{(x-3)(x+3)}{x-3}=6$. **Resposta:** no és contínua; és una discontinuïtat evitable (es podria evitar definint $f(3)=6$).

    **d)** $f(0)=1$; per l'esquerra $\lim\limits_{x\to0^-}(x+1)=1$ i per la dreta el valor és constantment $1$. **Resposta:** les tres condicions es compleixen, i és contínua en $x=0$.

### Exercici 31

Determina el **domini** i els **intervals de continuïtat** de les funcions següents:

| | |
|:--|:--|
| **a)** $f(x)=4x^3-7x+1$ | **b)** $f(x)=\dfrac{2x+1}{x^2-4}$ |
| **c)** $f(x)=\sqrt{x-3}$ | **d)** $f(x)=e^{2x-1}$ |
| **e)** $f(x)=\ln(x+2)$ | **f)** $f(x)=\dfrac{x}{x^2+1}$ |

??? note "Mostra la solució"

    Les funcions elementals són contínues a tot el seu domini. Per tant, n'hi ha prou de trobar el domini.

    **a)** Polinòmica: contínua a $\mathbb{R}$.

    **b)** El denominador s'anul·la en $x=\pm2$: contínua a $\mathbb{R}\setminus\{-2,\,2\}$.

    **c)** Cal $x-3\geq0$: contínua a $[3,+\infty)$.

    **d)** Exponencial: contínua a $\mathbb{R}$.

    **e)** Cal $x+2>0$: contínua a $(-2,+\infty)$.

    **f)** El denominador $x^2+1$ no s'anul·la mai: contínua a $\mathbb{R}$.

### Exercici 32

Calcula els límits necessaris i **classifica** la discontinuïtat de cada funció en el punt $x=a$:

- **a)** $f(x)=\dfrac{x^2-4}{x-2}$ en $a=2$
- **b)** $f(x)=\dfrac{3}{x+1}$ en $a=-1$
- **c)** $f(x)=\begin{cases} 2x-1 & \text{si } x<1\\ x^2+2 & \text{si } x\geq1\end{cases}$ en $a=1$
- **d)** $f(x)=\begin{cases} e^x & \text{si } x<0\\ x+2 & \text{si } x\geq0\end{cases}$ en $a=0$

??? note "Mostra la solució"

    **a)** $\lim\limits_{x\to2}\dfrac{(x-2)(x+2)}{x-2}=4$, però $f(2)$ no existeix. **Resposta:** evitable.

    **b)** $\dfrac{3}{0^-}=-\infty$ per l'esquerra i $\dfrac{3}{0^+}=+\infty$ per la dreta. **Resposta:** de salt infinit.

    **c)** Per l'esquerra, $2\cdot1-1=1$; per la dreta, $1+2=3$. Els laterals són finits i diferents. **Resposta:** de salt finit; el salt és $3-1=2$.

    **d)** Per l'esquerra, $e^0=1$; per la dreta, $0+2=2$. **Resposta:** de salt finit; el salt és $1$.

### Exercici 33

Troba els punts que no són del domini de les funcions racionals següents, calcula'n els límits i decideix si són discontinuïtats **evitables** o **de salt infinit**:

| | |
|:--|:--|
| **a)** $f(x)=\dfrac{x^2-1}{x+1}$ | **b)** $f(x)=\dfrac{x+2}{x^2-4}$ |
| **c)** $f(x)=\dfrac{x^2-5x+6}{x^2-9}$ | **d)** $f(x)=\dfrac{2}{x^2-3x}$ |

??? note "Mostra la solució"

    En cada arrel del denominador: si el numerador també s'anul·la, simplifiquem i calculem el límit; si no, és $\dfrac{L}{0}$ i el salt és infinit.

    **a)** $x=-1$: $\dfrac{(x-1)(x+1)}{x+1}=x-1\to-2$. **Resposta:** evitable en $x=-1$.

    **b)** $x^2-4=(x-2)(x+2)$.

    * En $x=-2$: $\dfrac{x+2}{(x-2)(x+2)}=\dfrac{1}{x-2}\to-\dfrac14$. Evitable.
    * En $x=2$: $\dfrac{4}{0}$. De salt infinit.

    **c)** $\dfrac{(x-2)(x-3)}{(x-3)(x+3)}$.

    * En $x=3$: $\dfrac{x-2}{x+3}\to\dfrac16$. Evitable.
    * En $x=-3$: $\dfrac{30}{0}$. De salt infinit.

    **d)** $x^2-3x=x(x-3)$, i el numerador és $2\neq0$. **Resposta:** salts infinits en $x=0$ i en $x=3$.

### Exercici 34

Estudia la **continuïtat** de les funcions següents a tot $\mathbb{R}$:

$$\begin{gathered}
\text{a) } f(x)=\begin{cases} x^2-1 & \text{si } x<2\\ 2x-1 & \text{si } x\geq2\end{cases}\\[8pt]
\text{b) } g(x)=\begin{cases} \dfrac1x & \text{si } x<0\\[4pt] x+1 & \text{si } 0\leq x<3\\[4pt] 4 & \text{si } x\geq3\end{cases}\\[8pt]
\text{c) } h(x)=\begin{cases} e^x & \text{si } x\leq0\\ \log(x+1)+1 & \text{si } x>0\end{cases}
\end{gathered}$$

??? note "Mostra la solució"

    Cada tros és una funció elemental contínua en el seu interval. Només cal estudiar els punts on canvia l'expressió (i els punts on algun tros no estigui definit).

    **a)** En $x=2$: per l'esquerra $4-1=3$, per la dreta $4-1=3$, i $f(2)=3$. **Resposta:** contínua a $\mathbb{R}$.

    **b)** El tros $\dfrac1x$ només s'aplica per a $x<0$, on està definit.

    * En $x=0$: per l'esquerra $\dfrac{1}{0^-}=-\infty$; per la dreta $1$. Salt infinit.
    * En $x=3$: per l'esquerra $3+1=4$; per la dreta $4$; $g(3)=4$. Contínua.

    **Resposta:** contínua a $\mathbb{R}\setminus\{0\}$, amb una discontinuïtat de salt infinit en $x=0$.

    **c)** El tros $\log(x+1)$ només s'aplica per a $x>0$, on $x+1>0$. En $x=0$: per l'esquerra $e^0=1$; per la dreta $\log1+1=1$; $h(0)=1$. **Resposta:** contínua a $\mathbb{R}$.

### Exercici 35

Troba el valor del paràmetre perquè les funcions següents siguin **contínues** a tot el seu domini:

$$\begin{gathered}
\text{a) } f(x)=\begin{cases} x^2+k & \text{si } x<2\\ 3x-1 & \text{si } x\geq2\end{cases}\\[8pt]
\text{b) } g(x)=\begin{cases} \dfrac{x^2-16}{x-4} & \text{si } x\neq4\\[4pt] k & \text{si } x=4\end{cases}\\[8pt]
\text{c) } h(x)=\begin{cases} ax+2 & \text{si } x\leq1\\ 2x^2-a & \text{si } x>1\end{cases}
\end{gathered}$$

??? note "Mostra la solució"

    Imposem que els dos límits laterals (i el valor de la funció) coincideixin al punt de canvi.

    **a)** En $x=2$: per l'esquerra $4+k$; per la dreta $3\cdot2-1=5$. Igualant, $4+k=5$. **Resposta:** $k=1$.

    **b)** $\lim\limits_{x\to4}\dfrac{(x-4)(x+4)}{x-4}=8$, i ha de coincidir amb $g(4)=k$. **Resposta:** $k=8$.

    **c)** En $x=1$: per l'esquerra $a+2$; per la dreta $2-a$. Igualant, $a+2=2-a\Rightarrow a=0$. **Resposta:** $a=0$.

### Exercici 36

Fes un **estudi complet de la continuïtat** de les funcions següents: domini, intervals de continuïtat i tipus de discontinuïtat en els punts on no ho siguin.

| | |
|:--|:--|
| **a)** $f(x)=-x^4+3x^2-2$ | **b)** $f(x)=\dfrac{x+3}{x^2-1}$ |
| **c)** $f(x)=\dfrac{x^2-2x}{x^2-4}$ | **d)** $f(x)=\sqrt{2x-6}$ |
| **e)** $f(x)=e^{1/x}$ | **f)** $f(x)=\ln\left(x^2-4\right)$ |

$$\begin{gathered}
\text{g) } f(x)=\begin{cases} 2x+3 & \text{si } x<-1\\ x^2 & \text{si } -1\leq x<2\\ 5-x & \text{si } x\geq2\end{cases}\\[8pt]
\text{h) } f(x)=\begin{cases} \dfrac{1}{x-1} & \text{si } x<1\\[4pt] x^2-1 & \text{si } x\geq1\end{cases}
\end{gathered}$$

??? note "Mostra la solució"

    **a)** Polinòmica. **Resposta:** contínua a $\mathbb{R}$.

    **b)** Denominador zero en $x=\pm1$; el numerador hi val $2$ i $4$, diferents de zero. **Resposta:** contínua a $\mathbb{R}\setminus\{-1,\,1\}$, amb salts infinits en $x=-1$ i $x=1$.

    **c)** $\dfrac{x(x-2)}{(x-2)(x+2)}$.

    * En $x=2$: $\dfrac{x}{x+2}\to\dfrac12$. Evitable.
    * En $x=-2$: $\dfrac{8}{0}$. De salt infinit.

    **Resposta:** contínua a $\mathbb{R}\setminus\{-2,\,2\}$.

    **d)** Cal $2x-6\geq0$, és a dir, $x\geq3$. **Resposta:** domini i continuïtat a $[3,+\infty)$; en $x=3$ només té sentit la continuïtat per la dreta.

    **e)** No està definida en $x=0$. Per l'esquerra, $\dfrac1x\to-\infty$ i $e^{-\infty}=0$; per la dreta, $\dfrac1x\to+\infty$ i $e^{+\infty}=+\infty$. **Resposta:** contínua a $\mathbb{R}\setminus\{0\}$, amb un salt infinit en $x=0$.

    **f)** Cal $x^2-4>0$, és a dir, $x<-2$ o $x>2$. **Resposta:** contínua al seu domini, $(-\infty,-2)\cup(2,+\infty)$. A l'interval $[-2,2]$ la funció no existeix, i no té sentit parlar-hi de discontinuïtats.

    **g)**

    * En $x=-1$: per l'esquerra $-2+3=1$; per la dreta $(-1)^2=1$; $f(-1)=1$. Contínua.
    * En $x=2$: per l'esquerra $4$; per la dreta $5-2=3$. Salt finit.

    **Resposta:** contínua a $\mathbb{R}\setminus\{2\}$, amb un salt finit en $x=2$.

    **h)** El tros $\dfrac{1}{x-1}$ s'aplica per a $x<1$, on està definit. En $x=1$: per l'esquerra $\dfrac{1}{0^-}=-\infty$; per la dreta $1-1=0$. **Resposta:** contínua a $\mathbb{R}\setminus\{1\}$, amb un salt infinit en $x=1$.

### Exercici 37

Indica si les funcions següents són contínues en els punts indicats i, si no ho són, classifica la discontinuïtat:

- **a)** $g(x)=\ln|x-1|$ en $x=1$
- **b)** $h(x)=\sqrt{\dfrac{x}{x-2}}$ en $x=0$ i en $x=2$
- **c)** $k(x)=\dfrac{x^2-1}{x-1}$ en $x=1$

??? note "Mostra la solució"

    **a)** $g(1)$ no existeix, perquè $|1-1|=0$. Pels dos costats l'argument tendeix a $0^+$, i el logaritme a $-\infty$. **Resposta:** salt infinit en $x=1$ (amb asímptota vertical).

    **b)** El domini és on $\dfrac{x}{x-2}\geq0$: $x\leq0$ o $x>2$.

    * En $x=0$: $h(0)=0$ i, per l'esquerra, el límit també és $0$. Per la dreta la funció no està definida. És contínua (per l'esquerra, que és l'únic costat on té sentit).
    * En $x=2$: no està definida. Per la dreta, $\dfrac{x}{x-2}\to\dfrac{2}{0^+}=+\infty$, i l'arrel també. Salt infinit (només hi ha el lateral dret).

    **c)** $\lim\limits_{x\to1}\dfrac{(x-1)(x+1)}{x-1}=2$, però $k(1)$ no existeix. **Resposta:** evitable.

### Exercici 38

Per a cadascuna de les funcions següents:

- representa-la gràficament;
- troba'n els intervals de continuïtat i classifica les discontinuïtats.

$$\begin{gathered}
f_1(x)=\begin{cases} x+2 & \text{si } x<0\\ 2-x^2 & \text{si } x\geq0\end{cases}\\[10pt]
f_2(x)=\begin{cases} \dfrac1x & \text{si } x<-1\\[4pt] x^2-2 & \text{si } x\geq-1\end{cases}\\[10pt]
f_3(x)=\begin{cases} 2x-1 & \text{si } x\leq1\\ 3 & \text{si } 1<x<3\\ \dfrac9x & \text{si } x\geq3\end{cases}\\[10pt]
f_4(x)=\begin{cases} -x^2+4 & \text{si } x<2\\[4pt] \dfrac{2}{x-2} & \text{si } x>2\end{cases}
\end{gathered}$$

??? note "Mostra la solució"

    **$f_1$.** En $x=0$: per l'esquerra $2$; per la dreta $2$; $f_1(0)=2$. **Resposta:** contínua a $\mathbb{R}$.

    <div class="figura" markdown="1">
    ![Gràfica de f1: una recta que arriba al punt (0, 2) i continua amb una paràbola cap avall](../../img/limits-continuitat/prac_cont_f1.svg)
    </div>

    **$f_2$.** El tros $\dfrac1x$ s'aplica per a $x<-1$, on està definit. En $x=-1$: per l'esquerra $-1$; per la dreta $1-2=-1$; $f_2(-1)=-1$. **Resposta:** contínua a $\mathbb{R}$.

    <div class="figura" markdown="1">
    ![Gràfica de f2: branca d'hipèrbola fins al punt (−1, −1) i després una paràbola](../../img/limits-continuitat/prac_cont_f2.svg)
    </div>

    **$f_3$.**

    * En $x=1$: per l'esquerra $1$; per la dreta $3$. Salt finit.
    * En $x=3$: per l'esquerra $3$; per la dreta $\dfrac93=3$; $f_3(3)=3$. Contínua.

    **Resposta:** contínua a $\mathbb{R}\setminus\{1\}$, amb un salt finit en $x=1$.

    <div class="figura" markdown="1">
    ![Gràfica de f3: una recta fins al punt (1, 1), un tram horitzontal a altura 3 entre x = 1 i x = 3, i una branca d'hipèrbola a partir de (3, 3)](../../img/limits-continuitat/prac_cont_f3.svg)
    </div>

    **$f_4$.** No està definida en $x=2$. Per l'esquerra $-4+4=0$; per la dreta $\dfrac{2}{0^+}=+\infty$. **Resposta:** contínua a $\mathbb{R}\setminus\{2\}$, amb un salt infinit en $x=2$.

    <div class="figura" markdown="1">
    ![Gràfica de f4: una paràbola cap avall que arriba al punt buit (2, 0) i una branca que baixa des de +∞ a la dreta de la recta x = 2](../../img/limits-continuitat/prac_cont_f4.svg)
    </div>

### Exercici 39

Estudia la continuïtat a $\mathbb{R}$ de les funcions següents, amb atenció als punts de canvi i al domini de cada tros:

$$\begin{gathered}
g_1(x)=\begin{cases} \sqrt{\dfrac1x} & \text{si } x>0\\[6pt] x^2+1 & \text{si } x\leq0\end{cases}\\[10pt]
g_2(x)=\begin{cases} \ln|x| & \text{si } x\neq0\\ 0 & \text{si } x=0\end{cases}\\[10pt]
g_3(x)=\begin{cases} \dfrac{x^2-9}{x-3} & \text{si } x\neq3\\[4pt] 6 & \text{si } x=3\end{cases}
\end{gathered}$$

??? note "Mostra la solució"

    **$g_1$.** Per a $x>0$, $\dfrac1x>0$ i l'arrel està definida. En $x=0$: per l'esquerra $0+1=1$; per la dreta $\sqrt{\dfrac{1}{0^+}}=+\infty$. **Resposta:** contínua a $\mathbb{R}\setminus\{0\}$, amb un salt infinit en $x=0$.

    **$g_2$.** Està definida a tot $\mathbb{R}$ (amb $g_2(0)=0$), però pels dos costats $\ln|x|\to-\infty$. **Resposta:** contínua a $\mathbb{R}\setminus\{0\}$, amb un salt infinit en $x=0$. Haver definit $g_2(0)$ no la fa contínua.

    **$g_3$.** $\lim\limits_{x\to3}\dfrac{(x-3)(x+3)}{x-3}=6=g_3(3)$. **Resposta:** contínua a $\mathbb{R}$; s'ha «evitat» la discontinuïtat definint bé el valor en $x=3$.

### Exercici 40

Determina el valor dels paràmetres perquè les funcions següents siguin **contínues** a tot el seu domini:

$$\begin{gathered}
\text{a) } f(x)=\begin{cases} ax+3 & \text{si } x<2\\ x^2-a & \text{si } x\geq2\end{cases}\\[10pt]
\text{b) } g(x)=\begin{cases} \dfrac{x^2-1}{x+1} & \text{si } x\neq-1\\[4pt] k & \text{si } x=-1\end{cases}\\[10pt]
\text{c) } h(x)=\begin{cases} e^{x-1}+a & \text{si } x<1\\ bx+2 & \text{si } 1\leq x\leq3\\ \dfrac{x^2-9}{x-3} & \text{si } x>3\end{cases}\\[10pt]
\text{d) } p(x)=\begin{cases} ax^2-1 & \text{si } x\leq0\\ 2x+b & \text{si } 0<x<2\\ \ln(x-1)+5 & \text{si } x\geq2\end{cases}\\[10pt]
\text{e) } q(x)=\begin{cases} \dfrac{m}{x+2} & \text{si } x<0\\[4pt] x^2+n & \text{si } 0\leq x\leq1\\ 3\sqrt x & \text{si } x>1\end{cases}\\[10pt]
\text{f) } r(x)=\begin{cases} a\cdot2^x-1 & \text{si } x<0\\ x^2+bx+3 & \text{si } 0\leq x\leq2\\ \dfrac{x^2-4}{x-2}+a & \text{si } x>2\end{cases}
\end{gathered}$$

??? note "Mostra la solució"

    **a)** En $x=2$: $2a+3=4-a\Rightarrow3a=1$. **Resposta:** $a=\dfrac13$.

    **b)** $\lim\limits_{x\to-1}\dfrac{(x-1)(x+1)}{x+1}=-2$. **Resposta:** $k=-2$.

    **c)** Hi ha dos punts de canvi. Comencem pel que només té una incògnita.

    * En $x=3$: per l'esquerra $3b+2$; per la dreta $\lim\limits_{x\to3^+}(x+3)=6$. Per tant, $3b+2=6\Rightarrow b=\dfrac43$.
    * En $x=1$: per l'esquerra $e^0+a=1+a$; per la dreta $b+2=\dfrac{10}{3}$. Per tant, $a=\dfrac73$.

    **Resposta:** $a=\dfrac73$ i $b=\dfrac43$.

    **d)** Imposem la continuïtat als dos punts de canvi.

    * En $x=0$: per l'esquerra $a\cdot0-1=-1$; per la dreta $b$. Cal $b=-1$.
    * En $x=2$: per l'esquerra $4+b$; per la dreta $\ln1+5=5$. Cal $b=1$.

    Les dues condicions són incompatibles, i el paràmetre $a$ no hi intervé. **Resposta:** no hi ha cap valor de $a$ i $b$ que faci $p$ contínua a tot $\mathbb{R}$. (Com a molt, podem fer-la contínua en un dels dos punts.)

    **e)** El tros $\dfrac{m}{x+2}$ no està definit en $x=-2$, que queda fora del domini.

    * En $x=1$: per l'esquerra $1+n$; per la dreta $3\sqrt1=3$. Per tant, $n=2$.
    * En $x=0$: per l'esquerra $\dfrac m2$; per la dreta $n=2$. Per tant, $m=4$.

    **Resposta:** $m=4$ i $n=2$.

    **f)**

    * En $x=0$: per l'esquerra $a\cdot2^0-1=a-1$; per la dreta $3$. Per tant, $a=4$.
    * En $x=2$: per l'esquerra $4+2b+3=7+2b$; per la dreta $\lim\limits_{x\to2^+}(x+2)+a=4+4=8$. Per tant, $b=\dfrac12$.

    **Resposta:** $a=4$ i $b=\dfrac12$.

### Exercici 41

Escriu les funcions següents **a trossos**, descomponent el valor absolut, i estudia'n la continuïtat:

- **a)** $f(x)=\left|x^2-4\right|$
- **b)** $g(x)=x+|x-3|$
- **c)** $h(x)=\dfrac{|x+1|}{x+1}$

??? note "Mostra la solució"

    **a)** $x^2-4$ és negatiu entre les arrels $-2$ i $2$:

    $$f(x)=\begin{cases} x^2-4 & \text{si } x\leq-2 \text{ o } x\geq2\\ 4-x^2 & \text{si } -2<x<2\end{cases}$$

    Als punts de canvi els dos trossos valen $0$. **Resposta:** contínua a $\mathbb{R}$ (és el valor absolut d'una funció contínua).

    **b)** Si $x<3$, $|x-3|=3-x$ i $g(x)=3$; si $x\geq3$, $g(x)=2x-3$:

    $$g(x)=\begin{cases} 3 & \text{si } x<3\\ 2x-3 & \text{si } x\geq3\end{cases}$$

    En $x=3$ els dos trossos valen $3$. **Resposta:** contínua a $\mathbb{R}$.

    **c)** No està definida en $x=-1$. Si $x<-1$, $h(x)=\dfrac{-(x+1)}{x+1}=-1$; si $x>-1$, $h(x)=1$. **Resposta:** contínua a $\mathbb{R}\setminus\{-1\}$, amb un salt finit en $x=-1$ (de $-1$ a $1$).

### Exercici 42

Fes un estudi complet de la **continuïtat** i de totes les **asímptotes** de les funcions següents:

| | |
|:--|:--|
| **a)** $f(x)=\dfrac{x^2-x-2}{x^2-1}$ | **b)** $g(x)=\dfrac{x^3}{x^2-4}$ |
| **c)** $h(x)=x^4-2x^2+1$ | **d)** $k(x)=\dfrac{2x^2+1}{x-3}$ |

??? note "Mostra la solució"

    **a)** $f(x)=\dfrac{(x-2)(x+1)}{(x-1)(x+1)}$.

    * En $x=-1$: $\dfrac{x-2}{x-1}\to\dfrac32$. Evitable (no hi ha asímptota).
    * En $x=1$: $\dfrac{-2}{0}$. Salt infinit i asímptota vertical $x=1$.
    * Mateix grau: asímptota horitzontal $y=1$.

    **Resposta:** contínua a $\mathbb{R}\setminus\{-1,\,1\}$; asímptotes $x=1$ i $y=1$.

    **b)**

    * En $x=\pm2$: numerador $\pm8\neq0$. Salts infinits i asímptotes verticals $x=-2$ i $x=2$.
    * Grau $3$ sobre grau $2$: obliqua amb $m=1$ i $n=\lim\dfrac{x^3-x\left(x^2-4\right)}{x^2-4}=\lim\dfrac{4x}{x^2-4}=0$.

    **Resposta:** contínua a $\mathbb{R}\setminus\{-2,\,2\}$; asímptotes $x=-2$, $x=2$ i $y=x$.

    **c)** Polinòmica de grau $4$. **Resposta:** contínua a $\mathbb{R}$ i sense asímptotes.

    **d)**

    * En $x=3$: numerador $19\neq0$. Salt infinit i asímptota vertical $x=3$.
    * Obliqua: $m=2$ i $n=\lim\dfrac{2x^2+1-2x(x-3)}{x-3}=\lim\dfrac{6x+1}{x-3}=6$.

    **Resposta:** contínua a $\mathbb{R}\setminus\{3\}$; asímptotes $x=3$ i $y=2x+6$.
