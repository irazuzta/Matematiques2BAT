# Integrals quasi immediates i canvi de variable

A l'apartat anterior hem integrat funcions en què la variable apareixia sola: $x^n$, $e^x$, $\sin x$… Però la majoria de funcions són **compostes**, com $(2x+5)^4$, $e^{5x}$ o $\ln\left(x^2+1\right)$. Per derivar-les fèiem servir la regla de la cadena; per integrar-les, la llegirem al revés.

## Regla de la cadena inversa

Recorda la regla de la cadena: si $F$ és derivable i $u=u(x)$ també ho és,

$$\Big(F\big(u(x)\big)\Big)'=F'\big(u(x)\big)\cdot u'(x)$$

Si llegim aquesta igualtat de dreta a esquerra, obtenim una regla d'integració.

!!! tip "Propietat: regla de la cadena inversa"
    Si $F$ és una primitiva de $f$, aleshores

    $$\int f\big(u(x)\big)\cdot u'(x)\,dx=F\big(u(x)\big)+C$$

És a dir: si l'integrand és una funció de la taula aplicada a una funció interior $u$, **multiplicada per la derivada** d'aquesta funció interior, la integral és immediata. Per això aquestes integrals s'anomenen **quasi immediates**. Cada fila de la taula d'immediates dona una fila nova, ara amb $u$ en lloc de $x$.

