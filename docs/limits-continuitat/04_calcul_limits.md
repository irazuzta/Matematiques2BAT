# Càlcul de límits

A l'apartat anterior hem vist que, en substituir, de vegades obtenim una expressió que no ens dona el resultat: el cas $\dfrac{L}{0}$ o alguna de les **indeterminacions**. En aquest apartat aprendrem a resoldre els casos que apareixen més sovint. La idea és sempre la mateixa: **transformar l'expressió** en una altra d'equivalent on la substitució ja funcioni. Al final ho reunirem tot en un guió general.

## El cas $\dfrac{L}{0}$: límits laterals

Si en substituir obtenim un nombre $L\neq0$ dividit per $0$, el quocient es fa molt gran en valor absolut: el límit és infinit. Per saber-ne el **signe** hem de mirar si el denominador s'acosta a $0$ per valors positius ($0^+$) o negatius ($0^-$), i això pot ser diferent a cada costat del punt.

!!! tip "Com es resol el cas $\dfrac{L}{0}$ ($L\neq0$)"
    1. Calculem els dos límits laterals, mirant el signe del denominador a l'esquerra i a la dreta del punt.
    2. Apliquem la regla dels signes: $\dfrac{L}{0^+}$ i $\dfrac{L}{0^-}$ són $+\infty$ o $-\infty$ segons el signe de $L$.
    3. Si els dos laterals coincideixen, el límit és aquest infinit. Si són diferents, el límit no existeix.

!!! example "**Exemple 1:** límits laterals de signe contrari"
    Calcula $\lim\limits_{x\to1}\dfrac{2x}{x-1}$.

    En substituir obtenim $\dfrac{2}{0}$. Estudiem el signe del denominador $x-1$:

    * Si $x\to1^-$ (per exemple, $x=0{,}99$), $x-1<0$: $\ \lim\limits_{x\to1^-}\dfrac{2x}{x-1}=\dfrac{2}{0^-}=-\infty$.
    * Si $x\to1^+$ (per exemple, $x=1{,}01$), $x-1>0$: $\ \lim\limits_{x\to1^+}\dfrac{2x}{x-1}=\dfrac{2}{0^+}=+\infty$.

    Els límits laterals són diferents, de manera que **el límit en $x=1$ no existeix**. La gràfica té una asímptota vertical en $x=1$, amb una branca que baixa i una que puja.

!!! example "**Exemple 2:** límits laterals del mateix signe"
    Calcula $\lim\limits_{x\to0}\dfrac{1}{x^2}$.

    En substituir obtenim $\dfrac{1}{0}$, però ara el denominador $x^2$ és **positiu** a tots dos costats de $0$. Per tant,

    $$\lim_{x\to0^-}\frac{1}{x^2}=\lim_{x\to0^+}\frac{1}{x^2}=\frac{1}{0^+}=+\infty,$$

    i el límit existeix: $\lim\limits_{x\to0}\dfrac{1}{x^2}=+\infty$.

## La indeterminació $\dfrac{0}{0}$

### Quocients de polinomis: factoritzar

Si $P(a)=0$ i $Q(a)=0$, aleshores $a$ és arrel de tots dos polinomis i, pel teorema del factor, tots dos són divisibles per $(x-a)$. Podem factoritzar-los i **simplificar** el factor comú.

!!! tip "Com es resol $\dfrac{0}{0}$ en un quocient de polinomis"
    Si $\lim\limits_{x\to a}\dfrac{P(x)}{Q(x)}$ dona $\dfrac{0}{0}$, escrivim $P(x)=(x-a)\,P_1(x)$ i $Q(x)=(x-a)\,Q_1(x)$ i simplifiquem:

    $$\lim_{x\to a}\frac{P(x)}{Q(x)}=\lim_{x\to a}\frac{(x-a)\,P_1(x)}{(x-a)\,Q_1(x)}=\lim_{x\to a}\frac{P_1(x)}{Q_1(x)}.$$

    Després calculem aquest nou límit. Si torna a donar $\dfrac{0}{0}$, repetim el procés.

