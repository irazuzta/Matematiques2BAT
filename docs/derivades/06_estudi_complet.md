# Estudi complet d'una funció

Al tema anterior vam aprendre a trobar el domini, els punts de tall i les asímptotes d'una funció, i en aquest tema hem vist com la derivada primera ens dona la monotonia i els extrems, i la derivada segona, la curvatura i els punts d'inflexió. Ara posarem totes aquestes eines juntes per fer l'**estudi complet** d'una funció i dibuixar-ne la gràfica sense haver de fer una taula de valors punt per punt. Cada pas aporta una peça d'informació, i al final les peces encaixen.

## Guió de l'estudi complet

1. **Domini** i continuïtat.
2. **Punts de tall** amb els eixos: amb l'eix $OY$, $\big(0,f(0)\big)$ si $0$ és del domini; amb l'eix $OX$, les solucions de $f(x)=0$.
3. **Simetries** (trobaràs la definició més avall).
4. **Asímptotes**: verticals, horitzontals i obliqües, amb els límits laterals que en donen la posició.
5. **Monotonia i extrems relatius**: signe de $f'$.
6. **Curvatura i punts d'inflexió**: signe de $f''$.
7. **Taula resum i gràfica**.

No sempre cal fer tots els passos. Si l'enunciat demana només un esbós, la monotonia i les asímptotes acostumen a ser suficients; la curvatura afina el dibuix.

!!! abstract "Definició: funció parella i funció senar"
    * $f$ és **parella** si $f(-x)=f(x)$ per a tot $x$ del domini. La gràfica és **simètrica respecte de l'eix $OY$**.
    * $f$ és **senar** si $f(-x)=-f(x)$ per a tot $x$ del domini. La gràfica és **simètrica respecte de l'origen**.

Per exemple, $x^2$, $\cos x$ i $\dfrac{1}{x^2+1}$ són parelles, i $x^3$, $\sin x$ i $\dfrac1x$ són senars. La majoria de funcions no són ni parelles ni senars. Detectar una simetria estalvia feina: n'hi ha prou d'estudiar la funció per a $x\ge0$ i reflectir el resultat.

Al final de l'estudi resumim tota la informació en una **taula**. Les files són els intervals i els punts on passa alguna cosa: els punts crítics, els candidats a inflexió i els punts que no són del domini.

## Una funció polinòmica

!!! example "**Exemple 1:** estudi complet de $f(x)=x^4-x^3$"
    **1. Domini.** És un polinomi: domini $\mathbb{R}$, i $f$ és contínua a tot arreu.

    **2. Punts de tall.** $f(0)=0$. I $x^4-x^3=x^3(x-1)=0\ \Leftrightarrow\ x=0$ o $x=1$. Talla els eixos en $(0,0)$ i $(1,0)$.

    **3. Simetries.** $f(-x)=x^4+x^3$, que no és ni $f(x)$ ni $-f(x)$: no té simetries.

    **4. Asímptotes.** Els polinomis no en tenen. Pel que fa als límits a l'infinit, $\lim\limits_{x\to\pm\infty}\left(x^4-x^3\right)=\lim\limits_{x\to\pm\infty}x^4=+\infty$: la gràfica comença i acaba amunt.

    **5. Monotonia.** $f'(x)=4x^3-3x^2=x^2\,(4x-3)$, que s'anul·la en $x=0$ (arrel doble) i en $x=\dfrac34$. El factor $x^2$ no canvia de signe; el signe de $f'$ és el de $4x-3$:

    * $f'<0$ en $(-\infty,0)$ i en $\left(0,\dfrac34\right)$: decreixent.
    * $f'>0$ en $\left(\dfrac34,+\infty\right)$: creixent.

    En $x=0$ no hi ha extrem. En $x=\dfrac34$ hi ha un **mínim relatiu**: $f\left(\dfrac34\right)=-\dfrac{27}{256}\approx-0{,}11$.

    **6. Curvatura.** $f''(x)=12x^2-6x=6x\,(2x-1)$, que s'anul·la en $x=0$ i en $x=\dfrac12$:

    * $f''>0$ en $(-\infty,0)$ i en $\left(\dfrac12,+\infty\right)$: còncava $\smile$.
    * $f''<0$ en $\left(0,\dfrac12\right)$: convexa $\frown$.

    Hi ha dos **punts d'inflexió**: $(0,0)$, amb tangent horitzontal, i $\left(\dfrac12,-\dfrac1{16}\right)$.

    **7. Taula resum.**

    | $x$ | $f'$ | $f''$ | $f$ |
    |:--|:-:|:-:|:--|
    | $(-\infty,0)$ | $-$ | $+$ | $\searrow\ \smile$ |
    | $0$ | $0$ | $0$ | inflexió $(0,0)$ |
    | $\left(0,\frac12\right)$ | $-$ | $-$ | $\searrow\ \frown$ |
    | $\frac12$ | $-$ | $0$ | inflexió $\left(\frac12,-\frac1{16}\right)$ |
    | $\left(\frac12,\frac34\right)$ | $-$ | $+$ | $\searrow\ \smile$ |
    | $\frac34$ | $0$ | $+$ | mínim $\left(\frac34,-\frac{27}{256}\right)$ |
    | $\left(\frac34,+\infty\right)$ | $+$ | $+$ | $\nearrow\ \smile$ |

