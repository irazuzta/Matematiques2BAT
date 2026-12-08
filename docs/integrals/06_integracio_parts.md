# Integració per parts

Amb les integrals immediates i el canvi de variable podem integrar moltes funcions, però no productes tan senzills com $x\,e^x$ o $x\sin x$, ni tan sols $\ln x$, que no és a la taula. Al primer apartat hem vist que no hi ha cap regla per integrar un producte factor a factor. En canvi, sí que hi ha una regla per **derivar** un producte, i llegint-la al revés n'obtindrem un mètode: la **integració per parts**. Aquest apartat és un **apartat extra**, que va més enllà del que es demana a les PAU.

## La fórmula

Siguin $u=u(x)$ i $v=v(x)$ dues funcions derivables. La regla del producte diu que

$$(u\cdot v)'=u'\cdot v+u\cdot v'$$

Integrant els dos costats, $u\cdot v=\displaystyle\int u'\,v\,dx+\int u\,v'\,dx$. Si aïllem l'última integral i escrivim els diferencials $du=u'\,dx$ i $dv=v'\,dx$, obtenim la fórmula.

!!! tip "Propietat: integració per parts"
    Si $u$ i $v$ són funcions derivables,

    $$\int u\,dv=u\cdot v-\int v\,du$$

La fórmula no resol la integral, sinó que la **transforma** en una altra, $\int v\,du$. Té sentit quan la integral nova és més fàcil que l'original. Per aplicar-la:

1. Partim l'integrand en dues parts: una és $u$ i l'altra, juntament amb $dx$, és $dv$.
2. Derivem $u$ per obtenir $du$ i integrem $dv$ per obtenir $v$ (sense constant).
3. Apliquem la fórmula i calculem la integral nova.

!!! example "**Exemple 1:** polinomi per exponencial"
    Calcula $\displaystyle\int x\,e^x\,dx$.

    Triem $u=x$, que es simplifica en derivar, i $dv=e^x\,dx$, que és fàcil d'integrar:

    $$\begin{aligned}u&=x&\quad du&=dx\\dv&=e^x\,dx&\quad v&=e^x\end{aligned}$$

    $$\begin{aligned}\int x\,e^x\,dx&=x\,e^x-\int e^x\,dx\\[6pt]&=x\,e^x-e^x+C=(x-1)\,e^x+C\end{aligned}$$

!!! warning "Compte: la tria importa"
    Si a l'exemple 1 haguéssim triat $u=e^x$ i $dv=x\,dx$, tindríem $v=\dfrac{x^2}{2}$ i la integral nova seria $\displaystyle\int\frac{x^2}{2}\,e^x\,dx$, **més difícil** que l'original. Si la integral nova es complica, canvia la tria.

Com a regla pràctica, es tria com a $u$ el factor que **es simplifica en derivar-lo** i com a $dv$ el que **sabem integrar**:

| Producte de… | $u$ | $dv$ |
|:--|:--|:--|
| polinomi i exponencial | el polinomi | l'exponencial |
| polinomi i sinus o cosinus | el polinomi | el sinus o el cosinus |
| polinomi i logaritme | el logaritme | el polinomi |
| exponencial i sinus o cosinus | qualsevol dels dos | l'altre |

!!! example "**Exemple 2:** polinomi per sinus"
    Calcula $\displaystyle\int x\sin x\,dx$.

    $$\begin{aligned}u&=x&\quad du&=dx\\dv&=\sin x\,dx&\quad v&=-\cos x\end{aligned}$$

    $$\begin{aligned}\int x\sin x\,dx&=-x\cos x-\int(-\cos x)\,dx\\[6pt]&=-x\cos x+\sin x+C\end{aligned}$$

!!! example "**Exemple 3:** la integral del logaritme"
    Calcula $\displaystyle\int\ln x\,dx$.

    No hi ha cap producte a la vista, però podem escriure l'integrand com $\ln x\cdot1$. El logaritme no el sabem integrar, però sí derivar:

    $$\begin{aligned}u&=\ln x&\quad du&=\frac1x\,dx\\dv&=dx&\quad v&=x\end{aligned}$$

    $$\int\ln x\,dx=x\ln x-\int x\cdot\frac1x\,dx=x\ln x-x+C$$