Simplificar és legítim perquè, per calcular el límit, $x$ s'acosta a $a$ però **no hi arriba**: $x-a\neq0$.

!!! example "**Exemple 3:** factoritzar i simplificar"
    Calcula $\lim\limits_{x\to2}\dfrac{x^2-4}{x^2-3x+2}$.

    En substituir: $\dfrac{4-4}{4-6+2}=\dfrac{0}{0}$. Factoritzem numerador i denominador, que tenen tots dos el factor $(x-2)$:

    $$
    \begin{gathered}
    x^2-4=(x-2)(x+2),\\[5pt]
    x^2-3x+2=(x-2)(x-1).
    \end{gathered}
    $$

    Simplifiquem i tornem a substituir:

    $$
    \begin{aligned}
    \lim_{x\to2}\frac{x^2-4}{x^2-3x+2}&=\lim_{x\to2}\frac{(x-2)(x+2)}{(x-2)(x-1)}\\[5pt]
    &=\lim_{x\to2}\frac{x+2}{x-1}=\frac{4}{1}=4.
    \end{aligned}
    $$

!!! note "I si després de simplificar surt $\dfrac{L}{0}$?"
    Pot passar quan el factor $(x-a)$ apareix més vegades al denominador que al numerador. Aleshores el límit és infinit i acabem estudiant els límits laterals, com a l'exemple 1.

### Expressions amb arrels: el conjugat

Si l'expressió té arrels quadrades, no podem factoritzar directament. Fem servir la identitat $(A-B)(A+B)=A^2-B^2$, que elimina les arrels: multipliquem i dividim pel **conjugat**, l'expressió que té el signe del mig canviat.

!!! example "**Exemple 4:** multiplicar pel conjugat"
    Calcula $\lim\limits_{x\to1}\dfrac{\sqrt{x+3}-2}{x-1}$.

    En substituir: $\dfrac{\sqrt4-2}{0}=\dfrac{0}{0}$. El conjugat del numerador és $\sqrt{x+3}+2$:

    $$
    \begin{aligned}
    \frac{\sqrt{x+3}-2}{x-1}&=\frac{\left(\sqrt{x+3}-2\right)\left(\sqrt{x+3}+2\right)}{(x-1)\left(\sqrt{x+3}+2\right)}\\[5pt]
    &=\frac{(x+3)-4}{(x-1)\left(\sqrt{x+3}+2\right)}\\[5pt]
    &=\frac{x-1}{(x-1)\left(\sqrt{x+3}+2\right)}.
    \end{aligned}
    $$

    Ara ja podem simplificar el factor $(x-1)$:

    $$\lim_{x\to1}\frac{1}{\sqrt{x+3}+2}=\frac{1}{2+2}=\frac14.$$

## La indeterminació $\dfrac{\infty}{\infty}$

Apareix sobretot en quocients quan $x\to\pm\infty$. Com hem vist amb els polinomis, a l'infinit cada polinomi es comporta com el seu terme de grau més alt. Per tant, n'hi ha prou de comparar els **termes dominants** del numerador i del denominador.

!!! tip "Propietat: límit a l'infinit d'un quocient de polinomis"
    Si $P(x)=a_nx^n+\dots+a_0$ i $Q(x)=b_mx^m+\dots+b_0$, aleshores

    $$
    \lim_{x\to\pm\infty}\frac{P(x)}{Q(x)}=\lim_{x\to\pm\infty}\frac{a_nx^n}{b_mx^m}=
    \begin{cases}
    0 & \text{si } n<m,\\[4pt]
    \dfrac{a_n}{b_m} & \text{si } n=m,\\[8pt]
    \pm\infty & \text{si } n>m.
    \end{cases}
    $$

    Si $n>m$, el signe de l'infinit s'obté simplificant $\dfrac{a_nx^n}{b_mx^m}$ i aplicant la regla dels signes.

