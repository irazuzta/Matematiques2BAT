# Càlcul d'àrees

A l'apartat anterior hem vist que la integral definida és una àrea **amb signe**: les zones per sota de l'eix resten. Però quan l'enunciat demana una àrea, demana una superfície, que sempre és positiva. En aquest apartat veurem com calcular l'**àrea geomètrica** d'una regió limitada per una corba i l'eix d'abscisses i, després, la d'una regió limitada per **dues corbes**. És un dels exercicis més habituals de les PAU.

## Àrea entre una corba i l'eix d'abscisses

A l'exemple del sinus de l'apartat anterior, la integral entre $0$ i $2\pi$ valia $0$, però la regió té dos arcs d'àrea $2$ cadascun. Per obtenir l'àrea, cal separar les zones positives de les negatives i sumar-ne els **valors absoluts**. Les zones canvien de signe als punts on la gràfica talla l'eix, és a dir, a les solucions de $f(x)=0$.

!!! tip "Propietat: àrea entre una corba i l'eix OX"
    Per calcular l'àrea compresa entre la gràfica d'una funció contínua $f$ i l'eix $OX$ en l'interval $[a,b]$:

    1. **Talls amb l'eix:** resolem $f(x)=0$ i ens quedem amb les solucions $c_1<c_2<\dots$ que són dins de $(a,b)$.
    2. **Divisió:** partim l'interval amb aquests punts. En cada tros, $f$ té signe constant.
    3. **Integrals parcials:** calculem la integral de cada tros amb la regla de Barrow.
    4. **Suma:** l'àrea és la suma dels valors absoluts de les integrals parcials.

    Per exemple, si només hi ha un tall $c$:

    $$\text{Àrea}=\left\lvert\int_a^c f(x)\,dx\right\rvert+\left\lvert\int_c^b f(x)\,dx\right\rvert$$

!!! warning "Compte: no integris d'una tirada"
    Si $f$ canvia de signe dins de l'interval, $\left\lvert\displaystyle\int_a^b f(x)\,dx\right\rvert$ **no** és l'àrea: el valor absolut s'ha d'aplicar a cada tros per separat, abans de sumar. Busca sempre primer els talls amb l'eix, encara que l'enunciat no els demani.

!!! example "**Exemple 1:** l'àrea del sinus"
    Calcula l'àrea compresa entre la gràfica de $f(x)=\sin x$ i l'eix $OX$ en $[0,2\pi]$.

    * Talls: $\sin x=0$ dins de $(0,2\pi)$ només en $x=\pi$.
    * Integrals parcials:

    $$\begin{gathered}\int_0^{\pi}\sin x\,dx=\Big[-\cos x\Big]_0^{\pi}=1+1=2\\[6pt]\int_{\pi}^{2\pi}\sin x\,dx=\Big[-\cos x\Big]_{\pi}^{2\pi}=-1-1=-2\end{gathered}$$

    * Àrea: $\lvert2\rvert+\lvert-2\rvert=4$ unitats quadrades.

!!! example "**Exemple 2:** una funció cúbica"
    Calcula l'àrea compresa entre la gràfica de $f(x)=x^3-x$ i l'eix $OX$.

    * Talls: $x^3-x=x\left(x^2-1\right)=0\ \Leftrightarrow\ x=-1,\ x=0,\ x=1$. Com que no ens donen cap interval, la regió és la que tanquen la corba i l'eix entre el primer tall i l'últim: $[-1,1]$, partit en $[-1,0]$ i $[0,1]$.
    * Amb la primitiva $F(x)=\dfrac{x^4}{4}-\dfrac{x^2}{2}$:

    $$\begin{aligned}\int_{-1}^{0}\left(x^3-x\right)dx&=F(0)-F(-1)\\[6pt]&=0-\left(\frac14-\frac12\right)=\frac14\\[12pt]\int_{0}^{1}\left(x^3-x\right)dx&=F(1)-F(0)\\[6pt]&=\left(\frac14-\frac12\right)-0=-\frac14\end{aligned}$$

    * Àrea: $\dfrac14+\dfrac14=\dfrac12$ unitats quadrades.

    La integral entre $-1$ i $1$ valdria $0$: la funció és senar i les dues zones es compensen.

