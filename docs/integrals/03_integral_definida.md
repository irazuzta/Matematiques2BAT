# La integral definida

Als dos primers apartats hem après a calcular primitives. Ara tornem al segon problema que va donar origen al càlcul integral: calcular l'**àrea** d'una regió limitada per una corba. Començarem veient, amb dos exemples senzills, que les primitives hi tenen molt a veure. Després definirem la **integral definida** com una suma de rectangles i acabarem amb el resultat central del tema, el **teorema fonamental del càlcul**, que permet calcular-la amb una primitiva.

## Per què la primitiva dona l'àrea?

Considerem una funció positiva $f(t)$ i anomenem $A(x)$ l'àrea de la regió compresa entre la seva gràfica i l'eix d'abscisses, des de $t=0$ fins a $t=x$. Quan $x$ varia, l'àrea també varia: $A(x)$ és una funció de $x$, la **funció àrea**.

!!! example "**Exemple 1:** àrea sota una funció constant"
    Calcula la funció àrea de $f(t)=1$ des de $0$ fins a $x$.

    <div class="figura" markdown="1">
    ![Rectangle de base x i altura 1 sota la recta horitzontal f de t igual a 1](../img/integrals/area_constant.svg)
    </div>

    La regió és un rectangle de base $x$ i altura $1$, i per tant $A(x)=x\cdot1=x$.

    Una primitiva de $f(t)=1$ és precisament $F(t)=t$: la funció àrea és una primitiva de $f$.

!!! example "**Exemple 2:** àrea sota una funció lineal"
    Calcula la funció àrea de $f(t)=2t$ des de $0$ fins a $x$.

    <div class="figura" markdown="1">
    ![Triangle de base x i altura 2x sota la recta f de t igual a 2t](../img/integrals/area_lineal.svg)
    </div>

    La regió és un triangle de base $x$ i altura $f(x)=2x$, i per tant

    $$A(x)=\frac{x\cdot2x}{2}=x^2$$

    Una primitiva de $f(t)=2t$ és $F(t)=t^2$: de nou, la funció àrea és una primitiva de $f$.

No és cap casualitat. Al final de l'apartat veurem que això passa sempre: la derivada de la funció àrea és la funció $f$. Aquest fet ens estalviarà haver de calcular àrees sumant infinits trossos.

## Sumes de Riemann

Per a figures amb contorns corbs no tenim cap fórmula geomètrica. La idea, que ja feien servir els grecs, és aproximar la regió amb figures de les quals sí que sabem calcular l'àrea: rectangles.

Dividim l'interval $[a,b]$ en $n$ subintervals de la mateixa amplada $\Delta x=\dfrac{b-a}{n}$. Sobre cada subinterval aixequem un rectangle d'altura $f(x_i)$, on $x_i$ és un punt del subinterval (per exemple, el punt mitjà). La suma de les àrees dels rectangles

$$\begin{aligned}S_n&=f(x_1)\,\Delta x+f(x_2)\,\Delta x+\dots+f(x_n)\,\Delta x\\[6pt]&=\sum_{i=1}^{n}f(x_i)\,\Delta x\end{aligned}$$

s'anomena **suma de Riemann**. Com més rectangles fem servir, més s'acosta la suma a l'àrea de la regió.

<div class="figura" markdown="1">
![Gràfica de f de x igual a x quadrat menys 4 entre 1 i 5 amb setze rectangles; els de l'esquerra, on la funció és negativa, queden per sota de l'eix](../img/integrals/riemann.svg)
</div>

!!! abstract "Definició: integral definida"
    Sigui $f$ una funció contínua en l'interval $[a,b]$. La **integral definida** de $f$ entre $a$ i $b$ és el límit de les sumes de Riemann quan el nombre de rectangles tendeix a infinit:

    $$\int_a^b f(x)\,dx=\lim_{n\to\infty}\sum_{i=1}^{n}f(x_i)\,\Delta x$$

    Els nombres $a$ i $b$ són els **límits d'integració**.

La notació recorda la definició: la $\int$ és una *S* allargada de *suma*, $f(x)$ és l'altura de cada rectangle i $dx$ és la seva base, infinitament petita. Fixa't que, a diferència de la integral indefinida, la integral definida **és un nombre**, no una família de funcions.

## Àrea amb signe

A la figura anterior hi ha rectangles per sota de l'eix. En aquests, l'altura $f(x_i)$ és negativa i el producte $f(x_i)\,\Delta x$ també: resten en lloc de sumar.