!!! example "**Exemple 5:** comparar els termes dominants"
    * $\lim\limits_{x\to+\infty}\dfrac{3x^2-5x+1}{2x^2+7}=\lim\limits_{x\to+\infty}\dfrac{3x^2}{2x^2}=\dfrac32$. Els graus són iguals.
    * $\lim\limits_{x\to+\infty}\dfrac{x+4}{2x^3-x}=\lim\limits_{x\to+\infty}\dfrac{x}{2x^3}=\lim\limits_{x\to+\infty}\dfrac{1}{2x^2}=0$. El denominador té grau més alt.
    * $\lim\limits_{x\to-\infty}\dfrac{-4x^3+2}{x^2+1}=\lim\limits_{x\to-\infty}\dfrac{-4x^3}{x^2}=\lim\limits_{x\to-\infty}(-4x)=+\infty$. El numerador té grau més alt, i $-4\cdot(-\infty)=+\infty$.

La mateixa idea funciona quan hi ha arrels: el terme dominant de $\sqrt{ax^2+\dots}$ és $\sqrt{a\,x^2}=\sqrt{a}\,\lvert x\rvert$, que es comporta com una potència de grau $1$.

!!! example "**Exemple 6:** un quocient amb una arrel"
    Calcula $\lim\limits_{x\to+\infty}\dfrac{\sqrt{4x^2+1}}{x+3}$.

    Numerador i denominador es comporten com potències de grau $1$. Dividim tots dos per $x$, que per a $x>0$ és $x=\sqrt{x^2}$:

    $$
    \lim_{x\to+\infty}\frac{\sqrt{4x^2+1}}{x+3}=\lim_{x\to+\infty}\frac{\sqrt{4+\dfrac{1}{x^2}}}{1+\dfrac{3}{x}}=\frac{\sqrt4}{1}=2.
    $$

!!! warning "Compte amb les arrels quan $x\to-\infty$"
    Si $x<0$, aleshores $\sqrt{x^2}=\lvert x\rvert=-x$, no $x$. Per això el mateix límit quan $x\to-\infty$ val $-2$: el numerador és positiu i el denominador, negatiu.

## La indeterminació $\infty-\infty$

### Diferència de fraccions: comú denominador

Si restem dues fraccions que tendeixen a infinit, **reduïm a comú denominador**. La resta es converteix en una sola fracció, que sol donar $\dfrac{0}{0}$ o $\dfrac{\infty}{\infty}$, i ja sabem resoldre-la.

!!! example "**Exemple 7:** reduir a comú denominador"
    Calcula $\lim\limits_{x\to1}\left(\dfrac{1}{1-x}-\dfrac{3}{1-x^3}\right)$.

    Tots dos termes són del tipus $\dfrac{L}{0}$, i en restar-los obtenim $\infty-\infty$. Com que $1-x^3=(1-x)\left(1+x+x^2\right)$, aquest és el comú denominador:

    $$
    \begin{aligned}
    \frac{1}{1-x}-\frac{3}{1-x^3}&=\frac{\left(1+x+x^2\right)-3}{(1-x)\left(1+x+x^2\right)}\\[5pt]
    &=\frac{x^2+x-2}{(1-x)\left(1+x+x^2\right)}.
    \end{aligned}
    $$

    Ara tenim $\dfrac{0}{0}$. Factoritzem el numerador, $x^2+x-2=(x-1)(x+2)=-(1-x)(x+2)$, i simplifiquem:

    $$\lim_{x\to1}\frac{-(x+2)}{1+x+x^2}=\frac{-3}{3}=-1.$$

### Diferència d'arrels: el conjugat

Si l'$\infty-\infty$ és una diferència en què apareixen arrels, multipliquem i dividim pel **conjugat**:

$$
\begin{aligned}
\sqrt{f(x)}-g(x)&=\frac{\left(\sqrt{f(x)}-g(x)\right)\left(\sqrt{f(x)}+g(x)\right)}{\sqrt{f(x)}+g(x)}\\[5pt]
&=\frac{f(x)-g(x)^2}{\sqrt{f(x)}+g(x)}.
\end{aligned}
$$

La resta es converteix en un quocient del tipus $\dfrac{\infty}{\infty}$.

!!! example "**Exemple 8:** el conjugat a l'infinit"
    Calcula $\lim\limits_{x\to+\infty}\left(\sqrt{x^2+3x}-x\right)$.

    En substituir obtenim $\infty-\infty$. Multipliquem i dividim pel conjugat $\sqrt{x^2+3x}+x$:

    $$
    \begin{aligned}
    \lim_{x\to+\infty}\left(\sqrt{x^2+3x}-x\right)&=\lim_{x\to+\infty}\frac{\left(x^2+3x\right)-x^2}{\sqrt{x^2+3x}+x}\\[5pt]
    &=\lim_{x\to+\infty}\frac{3x}{\sqrt{x^2+3x}+x}.
    \end{aligned}
    $$

    Ara és $\dfrac{\infty}{\infty}$ i tant el numerador com el denominador són de grau $1$. Dividim per $x$:

    $$\lim_{x\to+\infty}\frac{3}{\sqrt{1+\dfrac{3}{x}}+1}=\frac{3}{1+1}=\frac32.$$

    El resultat és un nombre finit: les dues expressions creixen sense fita, però la seva diferència s'estabilitza.

## La indeterminació $0\cdot\infty$

N'hi ha prou d'escriure el producte com un **quocient**, normalment ajuntant els dos factors en una sola fracció. Obtindrem $\dfrac{0}{0}$ o $\dfrac{\infty}{\infty}$.

!!! example "**Exemple 9:** un producte que es converteix en quocient"
    Calcula $\lim\limits_{x\to2}\left((x-2)\cdot\dfrac{1}{x^2-4}\right)$.

    El primer factor tendeix a $0$ i el segon és del tipus $\dfrac{1}{0}$: tenim $0\cdot\infty$. Ajuntem-ho en una fracció i factoritzem:

    $$\lim_{x\to2}\frac{x-2}{x^2-4}=\lim_{x\to2}\frac{x-2}{(x-2)(x+2)}=\lim_{x\to2}\frac{1}{x+2}=\frac14.$$

## La indeterminació $1^\infty$: el nombre $e$

Si la base d'una potència tendeix a $1$ i l'exponent a infinit, el resultat no és necessàriament $1$. L'exemple més famós defineix el nombre $e\approx2{,}72$:

$$\lim_{x\to+\infty}\left(1+\frac1x\right)^{x}=e.$$

A partir d'aquest límit es dedueix una fórmula que resol qualsevol indeterminació d'aquest tipus.

!!! tip "Com es resol la indeterminació $1^\infty$"
    Si $\lim\limits_{x\to a}f(x)=1$ i $\lim\limits_{x\to a}g(x)=\pm\infty$, aleshores

    $$\lim_{x\to a}f(x)^{g(x)}=e^{\,\lim\limits_{x\to a}\,g(x)\,\big(f(x)-1\big)}.$$

    El càlcul es redueix al límit de l'exponent, que sol ser del tipus $0\cdot\infty$.

!!! example "**Exemple 10:** aplicar la fórmula del nombre $e$"
    Calcula $\lim\limits_{x\to+\infty}\left(\dfrac{2x+1}{2x-3}\right)^{x+2}$.

    La base tendeix a $\dfrac22=1$ (mateix grau) i l'exponent a $+\infty$: és $1^\infty$. Calculem el límit de l'exponent de la fórmula:

    $$
    \begin{aligned}
    &\lim_{x\to+\infty}(x+2)\left(\frac{2x+1}{2x-3}-1\right)\\[5pt]
    &\quad=\lim_{x\to+\infty}(x+2)\cdot\frac{4}{2x-3}\\[5pt]
    &\quad=\lim_{x\to+\infty}\frac{4x+8}{2x-3}=2.
    \end{aligned}
    $$

    Per tant, $\lim\limits_{x\to+\infty}\left(\dfrac{2x+1}{2x-3}\right)^{x+2}=e^2$.

