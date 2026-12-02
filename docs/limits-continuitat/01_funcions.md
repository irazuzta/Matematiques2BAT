# Repàs de funcions

Tot aquest curs d'anàlisi gira al voltant de les **funcions**: en calcularem límits, estudiarem si són contínues, les derivarem i les integrarem. Per això comencem repassant les idees de 1r que farem servir constantment: què és una funció, com se'n calcula el domini, com són les funcions de referència i com es combinen entre elles.

!!! note "Comprova què recordes"
    Abans de començar, intenta resoldre aquestes qüestions. Si les resols sense dificultat, pots passar directament a l'apartat següent; si no, cada solució t'indica què has de repassar.

    1. Determina el domini de $f(x)=\dfrac{2x-1}{x^2-9}$.
    2. Troba el domini de $g(x)=\sqrt{3x-6}$.
    3. Quin és el domini de $h(x)=\ln\left(x^2-4\right)$?
    4. Donada $f(x)=\begin{cases} x^2-1, & x<1\\ 2x+1, & x\geq 1\end{cases}$, calcula $f(-2)$, $f(1)$ i $f(3)$.
    5. Troba el vèrtex i els punts de tall amb l'eix $X$ de la paràbola $y=x^2-6x+5$.
    6. Donades $f(x)=\dfrac{1}{x-1}$ i $g(x)=\sqrt{x}$, troba l'expressió de $(g\circ f)(x)$.