!!! tip "Propietat: integrals quasi immediates"
    | Tipus | Integral |
    |:--|:--|
    | potencial | $\displaystyle\int u^n\cdot u'\,dx=\frac{u^{n+1}}{n+1}+C$ ($n\neq-1$) |
    | logarítmic | $\displaystyle\int\frac{u'}{u}\,dx=\ln\lvert u\rvert+C$ |
    | exponencial | $\displaystyle\int e^u\cdot u'\,dx=e^u+C$ |
    | exponencial de base $a$ | $\displaystyle\int a^u\cdot u'\,dx=\frac{a^u}{\ln a}+C$ |
    | sinus | $\displaystyle\int\cos u\cdot u'\,dx=\sin u+C$ |
    | cosinus | $\displaystyle\int\sin u\cdot u'\,dx=-\cos u+C$ |
    | tangent | $\displaystyle\int\frac{u'}{\cos^2u}\,dx=\tan u+C$ |
    | arc tangent | $\displaystyle\int\frac{u'}{1+u^2}\,dx=\arctan u+C$ |

Per aplicar-la seguim sempre tres passos: **identificar** la funció interior $u$, **buscar** la seva derivada $u'$ a l'integrand i, si hi és, **aplicar** la fila de la taula que toca.

!!! example "**Exemple 1:** el quadrat d'un binomi"
    Calcula $\displaystyle\int(x+3)^2\,dx$ sense desenvolupar el quadrat.

    La funció interior és $u=x+3$, amb $u'=1$. El factor $1$ hi és, encara que no es vegi, i tenim l'estructura $\int u^2\cdot u'\,dx$:

    $$\int(x+3)^2\,dx=\int(x+3)^2\cdot1\,dx=\frac{(x+3)^3}{3}+C$$

A l'apartat anterior, desenvolupant el quadrat, havíem obtingut $\dfrac{x^3}{3}+3x^2+9x+C$. Si desenvolupem $\dfrac{(x+3)^3}{3}$ obtenim $\dfrac{x^3}{3}+3x^2+9x+9$: les dues respostes només es diferencien en la constant $9$, que queda absorbida per $C$. Totes dues són correctes.

## Ajust de constants

Sovint la derivada de la funció interior hi és «gairebé»: només hi falta un factor numèric. Com que les constants poden entrar i sortir de la integral, el podem afegir a dins i compensar-lo a fora amb el seu invers.

!!! example "**Exemple 2:** una exponencial"
    Calcula $\displaystyle\int e^{5x}\,dx$.

    La funció interior és $u=5x$, amb $u'=5$. Ens falta el $5$: el posem a dins i el compensem amb $\dfrac15$ a fora.

    $$\int e^{5x}\,dx=\frac15\int e^{5x}\cdot5\,dx=\frac15\,e^{5x}+C$$

!!! example "**Exemple 3:** un logaritme"
    Calcula $\displaystyle\int\frac{x^2}{x^3-1}\,dx$.

    El denominador és $u=x^3-1$, amb $u'=3x^2$. Al numerador hi ha $x^2$: hi falta el $3$.

    $$\begin{aligned}\int\frac{x^2}{x^3-1}\,dx&=\frac13\int\frac{3x^2}{x^3-1}\,dx\\[6pt]&=\frac13\ln\left\lvert x^3-1\right\rvert+C\end{aligned}$$

!!! example "**Exemple 4:** una potència amb arrel"
    Calcula $\displaystyle\int x\sqrt{x^2+1}\,dx$.

    Escrivim l'arrel com a potència: $\sqrt{x^2+1}=\left(x^2+1\right)^{1/2}$. Amb $u=x^2+1$ tenim $u'=2x$, i al costat hi ha $x$: hi falta el $2$.

    $$\begin{aligned}\int x\left(x^2+1\right)^{1/2}dx&=\frac12\int\left(x^2+1\right)^{1/2}\cdot2x\,dx\\[6pt]&=\frac12\cdot\frac{\left(x^2+1\right)^{3/2}}{3/2}+C\\[6pt]&=\frac13\sqrt{\left(x^2+1\right)^3}+C\end{aligned}$$

!!! warning "Compte: només es poden ajustar constants"
    El truc de multiplicar i dividir serveix per a **números**, no per a expressions amb $x$, perquè una $x$ no pot sortir de la integral. Per exemple, $\displaystyle\int e^{x^2}\,dx$ **no** és quasi immediata: caldria un factor $2x$ i no el podem fabricar. En canvi, $\displaystyle\int x\,e^{x^2}\,dx=\frac12\,e^{x^2}+C$ sí que ho és.

## Canvi de variable

Hi ha una manera més sistemàtica de fer el mateix que no obliga a «veure» quina constant falta: canviar de nom la funció interior i escriure tota la integral en termes de la nova variable. Per fer-ho necessitem donar sentit al símbol $dx$.

### Els diferencials

Considera la recta tangent a la gràfica de $u(x)$ en un punt $P$ d'abscissa $a$. Si ens desplacem una distància horitzontal $dx$, la tangent puja una distància $du$. Com que la tangent és una recta de pendent $u'(a)$, el quocient entre els dos desplaçaments és sempre el mateix:

$$\frac{du}{dx}=u'(a)\qquad\Longrightarrow\qquad du=u'(a)\,dx$$

Les quantitats $dx$ i $du$ s'anomenen **diferencials**: són longituds de segments i es poden manipular com nombres reals.

<div class="figura" markdown="1">
![Corba u de x i la seva tangent en un punt P; per a un mateix desplaçament horitzontal dx, la corba puja delta u i la tangent puja du](../img/integrals/diferencial.svg)
</div>

L'increment real de la funció, $\Delta u$, no coincideix amb el diferencial $du$, que mesura l'increment sobre la tangent. Però com més petit és $dx$, més s'acosten la corba i la tangent, i en el límit la diferència desapareix. Per això, dins d'una integral, podem escriure

$$du=u'(x)\,dx$$

i substituir l'una per l'altra. És la notació de Leibniz $\dfrac{du}{dx}$ funcionant com una autèntica fracció.

### El mètode

!!! tip "Propietat: integració per canvi de variable"
    1. **Triar:** anomenem $u$ la funció interior.
    2. **Diferenciar:** calculem $du=u'(x)\,dx$ i n'aïllem $dx$, o el grup de factors que acompanya $dx$.
    3. **Substituir:** escrivim tota la integral en funció de $u$ i $du$. No hi pot quedar cap $x$.
    4. **Integrar i desfer el canvi:** calculem la integral en $u$ i tornem a posar $u=u(x)$.

!!! example "**Exemple 5:** l'exponencial, amb canvi de variable"
    Calcula $\displaystyle\int e^{5x}\,dx$ amb el canvi $u=5x$.

    * Diferencial: $du=5\,dx\ \Rightarrow\ dx=\dfrac{du}{5}$.
    * Substituïm i integrem:

    $$\int e^{5x}\,dx=\int e^u\,\frac{du}{5}=\frac15\,e^u+C=\frac15\,e^{5x}+C$$

    El factor $\dfrac15$ apareix sol en substituir $dx$, sense haver de pensar què falta.

!!! example "**Exemple 6:** el diferencial absorbeix una $x$"
    Calcula $\displaystyle\int x\,e^{x^2+1}\,dx$.

    * Canvi: $u=x^2+1$.
    * Diferencial: $du=2x\,dx\ \Rightarrow\ x\,dx=\dfrac12\,du$. A la integral hi ha justament el grup $x\,dx$.
    * Substituïm i integrem:

    $$\begin{aligned}\int e^{x^2+1}\cdot x\,dx&=\int e^u\cdot\frac12\,du\\[6pt]&=\frac12\,e^u+C=\frac12\,e^{x^2+1}+C\end{aligned}$$

!!! example "**Exemple 7:** un logaritme a la funció interior"
    Calcula $\displaystyle\int\frac{\ln x}{x}\,dx$.

    * Canvi: $u=\ln x$.
    * Diferencial: $du=\dfrac1x\,dx$. A la integral hi ha el grup $\dfrac{dx}{x}$.
    * Substituïm i integrem:

    $$\int\ln x\cdot\frac{dx}{x}=\int u\,du=\frac{u^2}{2}+C=\frac{(\ln x)^2}{2}+C$$

!!! example "**Exemple 8:** potència del cosinus"
    Calcula $\displaystyle\int\sin x\cos^3x\,dx$.

    * Canvi: $u=\cos x$.
    * Diferencial: $du=-\sin x\,dx\ \Rightarrow\ \sin x\,dx=-du$.
    * Substituïm i integrem:

    $$\begin{aligned}\int\cos^3x\cdot\sin x\,dx&=\int u^3\cdot(-du)\\[6pt]&=-\frac{u^4}{4}+C=-\frac{\cos^4x}{4}+C\end{aligned}$$

Comprova sempre el resultat derivant: per exemple, $\left(-\dfrac{\cos^4x}{4}\right)'=-\dfrac{4\cos^3x\cdot(-\sin x)}{4}=\sin x\cos^3x$.

## Taula resum

| Si a l'integrand hi ha… | Fes… |
|:--|:--|
| una funció de la taula aplicada a $u$ i el factor $u'$ | aplicar directament la taula de quasi immediates |
| $u'$ llevat d'una constant | multiplicar i dividir per aquesta constant |
| una fracció amb la derivada del denominador al numerador | tipus logarítmic: $\ln\lvert u\rvert$ |
| una funció interior i un grup de factors que és $du$ | canvi de variable $u=u(x)$ |
| un factor amb $x$ que no és $u'$ | no és quasi immediata: cal un altre mètode |

Ja sabem calcular moltes primitives. A l'apartat següent tornarem al segon problema del càlcul integral, el de l'àrea, i descobrirem que les primitives en són la clau.