## Límits de funcions compostes

Quan una arrel, una exponencial o un logaritme s'apliquen a una expressió $g(x)$, primer calculem el límit de l'**interior** i després hi apliquem la funció.

!!! tip "Propietat: límit d'una funció composta"
    Si $\lim\limits_{x\to a}g(x)=L$ i $f$ és una funció elemental definida en $L$, aleshores

    $$\lim_{x\to a}f\big(g(x)\big)=f\left(\lim_{x\to a}g(x)\right)=f(L).$$

Quan l'interior tendeix a $\pm\infty$ o a la frontera del domini, fem servir el comportament de cada funció:

| Si $g(x)\to$ | $\sqrt{g(x)}\to$ | $e^{g(x)}\to$ | $\ln g(x)\to$ |
|:-:|:-:|:-:|:-:|
| $+\infty$ | $+\infty$ | $+\infty$ | $+\infty$ |
| $-\infty$ | no existeix | $0$ | no existeix |
| $0^+$ | $0$ | $1$ | $-\infty$ |

Per a altres bases, $a^{g(x)}$ i $\log_a g(x)$ es comporten igual que $e^{g(x)}$ i $\ln g(x)$ si $a>1$, i a l'inrevés si $0<a<1$: per exemple, $\left(\frac12\right)^{g(x)}\to0$ quan $g(x)\to+\infty$. Les arrels d'índex senar sí que estan definides per a valors negatius: $\sqrt[3]{g(x)}\to-\infty$ quan $g(x)\to-\infty$.

!!! example "**Exemple 11:** límits de funcions compostes"
    * $\lim\limits_{x\to3}\sqrt{x^2-5}=\sqrt{\lim\limits_{x\to3}\left(x^2-5\right)}=\sqrt{4}=2$.
    * $\lim\limits_{x\to+\infty}e^{-x+2}$: l'exponent tendeix a $-\infty$, de manera que el límit és $0$.
    * $\lim\limits_{x\to1^+}\ln(x-1)$: l'argument tendeix a $0^+$, de manera que el límit és $-\infty$. (Per l'esquerra no té sentit, perquè $x-1<0$ queda fora del domini.)

## Guió general per calcular límits

Ara ja podem atacar qualsevol límit de forma ordenada.

!!! tip "Guió per calcular $\lim\limits_{x\to a}f(x)$ ($a$ finit o infinit)"
    1. **Substituïm.** Si obtenim un nombre real, aquest és el límit.
    2. Si apareixen $0$ o $\infty$ però **no** és una indeterminació, apliquem les regles d'operacions de l'apartat anterior.
    3. Si obtenim $\dfrac{L}{0}$ amb $L\neq0$, estudiem els **límits laterals**.
    4. Si obtenim una **indeterminació**, transformem l'expressió amb la tècnica que toca i tornem al pas 1.

## Taula resum

| Cas | Tècnica |
|:--|:--|
| $\dfrac{L}{0}$, $\ L\neq0$ | signe del denominador a cada costat |
| $\dfrac00$ amb polinomis | factoritzar i simplificar |
| $\dfrac00$ amb arrels | multiplicar pel conjugat |
| $\dfrac{\infty}{\infty}$ | comparar els termes dominants |
| $\infty-\infty$ amb fraccions | reduir a comú denominador |
| $\infty-\infty$ amb arrels | multiplicar pel conjugat |
| $0\cdot\infty$ | escriure-ho com un quocient |
| $1^\infty$ | $e^{\lim g\,(f-1)}$ |

Una aplicació immediata del càlcul de límits és trobar les rectes a les quals s'acosta la gràfica d'una funció. És el que farem a l'apartat següent: les **asímptotes**.