??? note "Mostra les solucions"
    1. $x^2-9=0 \Rightarrow x=\pm3$. Per tant, $\operatorname{Dom}(f)=\mathbb{R}\setminus\{-3,\,3\}$. *(Repassa l'exemple 1.)*
    2. Cal que $3x-6\geq0 \Rightarrow x\geq2$. Per tant, $\operatorname{Dom}(g)=[2,+\infty)$. *(Repassa l'exemple 2.)*
    3. Cal que $x^2-4>0 \Rightarrow x<-2$ o $x>2$. Per tant, $\operatorname{Dom}(h)=(-\infty,-2)\cup(2,+\infty)$. *(Repassa l'exemple 3.)*
    4. Com que $-2<1$, $f(-2)=(-2)^2-1=3$. Com que $1\geq1$ i $3\geq1$, $f(1)=2\cdot1+1=3$ i $f(3)=2\cdot3+1=7$. *(Repassa l'exemple 4.)*
    5. $x_v=-\dfrac{-6}{2}=3$ i $y_v=9-18+5=-4$, de manera que el vèrtex és $V(3,-4)$. Talls amb l'eix $X$: $x^2-6x+5=0 \Rightarrow x=1$ i $x=5$, és a dir, $(1,0)$ i $(5,0)$. *(Repassa l'exemple 5.)*
    6. $(g\circ f)(x)=g\left(\dfrac{1}{x-1}\right)=\sqrt{\dfrac{1}{x-1}}=\dfrac{1}{\sqrt{x-1}}$, definida per a $x>1$. *(Repassa l'exemple 6.)*

## Funció real de variable real

!!! abstract "Definició: funció real de variable real"
    Una **funció real de variable real** és una correspondència que assigna a cada valor d'un subconjunt $D\subseteq\mathbb{R}$ **un únic** valor real. S'escriu

    $$f\colon D\subseteq\mathbb{R}\longrightarrow\mathbb{R},\qquad x\longmapsto y=f(x).$$

Un valor qualsevol de $D$ s'escriu amb una lletra, habitualment $x$, i s'anomena **variable independent**. El valor que li assigna la funció, $y=f(x)$, és la **variable dependent**, perquè depèn del valor que donem a $x$.

## El domini

Sovint una funció ve donada només per la seva expressió, $f(x)=\dots$, sense dir quins valors pot prendre la $x$. Aleshores cal trobar-los: és el conjunt on l'expressió té sentit.

!!! abstract "Definició: domini d'una funció"
    El **domini** d'una funció $f$, que escriurem $\operatorname{Dom}(f)$, és el conjunt de valors reals $x$ per als quals es pot calcular $f(x)$.

Les restriccions surten sempre de tres operacions: **dividir** (el denominador no pot ser zero), fer una **arrel d'índex parell** (el radicand no pot ser negatiu) i fer un **logaritme** (l'argument ha de ser positiu). La taula recull el domini de les funcions de referència ($p$ i $q$ són polinomis, i la base $a$ compleix $a>0$, $a\neq1$):

| Funció | Domini |
|:--|:--|
| Polinòmica, $p(x)$ | $\mathbb{R}$ |
| Racional, $\dfrac{p(x)}{q(x)}$ | $\mathbb{R}$ menys les arrels de $q(x)$ |
| Arrel d'índex parell, $\sqrt[n]{g(x)}$ | on $g(x)\geq0$ |
| Arrel d'índex senar, $\sqrt[n]{g(x)}$ | el domini de $g(x)$ |
| Exponencial, $a^{x}$ | $\mathbb{R}$ |
| Logarítmica, $\log_a g(x)$ | on $g(x)>0$ |
| Sinus i cosinus | $\mathbb{R}$ |
| Tangent, $\tan x=\dfrac{\sin x}{\cos x}$ | $\mathbb{R}$ menys $\dfrac{\pi}{2}+k\pi$, $k\in\mathbb{Z}$ |
| Valor absolut, $\lvert x\rvert$ | $\mathbb{R}$ |

!!! example "**Exemple 1:** una funció racional"
    Calcula el domini de $f(x)=\dfrac{x-1}{x^2-4}$.

    Hem d'excloure els valors que anul·len el denominador:

    $$x^2-4=(x-2)(x+2)=0 \;\Longrightarrow\; x=\pm2.$$

    Per tant, $\operatorname{Dom}(f)=\mathbb{R}\setminus\{-2,\,2\}$.

!!! example "**Exemple 2:** una arrel quadrada"
    Calcula el domini de $f(x)=\sqrt{3x-6}$.

    El radicand no pot ser negatiu:

    $$3x-6\geq0 \;\Longrightarrow\; x\geq2.$$

    Per tant, $\operatorname{Dom}(f)=[2,+\infty)$.

!!! example "**Exemple 3:** un logaritme"
    Calcula el domini de $f(x)=\log_3(x-1)$.

    L'argument del logaritme ha de ser estrictament positiu:

    $$x-1>0 \;\Longrightarrow\; x>1.$$

    Per tant, $\operatorname{Dom}(f)=(1,+\infty)$.

!!! warning "Compte: arrel i logaritme no tenen la mateixa condició"
    En una arrel d'índex parell el radicand pot ser **zero** ($\geq0$); en un logaritme, l'argument ha de ser **estrictament positiu** ($>0$). Per això $[2,+\infty)$ inclou el $2$ i $(1,+\infty)$ no inclou l'$1$.

## Funcions definides a trossos

Una **funció definida a trossos** fa servir una expressió diferent a cada interval:

$$
f(x)=\begin{cases}
g_1(x), & x\in D_1\\
g_2(x), & x\in D_2
\end{cases}
$$

Per calcular una imatge, primer mirem a quin tros pertany la $x$ i després fem servir l'expressió d'aquell tros. Per trobar el domini, estudiem cada expressió **només dins del seu interval**: el domini de $f$ és la unió dels trossos on cada expressió té sentit.

!!! example "**Exemple 4:** domini d'una funció a trossos"
    Calcula el domini de $f(x)=\begin{cases}\dfrac{1}{x+1}, & x<0\\[6pt] \sqrt{x-2}, & x\geq0\end{cases}$.

    * Per a $x<0$: l'expressió $\dfrac{1}{x+1}$ no està definida en $x=-1$, que **sí** que és a l'interval $(-\infty,0)$. L'hem d'excloure.
    * Per a $x\geq0$: l'expressió $\sqrt{x-2}$ necessita $x\geq2$. Els valors de $[0,2)$ no tenen imatge.

    Per tant, $\operatorname{Dom}(f)=(-\infty,-1)\cup(-1,0)\cup[2,+\infty)$.

## Les funcions de referència

Ja coneixes la gràfica de les funcions més habituals. Recordem-ne les característiques que farem servir per representar-les ràpidament.

!!! tip "Rectes i paràboles"
    * **Recta** $f(x)=mx+n$: $m$ és el **pendent** i $n$ l'**ordenada a l'origen**. Per dibuixar-la n'hi ha prou amb dos punts.
    * **Paràbola** $f(x)=ax^2+bx+c$:
        * Si $a>0$ és **convexa** ($\cup$); si $a<0$, **còncava** ($\cap$).
        * El **vèrtex** és a $x_v=-\dfrac{b}{2a}$.
        * Els talls amb l'eix $X$ són les solucions d'$ax^2+bx+c=0$, i el tall amb l'eix $Y$ és el punt $(0,c)$.

!!! example "**Exemple 5:** elements d'una paràbola"
    Troba el vèrtex i els punts de tall amb els eixos de $f(x)=-x^2+2x+3$.

    * Com que $a=-1<0$, la paràbola és còncava ($\cap$).
    * Vèrtex: $x_v=-\dfrac{2}{2\cdot(-1)}=1$ i $f(1)=-1+2+3=4$. El vèrtex és $V(1,4)$, i és un màxim.
    * Tall amb l'eix $X$: $-x^2+2x+3=0 \Rightarrow x^2-2x-3=0 \Rightarrow x=-1$ i $x=3$. Els punts són $(-1,0)$ i $(3,0)$.
    * Tall amb l'eix $Y$: $f(0)=3$, el punt $(0,3)$.

    El vèrtex queda just al mig dels dos talls amb l'eix $X$, $x_v=\dfrac{-1+3}{2}=1$, com havia de ser per la simetria de la paràbola.

!!! tip "Exponencials i logaritmes"
    * **Exponencial** $f(x)=a^x$ ($a>0$, $a\neq1$): domini $\mathbb{R}$ i recorregut $(0,+\infty)$. Passa per $(0,1)$ i $(1,a)$, i té l'**asímptota horitzontal** $y=0$.
    * **Logarítmica** $f(x)=\log_a x$: és la inversa de l'exponencial. Domini $(0,+\infty)$, passa per $(1,0)$ i $(a,1)$, i té l'**asímptota vertical** $x=0$.
    * Totes dues són **creixents** si $a>1$ i **decreixents** si $0<a<1$.

## Operacions amb funcions i composició

Les funcions es poden sumar, restar, multiplicar i dividir, i també **compondre**: aplicar-ne una al resultat de l'altra.

!!! abstract "Definició: operacions amb funcions"
    Donades dues funcions $f$ i $g$:

    * La **suma**, la **diferència** i el **producte** es defineixen en $\operatorname{Dom}(f)\cap\operatorname{Dom}(g)$.
    * El **quocient** $\left(\dfrac{f}{g}\right)(x)=\dfrac{f(x)}{g(x)}$ es defineix en $\operatorname{Dom}(f)\cap\operatorname{Dom}(g)$ excepte on $g(x)=0$.
    * La **composició** $(g\circ f)(x)=g\big(f(x)\big)$ es defineix per a les $x$ de $\operatorname{Dom}(f)$ tals que $f(x)\in\operatorname{Dom}(g)$.

!!! warning "Compte: l'ordre de la composició"
    $g\circ f$ vol dir «primer $f$, després $g$». En general, $g\circ f\neq f\circ g$.

!!! example "**Exemple 6:** composició en els dos ordres"
    Siguin $f(x)=x^2-4$ i $g(x)=\sqrt{x}$. Calcula $g\circ f$ i $f\circ g$ i els seus dominis.

    * $(g\circ f)(x)=g\left(x^2-4\right)=\sqrt{x^2-4}$. Cal que $x^2-4\geq0$, és a dir, $\operatorname{Dom}(g\circ f)=(-\infty,-2]\cup[2,+\infty)$.
    * $(f\circ g)(x)=f\left(\sqrt{x}\right)=\left(\sqrt{x}\right)^2-4=x-4$. Tot i que l'expressió final $x-4$ té sentit per a qualsevol $x$, primer s'ha de poder calcular $\sqrt{x}$. Per tant, $\operatorname{Dom}(f\circ g)=[0,+\infty)$.

    Les dues composicions són **funcions diferents**, i el domini s'ha de mirar abans de simplificar.

## Taula resum

| Si la funció té… | Condició per al domini |
|:--|:--|
| un denominador $q(x)$ | $q(x)\neq0$ |
| una arrel d'índex parell $\sqrt[n]{g(x)}$ | $g(x)\geq0$ |
| un logaritme $\log_a g(x)$ | $g(x)>0$ |
| trossos | cada expressió només dins del seu interval |
| una composició $g\circ f$ | $x\in\operatorname{Dom}(f)$ i $f(x)\in\operatorname{Dom}(g)$ |

Amb aquestes eines a punt, a l'apartat següent estudiarem què fa una funció **a prop** d'un punt, encara que no estigui definida en aquell punt: el concepte de límit.
