# Aplicació: el treball d'una força

La relació entre àrea i primitiva no és només un resultat geomètric. Moltes magnituds de la física es defineixen com l'**acumulació** de petites contribucions, i la integral és l'eina per sumar-les. En aquest apartat ho veurem amb el **treball** que fa una força, i acabarem amb un altre exemple conegut: el desplaçament d'un mòbil a partir de la seva velocitat.

## Treball amb una força constant

Com s'estudia a física, quan una força constant $F$ desplaça un objecte una distància $\Delta x$ en la seva mateixa direcció, el **treball** que fa és

$$W=F\cdot\Delta x$$

Si fem la gràfica de la força en funció de la posició, és una recta horitzontal, i el treball és l'àrea del rectangle de base $\Delta x$ i altura $F$. Si doblem o tripliquem el desplaçament, l'àrea, i per tant el treball, es doblen o es tripliquen. La força és la **constant de proporcionalitat** entre treball i desplaçament:

$$F=\frac{\Delta W}{\Delta x}$$

## Treball amb una força variable

Què passa si la força canvia a mesura que l'objecte es mou, com quan estirem una molla? Ja no podem multiplicar una força per una distància. Però podem fer el mateix que amb les sumes de Riemann: dividir el desplaçament en trossos petits $\Delta x$, en cadascun dels quals la força és gairebé constant, i sumar els treballs de cada tros.

<div class="figura" markdown="1">
![Gràfica d'una força variable F de x amb rectangles sota la corba; la suma de les àrees dels rectangles aproxima el treball](../img/integrals/treball_variable.svg)
</div>

$$W\approx F(x_1)\,\Delta x+F(x_2)\,\Delta x+\dots+F(x_n)\,\Delta x$$

Quan els trossos es fan infinitament petits, la força en cada un és exactament constant, el quocient $\dfrac{\Delta W}{\Delta x}$ es converteix en una derivada i la suma, en una integral:

$$F(x)=\frac{dW}{dx}\qquad\Longrightarrow\qquad dW=F(x)\,dx$$

!!! abstract "Definició: treball d'una força variable"
    Si una força $F(x)$, que depèn de la posició, desplaça un objecte des de $x=a$ fins a $x=b$ en la seva mateixa direcció, el **treball** que fa és

    $$W=\int_a^b F(x)\,dx$$

    Geomètricament, és l'àrea compresa entre la gràfica de la força i l'eix d'abscisses entre $a$ i $b$.

Si la força és constant, la integral torna a donar $F\cdot(b-a)$: la definició nova generalitza la que ja coneixíem.

## La llei de Hooke

Quan estirem una molla, com més l'allarguem més força hem de fer. Segons la **llei de Hooke**, la força necessària per mantenir-la allargada una distància $x$ respecte de la posició de repòs és proporcional a l'allargament:

$$F(x)=k\,x$$

on $k$ és la **constant elàstica** de la molla, que es mesura en $\text{N/m}$.

!!! example "**Exemple 1:** el treball per estirar una molla"
    Calcula el treball necessari per estirar una molla de constant $k$ des de la posició de repòs, $x=0$, fins a un allargament $d$.

    $$W=\int_0^d k\,x\,dx=\left[\frac{k\,x^2}{2}\right]_0^d=\frac12\,k\,d^2$$

    <div class="figura" markdown="1">
    ![Gràfica de la força F de x igual a kx entre 0 i d; el treball és l'àrea del triangle de base d i altura kd](../img/integrals/treball_hooke.svg)
    </div>

    El resultat coincideix amb la geometria: la gràfica de $F(x)=kx$ és una recta i l'àrea sota ella és un triangle de base $d$ i altura $kd$, d'àrea $\dfrac12\,k\,d^2$.

Fixa't que el treball no és proporcional a l'allargament, sinó al seu **quadrat**: estirar el doble costa quatre vegades més.

!!! example "**Exemple 2:** el segon tram costa més"
    Una molla té constant elàstica $k=200\ \text{N/m}$. Calcula el treball necessari per allargar-la $10\ \text{cm}$ des del repòs, i el necessari per allargar-la $10\ \text{cm}$ més.

    Treballem en unitats del sistema internacional: $10\ \text{cm}=0{,}1\ \text{m}$.

    $$\begin{gathered}W_1=\int_0^{0{,}1}200\,x\,dx=\Big[100\,x^2\Big]_0^{0{,}1}=1\ \text{J}\\[6pt]W_2=\int_{0{,}1}^{0{,}2}200\,x\,dx=\Big[100\,x^2\Big]_{0{,}1}^{0{,}2}=4-1=3\ \text{J}\end{gathered}$$

    El segon tram de $10\ \text{cm}$ costa el triple que el primer, perquè la molla ja està estirada i fa més força.

!!! example "**Exemple 3:** una força que no és lineal"
    Una força $F(x)=6x^2+2\ \text{N}$ actua sobre un objecte que es desplaça des de $x=0$ fins a $x=3\ \text{m}$. Calcula el treball que fa.

    $$\begin{aligned}W&=\int_0^3\left(6x^2+2\right)dx=\Big[2x^3+2x\Big]_0^3\\[6pt]&=54+6=60\ \text{J}\end{aligned}$$

## Desplaçament a partir de la velocitat

La mateixa idea serveix per a qualsevol magnitud que sigui el ritme de canvi d'una altra. Per exemple, la velocitat és la derivada de la posició, $v(t)=s'(t)$. Pel teorema fonamental, el desplaçament entre dos instants és la integral de la velocitat:

$$s(t_2)-s(t_1)=\int_{t_1}^{t_2}v(t)\,dt$$

Geomètricament, el desplaçament és l'àrea sota la gràfica de la velocitat, com ja vas veure a física per al moviment uniforme (un rectangle) i l'uniformement accelerat (un trapezi).

!!! example "**Exemple 4:** la distància recorreguda per un cotxe que frena"
    Un cotxe que va a $20\ \text{m/s}$ comença a frenar, i la seva velocitat és $v(t)=20-4t$ fins que s'atura. Quina distància recorre fins a aturar-se?

    El cotxe s'atura quan $v(t)=0$, és a dir, en $t=5\ \text{s}$. Com que la velocitat és positiva en $[0,5]$:

    $$\int_0^5(20-4t)\,dt=\Big[20t-2t^2\Big]_0^5=100-50=50\ \text{m}$$

## Taula resum

| Magnitud | Integral |
|:--|:--|
| treball d'una força variable | $W=\int_a^b F(x)\,dx$ |
| treball per estirar una molla (Hooke) | $W=\int_0^d kx\,dx=\frac12\,k\,d^2$ |
| desplaçament a partir de la velocitat | $\int_{t_1}^{t_2}v(t)\,dt$ |

Amb això acabem els continguts que entren a les PAU. Els dos apartats següents són **apartats extra**: dos mètodes d'integració, per parts i de funcions racionals, que permeten calcular moltes primitives que encara no sabem fer.