!!! example "**Exemple 4:** polinomi per logaritme"
    Calcula $\displaystyle\int x\ln x\,dx$.

    El logaritme fa de $u$, perquè en derivar-lo desapareix:

    $$\begin{aligned}u&=\ln x&\quad du&=\frac1x\,dx\\dv&=x\,dx&\quad v&=\frac{x^2}{2}\end{aligned}$$

    $$\begin{aligned}\int x\ln x\,dx&=\frac{x^2}{2}\ln x-\int\frac{x^2}{2}\cdot\frac1x\,dx\\[6pt]&=\frac{x^2}{2}\ln x-\frac{x^2}{4}+C\end{aligned}$$

## Aplicar la fórmula més d'una vegada

Si el polinomi és de grau $2$ o més, cada aplicació en rebaixa el grau en una unitat. Cal aplicar la fórmula tantes vegades com indiqui el grau.

!!! example "**Exemple 5:** dues vegades seguides"
    Calcula $\displaystyle\int x^2e^x\,dx$.

    * Primera vegada, amb $u=x^2$ i $dv=e^x\,dx$ ($du=2x\,dx$, $v=e^x$):

    $$\int x^2e^x\,dx=x^2e^x-\int2x\,e^x\,dx$$

    * La integral nova és la de l'exemple 1 multiplicada per $2$: $\displaystyle\int2x\,e^x\,dx=2(x-1)\,e^x$. Per tant,

    $$\begin{aligned}\int x^2e^x\,dx&=x^2e^x-2(x-1)\,e^x+C\\[6pt]&=\left(x^2-2x+2\right)e^x+C\end{aligned}$$

!!! example "**Exemple 6:** una integral que torna a aparèixer"
    Calcula $I=\displaystyle\int e^x\sin x\,dx$.

    * Amb $u=\sin x$ i $dv=e^x\,dx$:

    $$I=e^x\sin x-\int e^x\cos x\,dx$$

    * Tornem a aplicar la fórmula a la integral nova, amb $u=\cos x$ i $dv=e^x\,dx$:

    $$\begin{aligned}\int e^x\cos x\,dx&=e^x\cos x+\int e^x\sin x\,dx\\[6pt]&=e^x\cos x+I\end{aligned}$$

    * Substituint, ens torna a aparèixer la integral de partida:

    $$\begin{gathered}I=e^x\sin x-e^x\cos x-I\\[6pt]\Rightarrow\quad 2I=e^x\left(\sin x-\cos x\right)\end{gathered}$$

    **Resultat:** $\displaystyle\int e^x\sin x\,dx=\frac{e^x\left(\sin x-\cos x\right)}{2}+C$.

    Aquestes integrals s'anomenen **cícliques**: en lloc de calcular la integral, l'aïllem com si fos una incògnita.

## Integrals definides per parts

En una integral definida, la part $u\cdot v$ també s'avalua entre els límits:

$$\int_a^b u\,dv=\Big[u\cdot v\Big]_a^b-\int_a^b v\,du$$

Sovint és més còmode calcular primer la primitiva i aplicar la regla de Barrow al final.

!!! example "**Exemple 7:** àrea sota el logaritme"
    Calcula l'àrea compresa entre la gràfica de $f(x)=\ln x$, l'eix $OX$ i la recta $x=e$.

    El logaritme talla l'eix en $x=1$ i és positiu per a $x>1$. Amb la primitiva de l'exemple 3:

    $$\begin{aligned}\text{Àrea}&=\int_1^e\ln x\,dx=\Big[x\ln x-x\Big]_1^e\\[6pt]&=(e-e)-(0-1)=1\ \text{u}^2\end{aligned}$$

## Taula resum

| Pas | Què cal fer |
|:--|:--|
| fórmula | $\int u\,dv=u\,v-\int v\,du$ |
| tria de $u$ | el factor que es simplifica en derivar (logaritme, polinomi) |
| tria de $dv$ | el factor que sabem integrar (exponencial, sinus, cosinus, potència) |
| polinomi de grau $n$ | aplicar la fórmula $n$ vegades |
| integral cíclica | aplicar-la dues vegades i aïllar la integral |
| comprovació | derivar el resultat |

A l'apartat següent veurem com integrar una altra família de funcions que no és a la taula: els quocients de polinomis.
