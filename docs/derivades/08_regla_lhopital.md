# Regla de L'Hôpital

Al tema de límits vam resoldre les indeterminacions $\dfrac00$ i $\dfrac{\infty}{\infty}$ amb mètodes algebraics: factoritzar i simplificar, multiplicar pel conjugat o dividir per la potència més gran. Però hi ha límits que aquests mètodes no resolen, com $\lim\limits_{x\to0}\dfrac{\sin x}{x}$ o $\lim\limits_{x\to+\infty}\dfrac{\ln x}{x}$, perquè barregen funcions de tipus diferent. En aquest apartat extra veurem que les derivades ens donen una eina molt potent per a aquests casos: la **regla de L'Hôpital**.

## La regla

La idea és senzilla. Si $f(a)=g(a)=0$, prop d'$a$ les dues funcions es confonen amb les seves rectes tangents, $f(x)\approx f'(a)(x-a)$ i $g(x)\approx g'(a)(x-a)$. Per tant, el quocient $\dfrac{f(x)}{g(x)}$ s'acosta al quocient dels pendents, $\dfrac{f'(a)}{g'(a)}$.

!!! tip "Regla de L'Hôpital"
    Siguin $f$ i $g$ derivables a prop d'$a$ (excepte potser en $a$), amb $g'(x)\neq0$ a prop d'$a$. Si

    $$\lim_{x\to a}\frac{f(x)}{g(x)}$$

    és una indeterminació del tipus $\dfrac00$ o $\dfrac{\infty}{\infty}$ i existeix $\lim\limits_{x\to a}\dfrac{f'(x)}{g'(x)}$ (finit o infinit), aleshores

    $$\lim_{x\to a}\frac{f(x)}{g(x)}=\lim_{x\to a}\frac{f'(x)}{g'(x)}$$

    La regla també val per als límits laterals i quan $a$ és $+\infty$ o $-\infty$.

??? note "Idea de la demostració"
    Ho justifiquem en el cas més senzill: $f$ i $g$ són derivables en $a$, $f(a)=g(a)=0$ i $g'(a)\neq0$. Dividint numerador i denominador per $x-a$:

    $$\frac{f(x)}{g(x)}=\frac{f(x)-f(a)}{g(x)-g(a)}=\frac{\dfrac{f(x)-f(a)}{x-a}}{\dfrac{g(x)-g(a)}{x-a}}\ \xrightarrow[x\to a]{}\ \frac{f'(a)}{g'(a)}$$

    perquè els dos quocients incrementals tendeixen a les derivades. La demostració general, que inclou el cas $\dfrac{\infty}{\infty}$, és més delicada i no la farem.

!!! warning "Compte: no és la regla del quocient"
    Es deriven el numerador i el denominador **per separat**: $\dfrac{f'}{g'}$, i no $\left(\dfrac fg\right)'$.

!!! example "**Exemple 1:** un límit que ja sabíem calcular"
    Calcula $\lim\limits_{x\to2}\dfrac{x^3-8}{x^2-4}$.

    És una indeterminació $\dfrac00$. Aplicant la regla:

    $$\lim_{x\to2}\frac{x^3-8}{x^2-4}=\lim_{x\to2}\frac{3x^2}{2x}=\frac{12}{4}=3$$

    És el mateix resultat que dona factoritzar: $\dfrac{(x-2)\left(x^2+2x+4\right)}{(x-2)(x+2)}\to\dfrac{12}{4}=3$.

!!! example "**Exemple 2:** el límit fonamental del sinus"
    Calcula $\lim\limits_{x\to0}\dfrac{\sin x}{x}$.

    És del tipus $\dfrac00$, i no hi ha cap manera algebraica de simplificar-lo. Amb la regla:

    $$\lim_{x\to0}\frac{\sin x}{x}=\lim_{x\to0}\frac{\cos x}{1}=1$$

    És a dir, per a valors de $x$ petits (en radians), $\sin x\approx x$. Per exemple, $\sin0{,}1\approx0{,}0998$.

## Aplicar la regla diverses vegades

Si després d'aplicar la regla tornem a tenir una indeterminació $\dfrac00$ o $\dfrac{\infty}{\infty}$, la podem tornar a aplicar. Abans de cada pas cal **comprovar** que el límit continua indeterminat.

!!! example "**Exemple 3:** dues vegades seguides"
    Calcula $\lim\limits_{x\to0}\dfrac{e^x-1-x}{x^2}$.

    $$\begin{aligned}\lim_{x\to0}\frac{e^x-1-x}{x^2}&\overset{\left(\frac00\right)}{=}\lim_{x\to0}\frac{e^x-1}{2x}\\[6pt]&\overset{\left(\frac00\right)}{=}\lim_{x\to0}\frac{e^x}{2}=\frac12\end{aligned}$$

