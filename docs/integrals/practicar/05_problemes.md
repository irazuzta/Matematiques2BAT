# Problemes

Exercicis 27–33. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> La integral d'una **taxa de variació** (velocitat, cabal, cost marginal…) dona la **variació acumulada** de la magnitud. El treball d'una força variable $F(x)$ entre $a$ i $b$ és $W=\displaystyle\int_a^bF(x)\,dx$.

### Exercici 27

Una molla té constant elàstica $k=150\ \text{N/m}$.

- **a)** Quin treball cal fer per estirar-la $0{,}2\ \text{m}$ des de la posició de repòs?
- **b)** I per estirar-la de $0{,}2\ \text{m}$ a $0{,}4\ \text{m}$?

??? note "Mostra la solució"

    Per la **llei de Hooke**, la força necessària per mantenir la molla estirada $x$ metres és $F(x)=150x$ (en newtons).

    **a)** $W=\displaystyle\int_0^{0{,}2}150x\,dx=\Big[75x^2\Big]_0^{0{,}2}=75\cdot0{,}04=3\ \text{J}$.

    **b)** $W=\Big[75x^2\Big]_{0{,}2}^{0{,}4}=75\,(0{,}16-0{,}04)=9\ \text{J}$.

    Estirar la segona meitat costa **el triple** que la primera: com més estirada és la molla, més força cal.

### Exercici 28

Per mantenir una molla estirada $0{,}1\ \text{m}$ cal una força de $30\ \text{N}$. Quin treball cal fer per estirar-la $0{,}3\ \text{m}$ des de la posició de repòs?

??? note "Mostra la solució"

    Primer trobem la constant: $30=k\cdot0{,}1$, és a dir, $k=300\ \text{N/m}$. Llavors:

    $$\begin{aligned}W&=\int_0^{0{,}3}300x\,dx=\Big[150x^2\Big]_0^{0{,}3}=150\cdot0{,}09\\[6pt]&=13{,}5\ \text{J}\end{aligned}$$

### Exercici 29

Una força variable $F(x)=3x^2+2x$ (en newtons) desplaça un objecte al llarg de l'eix $OX$. Calcula el treball que fa entre les posicions $x=1\ \text{m}$ i $x=3\ \text{m}$.

??? note "Mostra la solució"

    $$\begin{aligned}W&=\int_1^3\left(3x^2+2x\right)dx=\Big[x^3+x^2\Big]_1^3\\[6pt]&=(27+9)-(1+1)=34\ \text{J}\end{aligned}$$

### Exercici 30

Un mòbil es desplaça en línia recta amb velocitat $v(t)=3t^2-12t+9$ (en m/s), per a $t\in[0,4]$ segons.

- **a)** Calcula el **desplaçament** entre $t=0$ i $t=4$, és a dir, $\displaystyle\int_0^4v(t)\,dt$.
- **b)** Calcula la **distància total recorreguda** en aquest interval.

??? note "Mostra la solució"

    Una primitiva de la velocitat és la posició (llevat d'una constant): $s(t)=t^3-6t^2+9t$.

    **a)** Desplaçament: $s(4)-s(0)=(64-96+36)-0=4\ \text{m}$.

    **b)** La velocitat canvia de signe quan $3t^2-12t+9=3(t-1)(t-3)=0$, és a dir, en $t=1$ i $t=3$: el mòbil **canvia de sentit**. Calculem cada tros:

    * $[0,1]$: $s(1)-s(0)=4$ (avança $4\ \text{m}$).
    * $[1,3]$: $s(3)-s(1)=0-4=-4$ (retrocedeix $4\ \text{m}$).
    * $[3,4]$: $s(4)-s(3)=4-0=4$ (torna a avançar $4\ \text{m}$).

    La distància recorreguda és $4+4+4=12\ \text{m}$, tot i que el desplaçament final és només de $4\ \text{m}$. És la mateixa diferència que hi ha entre la integral i l'àrea.

### Exercici 31

El **cost marginal** de fabricar $x$ unitats d'un producte és $C'(x)=6x+20$ euros per unitat, i els costos fixos (el cost de no fabricar-ne cap) són de $500$ euros.

- **a)** Troba la funció de cost total $C(x)$.
- **b)** Quant costa fabricar $10$ unitats? Quant augmenta el cost si se'n fabriquen $20$ en lloc de $10$?

??? note "Mostra la solució"

    **a)** $C(x)=\displaystyle\int(6x+20)\,dx=3x^2+20x+K$. Els costos fixos donen $C(0)=K=500$:

    $$C(x)=3x^2+20x+500$$

    **b)** $C(10)=300+200+500=1\,000$ euros. L'augment és:

    $$\begin{aligned}\int_{10}^{20}(6x+20)\,dx&=C(20)-C(10)\\[6pt]&=2\,100-1\,000=1\,100\ \text{euros}\end{aligned}$$

### Exercici 32

En un dipòsit que conté $50$ litres d'aigua hi entra aigua amb un cabal de $q(t)=20-2t$ litres per minut, durant $10$ minuts. Quanta aigua hi ha al dipòsit al cap dels $10$ minuts?

??? note "Mostra la solució"

    El cabal és la taxa de variació del volum, i la seva integral és el volum que ha entrat:

    $$\begin{aligned}\int_0^{10}(20-2t)\,dt&=\Big[20t-t^2\Big]_0^{10}=200-100\\[6pt]&=100\ \text{L}\end{aligned}$$

    Al final hi ha $50+100=150$ litres. El cabal s'anul·la exactament en $t=10$: a partir d'aquell moment deixa d'entrar aigua.

### Exercici 33

Una finestra té la forma del recinte limitat per la paràbola $y=4-x^2$ i l'eix $OX$ (unitats en metres). Quina superfície de vidre cal? Si el vidre costa $50$ euros el metre quadrat, quant costarà?

??? note "Mostra la solució"

    La paràbola talla l'eix en $x=\pm2$ i és positiva entre els talls:

    $$\begin{aligned}A&=\int_{-2}^2\left(4-x^2\right)dx=\left[4x-\frac{x^3}{3}\right]_{-2}^2\\[6pt]&=\frac{16}{3}-\left(-\frac{16}{3}\right)=\frac{32}{3}\approx10{,}67\ \text{m}^2\end{aligned}$$

    El vidre costarà $\dfrac{32}{3}\cdot50\approx533{,}33$ euros.
