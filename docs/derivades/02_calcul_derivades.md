# Càlcul de derivades

A l'apartat anterior hem calculat derivades amb la definició, com a límit del quocient incremental. Funciona sempre, però és llarg fins i tot per a funcions senzilles. Per sort, no cal repetir-ho cada vegada: les derivades de les **funcions elementals** ja estan calculades i, amb unes quantes **regles d'operació**, en tenim prou per derivar qualsevol funció que es pugui escriure amb elles. En aquest apartat repassem aquestes regles, que ja vas fer servir el curs passat, i posem l'accent en la **regla de la cadena**, la que fa possible derivar funcions compostes.

## Derivades de les funcions elementals

Les derivades següents s'obtenen aplicant la definició a cada funció. Convé saber-les de memòria.

!!! tip "Propietat: derivades de les funcions elementals"
    | Funció | Derivada |
    |:--|:--|
    | $k$ (constant) | $0$ |
    | $x^n$ ($n\in\mathbb{R}$) | $n\,x^{n-1}$ |
    | $\sqrt{x}$ | $\dfrac{1}{2\sqrt{x}}$ |
    | $e^x$ | $e^x$ |
    | $a^x$ ($a>0$, $a\neq1$) | $a^x\ln a$ |
    | $\ln x$ | $\dfrac1x$ |
    | $\log_a x$ ($a>0$, $a\neq1$) | $\dfrac{1}{x\ln a}$ |
    | $\sin x$ | $\cos x$ |
    | $\cos x$ | $-\sin x$ |
    | $\tan x$ | $\dfrac{1}{\cos^2x}=1+\tan^2x$ |

La regla de les potències serveix per a qualsevol exponent real, també negatiu o fraccionari. Per això convé escriure les arrels i els denominadors com a potències abans de derivar: $\dfrac{1}{x^3}=x^{-3}$ i $\sqrt[3]{x^2}=x^{2/3}$. L'arrel quadrada és tan freqüent que té la seva pròpia fila a la taula.

## Regles d'operació

!!! tip "Propietat: derivada de les operacions"
    Si $f$ i $g$ són derivables i $k$ és una constant:

    | Operació | Derivada |
    |:--|:--|
    | $k\cdot f$ | $k\cdot f'$ |
    | $f\pm g$ | $f'\pm g'$ |
    | $f\cdot g$ | $f'\cdot g+f\cdot g'$ |
    | $\dfrac{f}{g}$ | $\dfrac{f'\cdot g-f\cdot g'}{g^2}$ |
    | $f\big(g(x)\big)$ | $f'\big(g(x)\big)\cdot g'(x)$ |

    L'última s'anomena **regla de la cadena**.

!!! warning "Compte: el producte i el quocient no es deriven factor a factor"
    $(f\cdot g)'\neq f'\cdot g'$. Per exemple, $x\cdot x=x^2$ té derivada $2x$, però el producte de les derivades seria $1\cdot1=1$. Al quocient, a més, l'ordre del numerador importa: primer es deriva el **numerador**.

!!! example "**Exemple 1:** polinomis i potències"
    Deriva $f(x)=3x^3-5x^2+2x-7$ i $g(x)=\dfrac{2}{x^3}+\sqrt[3]{x^2}$.

    * Cada terme del polinomi es deriva amb la regla de les potències: $f'(x)=9x^2-10x+2$.
    * Escrivim $g(x)=2x^{-3}+x^{2/3}$. Aleshores

    $$g'(x)=2\cdot(-3)\,x^{-4}+\frac23\,x^{-1/3}=-\frac{6}{x^4}+\frac{2}{3\sqrt[3]{x}}$$

!!! example "**Exemple 2:** producte i quocient"
    Deriva $f(x)=x^3e^x$ i $g(x)=\dfrac{x^2}{x-1}$.

    * Producte: $f'(x)=3x^2e^x+x^3e^x=x^2e^x\,(3+x)$.
    * Quocient:

    $$g'(x)=\frac{2x\,(x-1)-x^2\cdot1}{(x-1)^2}=\frac{x^2-2x}{(x-1)^2}$$

    Quan derivem un producte o un quocient convé **treure factor comú** i simplificar: per estudiar el signe de la derivada, com farem a l'apartat de monotonia, la forma factoritzada és molt més útil.

## La regla de la cadena

Una funció com $\ln\left(x^2+1\right)$ no és a la taula: és la composició del logaritme amb la funció **interior** $u(x)=x^2+1$. La regla de la cadena diu que es deriva la funció **exterior**, avaluada en l'interior, i es multiplica per la **derivada de l'interior**:

$$\begin{gathered}\big(\ln u\big)'=\frac{1}{u}\cdot u'\\[6pt] \Big(\ln\left(x^2+1\right)\Big)'=\frac{1}{x^2+1}\cdot2x=\frac{2x}{x^2+1}\end{gathered}$$

Aplicant la regla de la cadena a cada fila de la taula de funcions elementals, obtenim la taula de les **derivades de funcions compostes**, en què $u=u(x)$ és una funció derivable qualsevol:

!!! tip "Propietat: derivades de les funcions compostes"
    | Funció | Derivada |
    |:--|:--|
    | $u^n$ | $n\,u^{n-1}\cdot u'$ |
    | $\sqrt{u}$ | $\dfrac{u'}{2\sqrt{u}}$ |
    | $\dfrac{1}{u}$ | $-\dfrac{u'}{u^2}$ |
    | $e^{u}$ | $e^{u}\cdot u'$ |
    | $a^{u}$ | $a^{u}\ln a\cdot u'$ |
    | $\ln u$ | $\dfrac{u'}{u}$ |
    | $\log_a u$ | $\dfrac{u'}{u\ln a}$ |
    | $\sin u$ | $\cos u\cdot u'$ |
    | $\cos u$ | $-\sin u\cdot u'$ |
    | $\tan u$ | $\left(1+\tan^2u\right)\cdot u'$ |

Quan $u(x)=x$, tenim $u'=1$ i retrobem la taula de les funcions elementals.

!!! example "**Exemple 3:** derivades de funcions compostes"
    Identifica la funció interior i deriva.

    * $f(x)=\left(x^2-3x\right)^4$: potència amb $u=x^2-3x$. $\ f'(x)=4\left(x^2-3x\right)^3(2x-3)$.
    * $g(x)=\sqrt{x^2+9}$: arrel amb $u=x^2+9$. $\ g'(x)=\dfrac{2x}{2\sqrt{x^2+9}}=\dfrac{x}{\sqrt{x^2+9}}$.
    * $h(x)=e^{-x^2}$: exponencial amb $u=-x^2$. $\ h'(x)=-2x\,e^{-x^2}$.
    * $p(x)=\sin(3x)$: sinus amb $u=3x$. $\ p'(x)=3\cos(3x)$.
    * $q(x)=\cos^2x=(\cos x)^2$: potència amb $u=\cos x$. $\ q'(x)=2\cos x\cdot(-\sin x)=-2\sin x\cos x$.

!!! warning "Compte: no oblidis la derivada de l'interior"
    L'error més freqüent amb la regla de la cadena és derivar la funció exterior i oblidar el factor $u'$: $\left(e^{3x}\right)'=3e^{3x}$, i no $e^{3x}$. Per evitar-ho, abans de derivar pregunta't sempre **quina és la funció interior**.

La regla de la cadena es pot aplicar diverses vegades seguides, de fora cap a dins, i es pot combinar amb les regles del producte i del quocient.

!!! example "**Exemple 4:** combinar les regles"
    Deriva $f(x)=x\ln x$, $g(x)=e^{-x}\sin(2x)$ i $h(x)=\ln\left(\cos^2x\right)$.

    * Producte: $f'(x)=1\cdot\ln x+x\cdot\dfrac1x=\ln x+1$.
    * Producte, i la regla de la cadena a cada factor:

    $$\begin{aligned}g'(x)&=-e^{-x}\sin(2x)+e^{-x}\cdot2\cos(2x)\\[5pt]&=e^{-x}\big(2\cos(2x)-\sin(2x)\big)\end{aligned}$$

    * Dues composicions seguides: el logaritme de $u=\cos^2x$, que al seu torn és una potència de $\cos x$:

    $$\begin{aligned}h'(x)&=\frac{\left(\cos^2x\right)'}{\cos^2x}=\frac{-2\sin x\cos x}{\cos^2x}\\[6pt]&=-\frac{2\sin x}{\cos x}=-2\tan x\end{aligned}$$

## Domini de la funció derivada

Les regles de derivació només valen on la funció existeix i és derivable. Per això el domini de $f'$ mai no és més gran que el de $f$, encara que la fórmula de $f'$ tingui sentit en més punts.

!!! example "**Exemple 5:** $\ln x$ i $\ln|x|$"
    Compara les derivades de $f(x)=\ln x$ i de $g(x)=\ln|x|$.

    * $f$ només existeix per a $x>0$. La seva derivada és $f'(x)=\dfrac1x$, però **només per a $x>0$**, encara que la fórmula $\dfrac1x$ tingui sentit també per a $x<0$.
    * $g$ existeix per a tot $x\neq0$. Per derivar-la, l'escrivim a trossos:

    $$\begin{gathered}g(x)=\begin{cases}\ln(-x), & x<0\\[4pt] \ln x, & x>0\end{cases}\\[10pt] g'(x)=\begin{cases}\dfrac{-1}{-x}=\dfrac1x, & x<0\\[8pt] \dfrac1x, & x>0\end{cases}\end{gathered}$$

    Per tant, $g'(x)=\dfrac1x$ per a **tot** $x\neq0$.

Aquest resultat el farem servir al tema d'integrals: les funcions que tenen per derivada $\dfrac1x$ a tot el seu domini no són $\ln x$, sinó $\ln|x|$ (més una constant).

## Derivades successives

Com que la derivada d'una funció és una altra funció, la podem tornar a derivar. Les derivades successives tenen un paper important en aquest tema: la **derivada segona** $f''$ ens donarà la curvatura de la gràfica.

!!! example "**Exemple 6:** derivades successives"
    Calcula les tres primeres derivades de $f(x)=x\,e^x$.

    $$\begin{aligned}f'(x)&=e^x+x\,e^x=(x+1)\,e^x\\[5pt] f''(x)&=e^x+(x+1)\,e^x=(x+2)\,e^x\\[5pt] f'''(x)&=e^x+(x+2)\,e^x=(x+3)\,e^x\end{aligned}$$

    Es veu un patró: cada derivació suma $1$ al coeficient. Per tant, $f^{(n)}(x)=(x+n)\,e^x$.

## Taula resum

| Quan tens… | Fes servir… |
|:--|:--|
| una suma o una constant per una funció | derivada terme a terme |
| arrels o $x$ al denominador | escriu-les com a potències: $x^{-n}$, $x^{p/q}$ |
| un producte $f\cdot g$ | $f'g+fg'$ |
| un quocient $\dfrac fg$ | $\dfrac{f'g-fg'}{g^2}$ (amb una constant al numerador, millor $k\,g^{-1}$) |
| una funció d'una altra funció | regla de la cadena: exterior per derivada de l'interior |

Amb aquestes regles ja podem calcular la derivada de qualsevol funció elemental. A l'apartat següent la farem servir per al seu primer ús geomètric: trobar l'equació de la **recta tangent** a una corba.
