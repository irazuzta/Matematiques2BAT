# Optimització

Exercicis 43–50. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> Segueix el guió: variables, funció objectiu (d'una sola variable, amb la restricció), domini, derivada i punts crítics, comprovació que és el màxim o el mínim que es busca, i resposta amb unitats.

### Exercici 43

Troba dos nombres positius el producte dels quals sigui $25$ i la suma, **mínima**.

??? note "Mostra la solució"

    * Variables: $x$ i $y$, amb $x\,y=25$, de manera que $y=\dfrac{25}{x}$.
    * Funció objectiu: $S(x)=x+\dfrac{25}{x}$, amb $x>0$.
    * $S'(x)=1-\dfrac{25}{x^2}=0\ \Leftrightarrow\ x^2=25\ \Leftrightarrow\ x=5$ (el valor $-5$ no és del domini).
    * $S''(x)=\dfrac{50}{x^3}$ i $S''(5)=\dfrac25>0$: és un mínim.

    **Resposta:** els dos nombres són $5$ i $5$, i la suma mínima és $10$.

### Exercici 44

D'entre tots els rectangles de perímetre $12\ \text{cm}$, troba el que té la **diagonal més curta**.

??? note "Mostra la solució"

    * Variables: els costats $x$ i $y$. Perímetre: $2x+2y=12$, de manera que $y=6-x$, amb $x\in(0,6)$.
    * La diagonal és $d=\sqrt{x^2+(6-x)^2}$. Com que l'arrel és creixent, minimitzem el quadrat: $f(x)=x^2+(6-x)^2$.
    * $f'(x)=2x-2(6-x)=4x-12=0\ \Leftrightarrow\ x=3$.
    * $f''(x)=4>0$: és un mínim.

    **Resposta:** és el **quadrat** de costat $3\ \text{cm}$, amb diagonal $3\sqrt2\approx4{,}24\ \text{cm}$.

### Exercici 45

El nombre d'usuaris connectats a una plataforma en línia entre les $0$ h i les $10$ h del matí ve donat per

$$Q(t)=-t^3+12t^2+60,\qquad t\in[0,10]$$

on $t$ són les hores i $Q$, els usuaris en milers. A quina hora hi ha més usuaris connectats? I menys? Quants?

??? note "Mostra la solució"

    $Q$ és contínua en l'interval tancat $[0,10]$: comparem els punts crítics amb els extrems.

    * $Q'(t)=-3t^2+24t=-3t(t-8)=0\ \Leftrightarrow\ t=0$ o $t=8$.
    * Valors:

    | $t$ | $Q(t)$ |
    |:--|:--|
    | $0$ (extrem i punt crític) | $60$ |
    | $8$ (punt crític) | $316$ |
    | $10$ (extrem de l'interval) | $260$ |

    **Resposta:** el màxim, $316\,000$ usuaris, es dona a les $8$ h; el mínim, $60\,000$ usuaris, a les $0$ h.

### Exercici 46

Amb una planxa quadrada de cartró de $20\ \text{cm}$ de costat volem fer una capsa sense tapa. Per fer-ho, retallem un quadrat de costat $x$ a cada cantonada i pleguem les vores. Quin ha de ser el costat $x$ perquè el **volum** de la capsa sigui màxim? Quin és aquest volum?

??? note "Mostra la solució"

    * La base és un quadrat de costat $20-2x$ i l'altura és $x$:

    $$V(x)=x\,(20-2x)^2,\qquad x\in(0,10)$$

    * Derivem pel producte:

    $$\begin{aligned}V'(x)&=(20-2x)^2+x\cdot2(20-2x)(-2)\\[5pt]&=(20-2x)(20-6x)\end{aligned}$$

    * $V'(x)=0\ \Leftrightarrow\ x=10$ (no és del domini: no quedaria base) o $x=\dfrac{10}{3}$.
    * $V'>0$ en $\left(0,\dfrac{10}{3}\right)$ i $V'<0$ en $\left(\dfrac{10}{3},10\right)$: és un màxim.

    **Resposta:** cal retallar quadrats de costat $\dfrac{10}{3}\approx3{,}33\ \text{cm}$. El volum màxim és $V=\dfrac{10}{3}\left(\dfrac{40}{3}\right)^2=\dfrac{16\,000}{27}\approx592{,}59\ \text{cm}^3$.

### Exercici 47

Volem fabricar una llauna cilíndrica tancada de $100\pi\ \text{cm}^3$ de volum. Quines dimensions ha de tenir perquè gasti el **mínim de material**?

??? note "Mostra la solució"

    * Variables: el radi $r$ i l'altura $h$. Volum: $\pi r^2h=100\pi$, de manera que $h=\dfrac{100}{r^2}$.
    * El material és la superfície total, dues tapes i la paret lateral:

    $$\begin{gathered}S=2\pi r^2+2\pi r\,h\\[6pt]S(r)=2\pi r^2+\frac{200\pi}{r},\qquad r>0\end{gathered}$$

    * $S'(r)=4\pi r-\dfrac{200\pi}{r^2}=0\ \Leftrightarrow\ r^3=50\ \Leftrightarrow\ r=\sqrt[3]{50}\approx3{,}68\ \text{cm}$.
    * $S''(r)=4\pi+\dfrac{400\pi}{r^3}>0$: és un mínim.
    * Altura: $h=\dfrac{100}{r^2}=\dfrac{2\,r^3}{r^2}=2r\approx7{,}37\ \text{cm}$.

    **Resposta:** radi $\sqrt[3]{50}\approx3{,}68\ \text{cm}$ i altura $2\sqrt[3]{50}\approx7{,}37\ \text{cm}$: l'altura és igual al **diàmetre**. La superfície mínima és $S=6\pi r^2\approx255{,}83\ \text{cm}^2$.

### Exercici 48

Dues cases són als punts $A(0,5)$ i $B(6,3)$, i l'eix $OX$ representa una carretera (unitats en hectòmetres). Volem connectar les dues cases amb un cable que passi per un punt $P(x,0)$ de la carretera, on hi ha la presa de corrent. On ha d'anar $P$ perquè el cable sigui el **més curt** possible?

??? note "Mostra la solució"

    * Longitud del cable, amb $x\in[0,6]$:

    $$L(x)=\overline{AP}+\overline{PB}=\sqrt{x^2+25}+\sqrt{(6-x)^2+9}$$

    * Derivem (aquí no podem fer servir el quadrat, perquè és una suma d'arrels):

    $$L'(x)=\frac{x}{\sqrt{x^2+25}}-\frac{6-x}{\sqrt{(6-x)^2+9}}$$

    * $L'(x)=0\ \Leftrightarrow\ x\sqrt{(6-x)^2+9}=(6-x)\sqrt{x^2+25}$. Elevem al quadrat i simplifiquem:

    $$\begin{gathered}x^2\left((6-x)^2+9\right)=(6-x)^2\left(x^2+25\right)\\[6pt]9x^2=25\,(6-x)^2\ \Rightarrow\ 3x=5\,(6-x)\ \Rightarrow\ x=\frac{15}{4}\end{gathered}$$

    (hem agafat l'arrel positiva, perquè $x$ i $6-x$ són positius).

    * Comparem: $L(0)\approx11{,}71$, $L(3{,}75)=6{,}25+3{,}75=10$ i $L(6)\approx10{,}81$.

    **Resposta:** $P\left(\dfrac{15}{4},0\right)=(3{,}75;\;0)$, i el cable mesura $10\ \text{hm}$.

### Exercici 49

La generatriu d'un con mesura $9\ \text{cm}$. Quina altura ha de tenir el con perquè el seu **volum** sigui màxim? Recorda que el volum d'un con és $V=\dfrac13\pi r^2h$.

??? note "Mostra la solució"

    * Pel teorema de Pitàgores, $r^2+h^2=81$, de manera que $r^2=81-h^2$, amb $h\in(0,9)$.
    * Funció objectiu: $V(h)=\dfrac{\pi}{3}\left(81-h^2\right)h=\dfrac{\pi}{3}\left(81h-h^3\right)$.
    * $V'(h)=\dfrac{\pi}{3}\left(81-3h^2\right)=0\ \Leftrightarrow\ h^2=27\ \Leftrightarrow\ h=3\sqrt3\approx5{,}20\ \text{cm}$.
    * $V''(h)=-2\pi h<0$: és un màxim.

    **Resposta:** l'altura és $3\sqrt3\approx5{,}20\ \text{cm}$; el radi, $r=\sqrt{54}=3\sqrt6\approx7{,}35\ \text{cm}$, i el volum màxim, $V=\dfrac{\pi}{3}\cdot54\cdot3\sqrt3=54\sqrt3\,\pi\approx293{,}84\ \text{cm}^3$.

### Exercici 50

Considera la funció $f(x)=\dfrac{2x^2}{x^2-1}$ per a $x>1$. Per a cada punt $P\big(x,f(x)\big)$ de la gràfica, formem el rectangle que té dos costats sobre els eixos de coordenades i un vèrtex en $P$. Troba el punt $P$ que fa que l'àrea del rectangle sigui **mínima**.

??? note "Mostra la solució"

    * L'àrea és base per altura:

    $$A(x)=x\cdot\frac{2x^2}{x^2-1}=\frac{2x^3}{x^2-1},\qquad x>1$$

    * Derivem pel quocient:

    $$A'(x)=\frac{6x^2\left(x^2-1\right)-2x^3\cdot2x}{\left(x^2-1\right)^2}=\frac{2x^2\left(x^2-3\right)}{\left(x^2-1\right)^2}$$

    * $A'(x)=0\ \Leftrightarrow\ x=\sqrt3$ (els valors $0$ i $-\sqrt3$ no són del domini).
    * $A'<0$ en $\left(1,\sqrt3\right)$ i $A'>0$ en $\left(\sqrt3,+\infty\right)$: és un mínim. També ho confirma el comportament als extrems: $A\to+\infty$ si $x\to1^+$ i si $x\to+\infty$.

    **Resposta:** $P\left(\sqrt3,3\right)$, i l'àrea mínima és $3\sqrt3\approx5{,}20$ unitats quadrades.
