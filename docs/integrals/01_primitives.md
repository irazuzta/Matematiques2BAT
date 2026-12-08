# Primitives i integral indefinida

Al tema anterior, donada una funció, n'hem calculat la derivada. Ara farem el camí invers: coneixem la derivada i volem trobar la funció. És el que passa a la física quan sabem la velocitat d'un mòbil en cada instant i volem saber-ne la posició. Sorprenentment, aquest problema està lligat a un altre d'aparença molt diferent: calcular l'**àrea** d'una regió limitada per una corba. Totes dues preguntes es responen amb la mateixa eina, la **integral**.

El càlcul integral va néixer, doncs, de dos problemes:

1. **El problema de la primitiva:** trobar una funció coneixent-ne la derivada, com trobar la posició a partir de la velocitat.
2. **El problema de l'àrea:** calcular la superfície de figures amb contorns corbs, un repte que ja ocupava els matemàtics grecs.

En aquest apartat i el següent aprendrem a resoldre el primer. A l'apartat 3 veurem que, gràcies al **teorema fonamental del càlcul**, resoldre'l també resol el segon.

## Primitiva d'una funció

!!! abstract "Definició: primitiva"
    Una funció $F$ és una **primitiva** de $f$ en un interval si és derivable i

    $$F'(x)=f(x)$$

    per a tots els punts de l'interval.

Per exemple, $F(x)=x^2$ és una primitiva de $f(x)=2x$, perquè $\left(x^2\right)'=2x$. Però $x^2+1$, $x^2-3$ o $x^2+\pi$ també ho són: la derivada d'una constant és $0$. Una funció no té una sola primitiva, sinó tota una família.

!!! tip "Propietat: família de primitives"
    Si $F$ és una primitiva de $f$ en un interval, totes les primitives de $f$ en aquest interval són de la forma

    $$F(x)+C,\qquad C\in\mathbb{R}$$

    Dues primitives de la mateixa funció només es diferencien en una constant.

Geomètricament, les gràfiques de les primitives s'obtenen desplaçant-ne una verticalment. Com que totes tenen la mateixa derivada, en un mateix valor de $x$ les seves rectes tangents són paral·leles.

<div class="figura" markdown="1">
![Gràfiques de y igual a x quadrat més C per a C igual a menys 1, 0, 1 i 2, amb les tangents en x igual a 1, totes paral·leles](../img/integrals/familia_primitives.svg)
</div>

Que dues funcions amb la mateixa derivada només difereixin en una constant és conseqüència del fet que una funció amb derivada $0$ a tot un interval és constant: no creix ni decreix enlloc.

!!! info "Notació: integral indefinida"
    El conjunt de totes les primitives de $f$ s'anomena **integral indefinida** de $f$ i s'escriu

    $$\int f(x)\,dx=F(x)+C$$

    La funció $f(x)$ s'anomena **integrand**, $C$ és la **constant d'integració** i $dx$ indica quina és la variable. El símbol $\int$ és una *S* allargada, de *summa*: a l'apartat 3 veurem per què.

Integrar és, per tant, el procés invers de derivar. Això dona una manera segura de **comprovar** qualsevol integral: derivar el resultat ha de tornar l'integrand.

!!! example "**Exemple 1:** comprovar una primitiva"
    Comprova que $\displaystyle\int\frac{2x}{x^2+1}\,dx=\ln\left(x^2+1\right)+C$.

    Derivem el resultat amb la regla de la cadena:

    $$\Big(\ln\left(x^2+1\right)+C\Big)'=\frac{1}{x^2+1}\cdot2x+0=\frac{2x}{x^2+1}$$

    Obtenim l'integrand, i per tant la igualtat és certa.

## Linealitat de la integral

Les regles de derivació de la suma i del producte per una constant es traslladen directament a les integrals.

!!! tip "Propietat: linealitat de la integral"
    Si $f$ i $g$ tenen primitiva i $k$ és una constant real:

    * **Integral d'una suma:** la integral d'una suma és la suma de les integrals.

    $$\int\big(f(x)\pm g(x)\big)\,dx=\int f(x)\,dx\pm\int g(x)\,dx$$

    * **Producte per una constant:** les constants que multipliquen surten fora de la integral.

    $$\int k\,f(x)\,dx=k\int f(x)\,dx$$