<div class="figura" markdown="1">
![Gràfica de y = x⁴ − x³: decreix fins al mínim (3/4, −27/256), amb inflexions a l'origen, amb tangent horitzontal, i a (1/2, −1/16), i després creix](../img/derivades/estudi_polinomi.svg)
</div>

## Una funció racional

!!! example "**Exemple 2:** estudi complet de $f(x)=\dfrac{x^2-1}{x^2-4}$"
    **1. Domini.** $x^2-4=0\ \Leftrightarrow\ x=\pm2$. Domini: $\mathbb{R}\setminus\{-2,2\}$.

    **2. Punts de tall.** $f(0)=\dfrac14$, i $f(x)=0\ \Leftrightarrow\ x^2-1=0\ \Leftrightarrow\ x=\pm1$. Punts: $\left(0,\dfrac14\right)$, $(-1,0)$ i $(1,0)$.

    **3. Simetries.** $f(-x)=\dfrac{(-x)^2-1}{(-x)^2-4}=f(x)$: és **parella**, simètrica respecte de l'eix $OY$.

    **4. Asímptotes.**

    * Verticals: $x=-2$ i $x=2$. Per exemple, $\lim\limits_{x\to2^+}f(x)=\dfrac{3}{0^+}=+\infty$ i $\lim\limits_{x\to2^-}f(x)=\dfrac{3}{0^-}=-\infty$. Per simetria, en $x=-2$ és al revés.
    * Horitzontal: $\lim\limits_{x\to\pm\infty}f(x)=1$, de manera que $y=1$. No hi ha obliqües.

    **5. Monotonia.**

    $$f'(x)=\frac{2x\left(x^2-4\right)-\left(x^2-1\right)2x}{\left(x^2-4\right)^2}=\frac{-6x}{\left(x^2-4\right)^2}$$

    El signe és el de $-6x$: creixent en $(-\infty,-2)\cup(-2,0)$ i decreixent en $(0,2)\cup(2,+\infty)$. **Màxim relatiu** en $\left(0,\dfrac14\right)$.

    **6. Curvatura.** Derivant una altra vegada i simplificant,

    $$f''(x)=\frac{6\left(3x^2+4\right)}{\left(x^2-4\right)^3}$$

    El numerador és sempre positiu, de manera que el signe és el de $x^2-4$: còncava $\smile$ en $(-\infty,-2)\cup(2,+\infty)$ i convexa $\frown$ en $(-2,2)$. No hi ha punts d'inflexió.

    **7. Taula resum** (per la simetria, n'hi hauria prou amb la meitat dreta):

    | $x$ | $f'$ | $f''$ | $f$ |
    |:--|:-:|:-:|:--|
    | $(-\infty,-2)$ | $+$ | $+$ | $\nearrow\ \smile$ |
    | $-2$ | | | asímptota vertical |
    | $(-2,0)$ | $+$ | $-$ | $\nearrow\ \frown$ |
    | $0$ | $0$ | $-$ | màxim $\left(0,\frac14\right)$ |
    | $(0,2)$ | $-$ | $-$ | $\searrow\ \frown$ |
    | $2$ | | | asímptota vertical |
    | $(2,+\infty)$ | $-$ | $+$ | $\searrow\ \smile$ |

<div class="figura" markdown="1">
![Gràfica de y = (x² − 1)/(x² − 4), simètrica respecte de l'eix OY, amb asímptotes verticals x = −2 i x = 2, asímptota horitzontal y = 1 i un màxim relatiu a (0, 1/4)](../img/derivades/estudi_racional.svg)
</div>

Fixa't que les branques exteriors s'acosten a l'asímptota $y=1$ **per sobre**: com que $f(x)-1=\dfrac{3}{x^2-4}>0$ si $|x|>2$, la gràfica no la travessa.

## Una funció logarítmica

!!! example "**Exemple 3:** estudi complet de $f(x)=x\ln x$"
    **1. Domini.** El logaritme exigeix $x>0$: domini $(0,+\infty)$.

    **2. Punts de tall.** $x=0$ no és del domini: no talla l'eix $OY$. I $x\ln x=0\ \Leftrightarrow\ \ln x=0\ \Leftrightarrow\ x=1$: talla l'eix $OX$ en $(1,0)$.

    **3. Simetries.** El domini no és simètric: no en té.

    **4. Asímptotes.**

    * Quan $x\to0^+$ tenim una indeterminació del tipus $0\cdot(-\infty)$. Es pot demostrar que $\lim\limits_{x\to0^+}x\ln x=0$: el factor $x$ guanya. Ho veurem a l'[apartat de la regla de L'Hôpital](08_regla_lhopital.md); de moment, comprova-ho amb la calculadora: $f(0{,}001)\approx-0{,}0069$. Per tant, **no hi ha asímptota vertical**: la gràfica neix a prop de l'origen.
    * Quan $x\to+\infty$, $f(x)\to+\infty$ i $\dfrac{f(x)}{x}=\ln x\to+\infty$: no hi ha asímptota horitzontal ni obliqua.

    **5. Monotonia.** $f'(x)=\ln x+1=0\ \Leftrightarrow\ \ln x=-1\ \Leftrightarrow\ x=\dfrac1e\approx0{,}37$.

    * $f'<0$ en $\left(0,\dfrac1e\right)$: decreixent. $\ f'>0$ en $\left(\dfrac1e,+\infty\right)$: creixent.

    Hi ha un **mínim relatiu** (de fet, absolut) en $\left(\dfrac1e,-\dfrac1e\right)\approx(0{,}37;\,-0{,}37)$.

    **6. Curvatura.** $f''(x)=\dfrac1x>0$ a tot el domini: $f$ és sempre còncava $\smile$ i no té inflexions.

    **7. Taula resum.**

    | $x$ | $f'$ | $f''$ | $f$ |
    |:--|:-:|:-:|:--|
    | $\left(0,\frac1e\right)$ | $-$ | $+$ | $\searrow\ \smile$ |
    | $\frac1e$ | $0$ | $+$ | mínim $\left(\frac1e,-\frac1e\right)$ |
    | $\left(\frac1e,+\infty\right)$ | $+$ | $+$ | $\nearrow\ \smile$ |

<div class="figura" markdown="1">
![Gràfica de y = x ln x, definida per a x > 0: surt de prop de l'origen, baixa fins al mínim (1/e, −1/e), talla l'eix OX a x = 1 i creix](../img/derivades/estudi_logaritme.svg)
</div>

## Taula resum

| Informació | Com s'obté |
|:--|:--|
| punts de tall | $f(0)$ i solucions de $f(x)=0$ |
| simetria parella / senar | $f(-x)=f(x)$ / $f(-x)=-f(x)$ |
| asímptotes | límits als punts fora del domini i a $\pm\infty$ |
| creixent $\nearrow$ / decreixent $\searrow$ | $f'>0$ / $f'<0$ |
| màxim / mínim relatiu | $f'$ canvia de $+$ a $-$ / de $-$ a $+$ (o $f''(a)<0$ / $f''(a)>0$) |
| còncava $\smile$ / convexa $\frown$ | $f''>0$ / $f''<0$ |
| punt d'inflexió | $f''$ canvia de signe en un punt del domini |

Fins ara hem fet servir les derivades per entendre la forma d'una gràfica. A l'apartat següent les farem servir per resoldre problemes reals: trobar el **valor òptim**, el més gran o el més petit possible, d'una magnitud.