<div class="figura" markdown="1">
![Gràfica de x al cub menys x: zona blava per sobre de l'eix entre menys 1 i 0, de valor un quart, i zona vermella per sota entre 0 i 1, de valor menys un quart](../img/integrals/area_cubica.svg)
</div>

!!! example "**Exemple 3:** la paràbola de l'apartat anterior"
    Calcula l'àrea compresa entre la gràfica de $f(x)=x^2-4$ i l'eix $OX$ en $[1,5]$.

    A l'apartat anterior hem calculat $\displaystyle\int_1^5\left(x^2-4\right)dx=\frac{76}{3}$. Però $f$ s'anul·la en $x=2$, dins de l'interval, i les dues integrals parcials són $-\dfrac53$ i $27$. L'àrea és

    $$\text{Àrea}=\left\lvert-\frac53\right\rvert+\lvert27\rvert=\frac{86}{3}\approx28{,}67\ \text{u}^2$$

## Àrea entre dues corbes

Considerem ara la regió compresa entre les gràfiques de dues funcions $f$ i $g$ en un interval $[a,b]$, amb $f$ per sobre de $g$.

<div class="figura" markdown="1">
![Regió verda compresa entre una corba superior f i una corba inferior g, entre les rectes verticals x igual a a i x igual a b](../img/integrals/area_entre_corbes.svg)
</div>

Si totes dues són positives, l'àrea de la regió és l'àrea sota $f$ menys l'àrea sota $g$. Per la linealitat de la integral, això és la integral de la diferència.

!!! tip "Propietat: àrea entre dues corbes"
    Si $f$ i $g$ són contínues i $f(x)\geq g(x)$ en $[a,b]$, l'àrea de la regió compresa entre les seves gràfiques és

    $$\text{Àrea}=\int_a^b\big(f(x)-g(x)\big)\,dx$$

    La fórmula val també si les funcions són negatives: la diferència $f(x)-g(x)$ és la distància vertical entre les dues corbes, que no depèn de la posició de l'eix.

Si no sabem quina és la de sobre, o si les corbes es creuen dins de l'interval, apliquem el mateix protocol que amb l'eix a la funció diferència $h(x)=f(x)-g(x)$: els talls entre les corbes són les solucions de $f(x)=g(x)$, i l'àrea és la suma dels valors absoluts de les integrals de $f-g$ en cada tros. Així no cal saber quina corba és la de sobre.

!!! example "**Exemple 4:** paràbola i recta"
    Calcula l'àrea de la regió tancada per $f(x)=-x^2+4x$ i $g(x)=x$.

    * Talls: $-x^2+4x=x\ \Leftrightarrow\ x^2-3x=0\ \Leftrightarrow\ x=0,\ x=3$.
    * Quina és la de sobre? En un punt intermedi, $f(1)=3$ i $g(1)=1$: la paràbola està per sobre de la recta en $[0,3]$.
    * Integrem la diferència:

    $$\begin{aligned}\text{Àrea}&=\int_0^3\big(\left(-x^2+4x\right)-x\big)\,dx\\[6pt]&=\int_0^3\left(-x^2+3x\right)dx=\left[-\frac{x^3}{3}+\frac{3x^2}{2}\right]_0^3\\[6pt]&=-9+\frac{27}{2}=\frac92=4{,}5\ \text{u}^2\end{aligned}$$

<div class="figura" markdown="1">
![Regió verda tancada entre la paràbola f de x igual a menys x quadrat més 4x i la recta g de x igual a x, entre els punts de tall 0 i 3](../img/integrals/area_parabola_recta.svg)
</div>

!!! note "Una altra manera: resta de superfícies"
    El mateix resultat s'obté restant dues àrees. L'àrea sota la paràbola entre $0$ i $3$ és

    $$\begin{aligned}\int_0^3\left(-x^2+4x\right)dx&=\left[-\frac{x^3}{3}+2x^2\right]_0^3\\[6pt]&=-9+18=9\end{aligned}$$

    La recta $y=x$ forma amb l'eix, entre $0$ i $3$, un triangle de base $3$ i altura $3$, d'àrea $\dfrac{3\cdot3}{2}=4{,}5$. L'àrea entre les dues corbes és la diferència: $9-4{,}5=4{,}5$.

!!! example "**Exemple 5:** dues corbes que es creuen"
    Calcula l'àrea de la regió tancada per les gràfiques de $y=x^3$ i $y=x$.

    * Talls: $x^3=x\ \Leftrightarrow\ x\left(x^2-1\right)=0\ \Leftrightarrow\ x=-1,\ x=0,\ x=1$. Hi ha dues regions: $[-1,0]$ i $[0,1]$.
    * Integrem la diferència $h(x)=x^3-x$ en cada tros (és la funció de l'exemple 2):

    $$\begin{gathered}\int_{-1}^{0}\left(x^3-x\right)dx=\frac14\\[6pt]\int_{0}^{1}\left(x^3-x\right)dx=-\frac14\end{gathered}$$

    * Àrea: $\dfrac14+\dfrac14=\dfrac12$ unitats quadrades.

    Entre $-1$ i $0$ la cúbica queda per sobre de la recta, i entre $0$ i $1$, per sota. Si haguéssim integrat $x^3-x$ de $-1$ a $1$ d'una tirada, hauríem obtingut $0$.

<div class="figura" markdown="1">
![Les gràfiques de y igual a x al cub i y igual a x es tallen en menys 1, 0 i 1 i tanquen dues regions verdes iguals](../img/integrals/area_cubica_recta.svg)
</div>

!!! example "**Exemple 6:** funcions trigonomètriques i potències"
    Calcula l'àrea compresa entre $f(x)=\sin x$ i $g(x)=x^2$ en l'interval $[0;\,0{,}5]$.

    Les dues gràfiques es tallen en $x=0$ i tornen a fer-ho prop de $x\approx0{,}88$, fora de l'interval. Com que en $x=0{,}5$ tenim $\sin0{,}5\approx0{,}48>0{,}25$, el sinus queda per sobre a tot l'interval:

    $$\begin{aligned}\text{Àrea}&=\int_0^{0{,}5}\left(\sin x-x^2\right)dx=\left[-\cos x-\frac{x^3}{3}\right]_0^{0{,}5}\\[6pt]&=\left(-\cos0{,}5-\frac{0{,}125}{3}\right)-(-1)\approx0{,}08\ \text{u}^2\end{aligned}$$

    Recorda que, en integrar funcions trigonomètriques, la calculadora ha de ser en **radiants**.

## Taula resum

| Situació | Àrea |
|:--|:--|
| $f\geq0$ en $[a,b]$ | $\int_a^b f(x)\,dx$ |
| $f\leq0$ en $[a,b]$ | $-\int_a^b f(x)\,dx$ |
| $f$ canvia de signe | partir pels talls amb l'eix i sumar valors absoluts |
| entre dues corbes, $f\geq g$ | $\int_a^b(f-g)\,dx$ |
| entre dues corbes que es creuen | partir pels talls de $f=g$ i sumar els valors absoluts de $\int(f-g)$ |
| regió tancada sense interval donat | els límits d'integració són els punts de tall |

Fins ara hem fet servir la integral per calcular superfícies. A l'apartat següent veurem que la mateixa idea, sumar infinits trossos petits, permet calcular magnituds físiques com el **treball** d'una força.