!!! warning "Compte: no hi ha regla del producte"
    La integral d'un producte **no** és el producte de les integrals. Per exemple, $\displaystyle\int x\cdot x\,dx=\int x^2\,dx=\frac{x^3}{3}+C$, mentre que $\displaystyle\int x\,dx\cdot\int x\,dx$ donaria $\dfrac{x^4}{4}$. Per integrar un producte cal transformar-lo abans o fer servir els mètodes dels apartats següents.

## Taula d'integrals immediates

Si llegim al revés la taula de derivades, obtenim la taula de les **integrals immediates**, les que es resolen directament.

!!! tip "Propietat: integrals immediates"
    | Funció $f(x)$ | Integral $\int f(x)\,dx$ |
    |:--|:--|
    | $k$ (constant) | $k\,x+C$ |
    | $x^n$ ($n\neq-1$) | $\dfrac{x^{n+1}}{n+1}+C$ |
    | $\dfrac1x$ | $\ln\lvert x\rvert+C$ |
    | $e^x$ | $e^x+C$ |
    | $a^x$ ($a>0$, $a\neq1$) | $\dfrac{a^x}{\ln a}+C$ |
    | $\cos x$ | $\sin x+C$ |
    | $\sin x$ | $-\cos x+C$ |
    | $\dfrac{1}{\cos^2x}=1+\tan^2x$ | $\tan x+C$ |
    | $\dfrac{1}{1+x^2}$ | $\arctan x+C$ |
    | $\dfrac{1}{\sqrt{1-x^2}}$ | $\arcsin x+C$ |

Totes es comproven derivant. Fixa't en tres detalls:

* La regla de la potència $\dfrac{x^{n+1}}{n+1}$ serveix per a tots els exponents **excepte** $n=-1$, que faria zero el denominador. La integral de $x^{-1}=\dfrac1x$ no és una potència, sinó un logaritme.
* El **valor absolut** de $\ln\lvert x\rvert$ és necessari perquè $\dfrac1x$ també existeix per a $x<0$, on $\ln x$ no està definit. Per a $x<0$, $\big(\ln(-x)\big)'=\dfrac{-1}{-x}=\dfrac1x$, com vam veure al tema de derivades.
* Les dues últimes files fan servir les funcions inverses de la tangent i del sinus: $\arctan x$ és l'angle, en radiants, la tangent del qual és $x$, i $\arcsin x$ és l'angle el sinus del qual és $x$. No cal saber-les derivar: n'hi ha prou de reconèixer aquests dos integrands quan apareguin.

## Integració de potències i polinomis

Amb la linealitat i la regla de la potència ja podem integrar **qualsevol polinomi** i moltes expressions amb arrels i fraccions. La clau és la mateixa que per derivar: escriure-ho tot com a potències de $x$ abans de començar.

$$\frac{1}{x^n}=x^{-n}\qquad\qquad\sqrt[n]{x^m}=x^{m/n}$$

!!! example "**Exemple 2:** monomis amb exponents negatius i fraccionaris"
    Calcula $\displaystyle\int\frac{3}{x^5}\,dx$ i $\displaystyle\int\sqrt[3]{x^2}\,dx$.

    * Escrivim la fracció com a potència negativa: $\dfrac{3}{x^5}=3x^{-5}$.

    $$\int3x^{-5}\,dx=3\cdot\frac{x^{-4}}{-4}+C=-\frac{3}{4x^4}+C$$

    * Escrivim l'arrel com a potència d'exponent fraccionari: $\sqrt[3]{x^2}=x^{2/3}$.

    $$\int x^{2/3}\,dx=\frac{x^{5/3}}{5/3}+C=\frac35\sqrt[3]{x^5}+C$$

!!! example "**Exemple 3:** un polinomi"
    Calcula $\displaystyle\int\left(4x^3-5x^2+\frac12\,x-7\right)dx$.

    Per la linealitat, integrem terme a terme amb la regla de la potència:

    $$\begin{aligned}&\int\left(4x^3-5x^2+\frac12\,x-7\right)dx\\[6pt]&\quad=4\cdot\frac{x^4}{4}-5\cdot\frac{x^3}{3}+\frac12\cdot\frac{x^2}{2}-7x+C\\[6pt]&\quad=x^4-\frac53\,x^3+\frac14\,x^2-7x+C\end{aligned}$$

    N'hi ha prou amb una sola constant $C$ per a tota la suma.