!!! tip "Propietat: interpretació de la integral definida"
    * Si $f(x)\geq0$ en $[a,b]$, la integral $\displaystyle\int_a^b f(x)\,dx$ és l'**àrea** de la regió compresa entre la gràfica i l'eix $OX$.
    * Si $f(x)\leq0$ en $[a,b]$, la integral és l'àrea d'aquesta regió **canviada de signe**.
    * Si $f$ canvia de signe, la integral és el **balanç net**: l'àrea de les zones per sobre de l'eix menys l'àrea de les zones per sota.

Per això diem que la integral definida calcula una **àrea amb signe**. A l'apartat següent veurem com obtenir l'àrea geomètrica, sempre positiva.

La definició dona immediatament unes quantes propietats que farem servir sovint.

!!! tip "Propietat: propietats de la integral definida"
    Si $f$ i $g$ són contínues i $k$ és una constant:

    * $\displaystyle\int_a^a f(x)\,dx=0$: sobre un interval d'amplada zero no hi ha àrea.
    * $\displaystyle\int_b^a f(x)\,dx=-\int_a^b f(x)\,dx$: si s'intercanvien els límits, la integral canvia de signe.
    * $\displaystyle\int_a^b f(x)\,dx=\int_a^c f(x)\,dx+\int_c^b f(x)\,dx$: l'àrea es pot partir per qualsevol punt $c$.
    * $\displaystyle\int_a^b\big(k\,f(x)\pm g(x)\big)\,dx=k\int_a^b f(x)\,dx\pm\int_a^b g(x)\,dx$: linealitat.

## El teorema fonamental del càlcul

Calcular una integral definida com a límit de sumes és llarg i difícil. El teorema fonamental del càlcul diu que no cal: n'hi ha prou amb una primitiva. Recuperem la funció àrea de l'inici de l'apartat, ara a partir d'un punt $a$ qualsevol:

$$A(x)=\int_a^x f(t)\,dt$$

!!! tip "Teorema fonamental del càlcul"
    Si $f$ és contínua en $[a,b]$, la funció $A(x)=\displaystyle\int_a^x f(t)\,dt$ és derivable i

    $$A'(x)=f(x)\qquad\text{per a tot }x\in[a,b]$$

    És a dir, la funció àrea és una primitiva de $f$.