## Comparació d'infinits

La regla també resol les indeterminacions $\dfrac{\infty}{\infty}$ en què intervenen logaritmes, potències i exponencials.

!!! example "**Exemple 4:** logaritmes, potències i exponencials"
    Calcula $\lim\limits_{x\to+\infty}\dfrac{\ln x}{x}$ i $\lim\limits_{x\to+\infty}\dfrac{x^2}{e^x}$.

    $$\lim_{x\to+\infty}\frac{\ln x}{x}=\lim_{x\to+\infty}\frac{1/x}{1}=0$$

    $$\lim_{x\to+\infty}\frac{x^2}{e^x}=\lim_{x\to+\infty}\frac{2x}{e^x}=\lim_{x\to+\infty}\frac{2}{e^x}=0$$

    En el segon cas hem aplicat la regla dues vegades, i les dues vegades teníem $\dfrac{\infty}{\infty}$.

Aquests resultats es generalitzen: quan $x\to+\infty$, qualsevol potència positiva de $x$ creix més de pressa que el logaritme, i l'exponencial $e^x$ creix més de pressa que qualsevol potència.

!!! tip "Propietat: comparació d'infinits"
    Per a qualsevol $n>0$:

    $$\lim_{x\to+\infty}\frac{\ln x}{x^n}=0\qquad\qquad\lim_{x\to+\infty}\frac{x^n}{e^x}=0$$

    És a dir, quan $x\to+\infty$: $\ \ln x\ \ll\ x^n\ \ll\ e^x$.

Aquesta propietat és molt útil per trobar les asímptotes horitzontals de funcions com $\dfrac{\ln x}{x}$ o $x^2e^{-x}$, que tendeixen a $0$ quan $x\to+\infty$.

## Altres indeterminacions

Les indeterminacions $0\cdot\infty$ i $\infty-\infty$ no són quocients, però sovint es poden transformar en un quocient i aplicar-hi la regla. Per a un producte $f\cdot g$ amb $f\to0$ i $g\to\infty$, n'hi ha prou d'escriure'l com $\dfrac{g}{1/f}$ o $\dfrac{f}{1/g}$.

!!! example "**Exemple 5:** una indeterminació $0\cdot\infty$"
    Calcula $\lim\limits_{x\to0^+}x\ln x$, el límit que vam deixar pendent a l'estudi complet de $f(x)=x\ln x$.

    Quan $x\to0^+$, $x\to0$ i $\ln x\to-\infty$. Escrivim el producte com un quocient del tipus $\dfrac{\infty}{\infty}$:

    $$\begin{aligned}\lim_{x\to0^+}x\ln x&=\lim_{x\to0^+}\frac{\ln x}{1/x}=\lim_{x\to0^+}\frac{1/x}{-1/x^2}\\[6pt]&=\lim_{x\to0^+}(-x)=0\end{aligned}$$

    El factor $x$ «guanya» el logaritme: la gràfica de $x\ln x$ s'acosta a l'origen i no té asímptota vertical.

!!! warning "Compte: si no hi ha indeterminació, la regla dona resultats falsos"
    El límit $\lim\limits_{x\to0}\dfrac{\cos x}{x+1}$ no és indeterminat: val directament $\dfrac{1}{1}=1$. Si hi apliquéssim la regla sense comprovar-ho, obtindríem $\lim\limits_{x\to0}\dfrac{-\sin x}{1}=0$, que és **fals**. Abans d'aplicar L'Hôpital, substitueix sempre i comprova que surt $\dfrac00$ o $\dfrac{\infty}{\infty}$.

## Taula resum

| Indeterminació | Què cal fer |
|:--|:--|
| $\dfrac00$ o $\dfrac{\infty}{\infty}$ | derivar numerador i denominador per separat |
| encara indeterminada | tornar a aplicar la regla (comprovant-ho abans) |
| $0\cdot\infty$ | escriure $f\cdot g$ com $\dfrac{g}{1/f}$ o $\dfrac{f}{1/g}$ |
| $\ln x$, $x^n$ i $e^x$ quan $x\to+\infty$ | $\ln x\ll x^n\ll e^x$ |
| polinomis i racionals | també es pot, però sovint és més ràpid factoritzar |

La regla porta el nom del marquès de **L'Hôpital**, que la va publicar el 1696 en el primer llibre de text de càlcul diferencial, tot i que l'havia descoberta el seu professor, Johann Bernoulli. A la nota històrica veurem com es va arribar a la idea de derivada i quina va ser la història d'aquest llibre.