!!! example "**Exemple 4:** operacions prèvies"
    Calcula $\displaystyle\int(x+3)^2\,dx$ i $\displaystyle\int\frac{x^2-1}{\sqrt x}\,dx$.

    * Com que no hi ha regla del producte, desenvolupem el quadrat: $(x+3)^2=x^2+6x+9$.

    $$\int\left(x^2+6x+9\right)dx=\frac{x^3}{3}+3x^2+9x+C$$

    * Separem la fracció en dos termes i els escrivim com a potències: $\dfrac{x^2-1}{\sqrt x}=x^{3/2}-x^{-1/2}$.

    $$\begin{aligned}\int\left(x^{3/2}-x^{-1/2}\right)dx&=\frac{x^{5/2}}{5/2}-\frac{x^{1/2}}{1/2}+C\\[6pt]&=\frac25\sqrt{x^5}-2\sqrt x+C\end{aligned}$$

A l'apartat següent veurem que la primera integral també es pot calcular sense desenvolupar el quadrat.

!!! example "**Exemple 5:** amb la taula d'immediates"
    Calcula $\displaystyle\int\left(4e^x-3\cdot2^x+\frac5x-2\sin x\right)dx$.

    Integrem cada terme amb la fila corresponent de la taula:

    $$\begin{aligned}&\int\left(4e^x-3\cdot2^x+\frac5x-2\sin x\right)dx\\[6pt]&\quad=4e^x-\frac{3\cdot2^x}{\ln2}+5\ln\lvert x\rvert+2\cos x+C\end{aligned}$$

## Primitiva que passa per un punt

De totes les primitives $F(x)+C$, sovint només n'interessa una: la que compleix una condició, com ara passar per un punt donat. La condició fixa el valor de $C$. És el que fem a la física quan, a partir de la velocitat, trobem la posició sabent on era el mòbil en l'instant inicial.

!!! example "**Exemple 6:** una condició inicial"
    Troba la funció $F$ tal que $F'(x)=6x^2-4x+3$ i $F(1)=5$.

    * Totes les primitives: $F(x)=\displaystyle\int\left(6x^2-4x+3\right)dx=2x^3-2x^2+3x+C$.
    * Imposem la condició: $F(1)=2-2+3+C=3+C=5\ \Rightarrow\ C=2$.

    **Resposta:** $F(x)=2x^3-2x^2+3x+2$.

!!! example "**Exemple 7:** la posició d'un mòbil"
    Un mòbil es mou en línia recta amb velocitat $v(t)=3t^2-4$ (en m/s). Si a l'instant $t=0$ és a la posició $s=2\ \text{m}$, on és a l'instant $t=3\ \text{s}$?

    La posició és una primitiva de la velocitat: $s(t)=\displaystyle\int\left(3t^2-4\right)dt=t^3-4t+C$. Com que $s(0)=C=2$, tenim $s(t)=t^3-4t+2$ i

    $$s(3)=27-12+2=17\ \text{m}$$

## Taula resum

| Concepte | Expressió |
|:--|:--|
| primitiva de $f$ | $F$ tal que $F'=f$ |
| integral indefinida | $\int f(x)\,dx=F(x)+C$ |
| linealitat | $\int(k\,f\pm g)\,dx=k\int f\,dx\pm\int g\,dx$ |
| regla de la potència | $\int x^n\,dx=\dfrac{x^{n+1}}{n+1}+C$, si $n\neq-1$ |
| cas $n=-1$ | $\int\dfrac1x\,dx=\ln\lvert x\rvert+C$ |
| primitiva amb una condició | calcular $F+C$ i imposar la condició per trobar $C$ |
| comprovació | derivar el resultat ha de donar l'integrand |

La majoria de funcions que trobarem no són immediates, sinó compostes, com $(2x+5)^4$ o $e^{x^2}$. A l'apartat següent aprendrem a integrar-les llegint al revés la regla de la cadena.