<div class="figura" markdown="1">
![Àrea A de x sota la gràfica de f entre a i x, i franja estreta d'amplada h entre x i x més h](../img/integrals/funcio_area.svg)
</div>

??? note "Demostració"
    Quan $x$ augmenta en $h$, l'àrea augmenta en la franja estreta compresa entre $x$ i $x+h$:

    $$A(x+h)-A(x)=\int_x^{x+h}f(t)\,dt$$

    Si $h$ és petit, la franja és gairebé un rectangle de base $h$ i altura $f(x)$, de manera que $A(x+h)-A(x)\approx f(x)\cdot h$. Més precisament, si $m$ i $M$ són el mínim i el màxim de $f$ en $[x,x+h]$, que existeixen pel teorema de Weierstrass, la franja queda entre dos rectangles:

    $$\begin{gathered}m\cdot h\leq A(x+h)-A(x)\leq M\cdot h\\[6pt]\Rightarrow\quad  m\leq\frac{A(x+h)-A(x)}{h}\leq M\end{gathered}$$

    Quan $h\to0$, l'interval $[x,x+h]$ s'encongeix fins al punt $x$ i, com que $f$ és contínua, tant $m$ com $M$ tendeixen a $f(x)$. El quocient incremental, que hi queda atrapat, també: $A'(x)=f(x)$.

El teorema connecta els dos problemes del càlcul integral: **derivar i integrar són processos inversos**, i calcular àrees es redueix a buscar primitives. També dona una manera de construir funcions noves a partir d'una integral i de saber-ne la derivada sense calcular cap primitiva.

!!! example "**Exemple 3:** derivar una funció definida amb una integral"
    Sigui $F(x)=\displaystyle\int_0^x e^{-t^2}\,dt$. Calcula $F'(x)$ i estudia la monotonia de $F$.

    Pel teorema fonamental, $F'(x)=e^{-x^2}$. Com que una exponencial sempre és positiva, $F'(x)>0$ per a tot $x$: **$F$ és creixent** a tot $\mathbb{R}$.

    Fixa't que no hem hagut de calcular cap primitiva de $e^{-t^2}$, cosa que, de fet, no es pot fer amb funcions elementals.

## Regla de Barrow

De la funció àrea en surt la regla pràctica per calcular integrals definides.

!!! tip "Regla de Barrow"
    Si $f$ és contínua en $[a,b]$ i $F$ és una primitiva qualsevol de $f$, aleshores

    $$\int_a^b f(x)\,dx=\Big[F(x)\Big]_a^b=F(b)-F(a)$$

??? note "Demostració"
    La funció àrea $A(x)=\displaystyle\int_a^x f(t)\,dt$ és una primitiva de $f$ pel teorema fonamental. Com que dues primitives només es diferencien en una constant, $A(x)=F(x)+C$. Per a $x=a$, $A(a)=0$, i per tant $C=-F(a)$. Per a $x=b$:

    $$\int_a^b f(t)\,dt=A(b)=F(b)-F(a)$$

Per aplicar-la, la constant d'integració no cal: a $F(b)-F(a)$ es cancel·laria. La notació $\Big[F(x)\Big]_a^b$ indica que cal avaluar $F$ en el límit superior i restar-hi el valor en el límit inferior.

!!! example "**Exemple 4:** un polinomi"
    Calcula $\displaystyle\int_1^5\left(x^2-4\right)dx$.

    Una primitiva és $F(x)=\dfrac{x^3}{3}-4x$. Apliquem la regla de Barrow:

    $$\begin{aligned}\int_1^5\left(x^2-4\right)dx&=\left[\frac{x^3}{3}-4x\right]_1^5\\[6pt]&=\left(\frac{125}{3}-20\right)-\left(\frac13-4\right)\\[6pt]&=\frac{65}{3}+\frac{11}{3}=\frac{76}{3}\approx25{,}33\end{aligned}$$

    La funció és negativa en $[1,2)$ i positiva en $(2,5]$. Calculant cada tros per separat, $\displaystyle\int_1^2\left(x^2-4\right)dx=-\frac53$ i $\displaystyle\int_2^5\left(x^2-4\right)dx=27$. La integral és el balanç: $27-\dfrac53=\dfrac{76}{3}$.

    <div class="figura" markdown="1">
    ![Gràfica de x quadrat menys 4 entre 1 i 5: zona vermella per sota de l'eix entre 1 i 2 amb valor menys cinc terços, i zona blava per sobre entre 2 i 5 amb valor 27](../img/integrals/signe_parabola.svg)
    </div>

!!! example "**Exemple 5:** un balanç nul"
    Calcula $\displaystyle\int_0^{2\pi}\sin x\,dx$.

    $$\begin{aligned}\int_0^{2\pi}\sin x\,dx&=\Big[-\cos x\Big]_0^{2\pi}\\[6pt]&=-\cos2\pi-(-\cos0)\\[6pt]&=-1+1=0\end{aligned}$$

    <div class="figura" markdown="1">
    ![Gràfica del sinus entre 0 i 2 pi: arc positiu de valor 2 i arc negatiu de valor menys 2](../img/integrals/signe_sinus.svg)
    </div>

    La integral val $0$, tot i que la regió té àrea: l'arc positiu i el negatiu són iguals i es compensen.

!!! example "**Exemple 6:** amb una integral quasi immediata"
    Calcula $\displaystyle\int_0^1 x\,e^{x^2}\,dx$ i $\displaystyle\int_2^4\frac{2}{3x+1}\,dx$.

    * Amb $u=x^2$, una primitiva és $\dfrac12\,e^{x^2}$:

    $$\int_0^1x\,e^{x^2}\,dx=\left[\frac12\,e^{x^2}\right]_0^1=\frac{e}{2}-\frac12=\frac{e-1}{2}\approx0{,}86$$

    * Amb $u=3x+1$ i $u'=3$, una primitiva és $\dfrac23\ln\lvert3x+1\rvert$:

    $$\begin{aligned}\int_2^4\frac{2}{3x+1}\,dx&=\left[\frac23\ln\lvert3x+1\rvert\right]_2^4\\[6pt]&=\frac23\left(\ln13-\ln7\right)=\frac23\ln\frac{13}{7}\approx0{,}41\end{aligned}$$

## Taula resum

| Concepte | Expressió |
|:--|:--|
| suma de Riemann | $\sum f(x_i)\,\Delta x$: suma d'àrees de rectangles |
| integral definida | límit de les sumes de Riemann; és un nombre |
| interpretació | àrea amb signe: positiva per sobre de l'eix, negativa per sota |
| funció àrea | $A(x)=\int_a^x f(t)\,dt$ |
| teorema fonamental | $A'(x)=f(x)$ |
| regla de Barrow | $\int_a^b f(x)\,dx=F(b)-F(a)$ |
| intercanvi de límits | $\int_b^a f=-\int_a^b f$ |
| additivitat | $\int_a^b f=\int_a^c f+\int_c^b f$ |

La integral definida dona un balanç amb signe. A l'apartat següent aprendrem a calcular l'àrea geomètrica d'una regió, tant si està limitada per una corba i l'eix com per dues corbes.
