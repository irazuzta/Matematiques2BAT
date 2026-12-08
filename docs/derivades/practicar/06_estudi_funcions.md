# Estudi de funcions

Exercicis 38–42. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

> En cada estudi: domini, punts de tall, simetries, asímptotes, monotonia i extrems, curvatura i inflexions, taula resum i esbós de la gràfica. Convenció: **còncava** $\smile$ si $f''>0$ i **convexa** $\frown$ si $f''<0$.

### Exercici 38

Fes l'estudi complet de la funció $f(x)=x^3-6x^2+9x+1$ i dibuixa'n la gràfica. Justifica que l'equació $f(x)=0$ té una única solució real i troba un interval de longitud $1$ que la contingui.

??? note "Mostra la solució"

    **1. Domini.** És un polinomi: domini $\mathbb{R}$, contínua a tot arreu. No té asímptotes, i $\lim\limits_{x\to-\infty}f(x)=-\infty$, $\lim\limits_{x\to+\infty}f(x)=+\infty$.

    **2. Simetries.** $f(-x)=-x^3-6x^2-9x+1$: ni parella ni senar.

    **3. Monotonia.** $f'(x)=3x^2-12x+9=3(x-1)(x-3)$. Creixent en $(-\infty,1)\cup(3,+\infty)$ i decreixent en $(1,3)$. **Màxim relatiu** en $(1,5)$ i **mínim relatiu** en $(3,1)$.

    **4. Curvatura.** $f''(x)=6x-12$: convexa $\frown$ en $(-\infty,2)$ i còncava $\smile$ en $(2,+\infty)$. **Punt d'inflexió** en $(2,3)$.

    **5. Taula resum.**

    | $x$ | $f'$ | $f''$ | $f$ |
    |:--|:-:|:-:|:--|
    | $(-\infty,1)$ | $+$ | $-$ | $\nearrow\ \frown$ |
    | $1$ | $0$ | $-$ | màxim $(1,5)$ |
    | $(1,2)$ | $-$ | $-$ | $\searrow\ \frown$ |
    | $2$ | $-$ | $0$ | inflexió $(2,3)$ |
    | $(2,3)$ | $-$ | $+$ | $\searrow\ \smile$ |
    | $3$ | $0$ | $+$ | mínim $(3,1)$ |
    | $(3,+\infty)$ | $+$ | $+$ | $\nearrow\ \smile$ |

    **6. Punts de tall.** $f(0)=1$. Per a l'eix $OX$: el mínim relatiu val $1>0$, de manera que per a $x\ge1$ la funció no baixa mai de $1$ i no talla l'eix. Per a $x<1$ és creixent, i com que $f(-1)=-15<0$ i $f(0)=1>0$, per Bolzano hi ha **exactament un** tall, a l'interval $(-1,0)$ (de fet, $x\approx-0{,}10$).

    <div class="figura" markdown="1">
    ![Gràfica de y = x³ − 6x² + 9x + 1: creix fins al màxim (1, 5), decreix passant per la inflexió (2, 3) fins al mínim (3, 1) i torna a créixer; talla l'eix OX una sola vegada, entre −1 i 0](../../img/derivades/prac_estudi_cubica.svg)
    </div>

### Exercici 39

Fes l'estudi complet de la funció $f(x)=\dfrac{x^2}{x-1}$ i dibuixa'n la gràfica.

??? note "Mostra la solució"

    **1. Domini.** $\mathbb{R}\setminus\{1\}$.

    **2. Punts de tall.** $f(x)=0\ \Leftrightarrow\ x=0$: només talla els eixos a l'origen.

    **3. Simetries.** $f(-x)=\dfrac{x^2}{-x-1}$, que no és ni $f(x)$ ni $-f(x)$: no té simetries.

    **4. Asímptotes.**

    * Vertical $x=1$: $\lim\limits_{x\to1^-}f(x)=\dfrac{1}{0^-}=-\infty$ i $\lim\limits_{x\to1^+}f(x)=\dfrac{1}{0^+}=+\infty$.
    * Horitzontal no n'hi ha, perquè el grau del numerador és més gran.
    * Obliqua: dividint, $\dfrac{x^2}{x-1}=x+1+\dfrac{1}{x-1}$, i l'últim terme tendeix a $0$. L'asímptota és $y=x+1$, a $-\infty$ i a $+\infty$.

    **5. Monotonia.**

    $$f'(x)=\frac{2x(x-1)-x^2}{(x-1)^2}=\frac{x(x-2)}{(x-1)^2}$$

    El denominador és positiu; el signe és el de $x(x-2)$. Creixent en $(-\infty,0)\cup(2,+\infty)$ i decreixent en $(0,1)\cup(1,2)$. **Màxim relatiu** en $(0,0)$ i **mínim relatiu** en $(2,4)$.

    **6. Curvatura.** Derivant $f'(x)=1-\dfrac{1}{(x-1)^2}$ (que surt de la divisió), $f''(x)=\dfrac{2}{(x-1)^3}$. Convexa $\frown$ en $(-\infty,1)$ i còncava $\smile$ en $(1,+\infty)$. No hi ha punts d'inflexió: $x=1$ no és del domini.

    **7. Taula resum.**

    | $x$ | $f'$ | $f''$ | $f$ |
    |:--|:-:|:-:|:--|
    | $(-\infty,0)$ | $+$ | $-$ | $\nearrow\ \frown$ |
    | $0$ | $0$ | $-$ | màxim $(0,0)$ |
    | $(0,1)$ | $-$ | $-$ | $\searrow\ \frown$ |
    | $1$ | | | asímptota vertical |
    | $(1,2)$ | $-$ | $+$ | $\searrow\ \smile$ |
    | $2$ | $0$ | $+$ | mínim $(2,4)$ |
    | $(2,+\infty)$ | $+$ | $+$ | $\nearrow\ \smile$ |

    Fixa't que el màxim relatiu, $0$, és més petit que el mínim relatiu, $4$: són a branques diferents de la gràfica.

    <div class="figura" markdown="1">
    ![Gràfica de y = x²/(x − 1), amb asímptota vertical x = 1 i asímptota obliqua y = x + 1; la branca esquerra té un màxim a l'origen i la dreta un mínim a (2, 4)](../../img/derivades/prac_estudi_racional.svg)
    </div>

### Exercici 40

Considera la funció $f(x)=\dfrac{x^2+4}{x}$.

- **a)** Troba'n el domini, les simetries i les asímptotes.
- **b)** Estudia'n la monotonia i els extrems relatius.
- **c)** Estudia'n la curvatura i fes un esbós de la gràfica.

??? note "Mostra la solució"

    **a)** Domini: $\mathbb{R}\setminus\{0\}$. No talla cap eix: $f(0)$ no existeix i $x^2+4\ne0$. És **senar**: $f(-x)=\dfrac{x^2+4}{-x}=-f(x)$, simètrica respecte de l'origen.

    * Vertical $x=0$: $\lim\limits_{x\to0^+}f(x)=\dfrac{4}{0^+}=+\infty$ i $\lim\limits_{x\to0^-}f(x)=-\infty$.
    * Obliqua: $f(x)=x+\dfrac4x$, i $\dfrac4x\to0$. L'asímptota és $y=x$.

    **b)** $f'(x)=1-\dfrac{4}{x^2}=\dfrac{x^2-4}{x^2}=\dfrac{(x-2)(x+2)}{x^2}$. Creixent en $(-\infty,-2)\cup(2,+\infty)$ i decreixent en $(-2,0)\cup(0,2)$. **Màxim relatiu** en $(-2,-4)$ i **mínim relatiu** en $(2,4)$, simètrics respecte de l'origen, com havia de ser.

    **c)** $f''(x)=\dfrac{8}{x^3}$: convexa $\frown$ en $(-\infty,0)$ i còncava $\smile$ en $(0,+\infty)$. Sense punts d'inflexió.

    | $x$ | $f'$ | $f''$ | $f$ |
    |:--|:-:|:-:|:--|
    | $(-\infty,-2)$ | $+$ | $-$ | $\nearrow\ \frown$ |
    | $-2$ | $0$ | $-$ | màxim $(-2,-4)$ |
    | $(-2,0)$ | $-$ | $-$ | $\searrow\ \frown$ |
    | $0$ | | | asímptota vertical |
    | $(0,2)$ | $-$ | $+$ | $\searrow\ \smile$ |
    | $2$ | $0$ | $+$ | mínim $(2,4)$ |
    | $(2,+\infty)$ | $+$ | $+$ | $\nearrow\ \smile$ |

    La gràfica té dues branques: la de la dreta, per sobre de la recta $y=x$, baixa des de $+\infty$ fins al mínim $(2,4)$ i després s'acosta a l'asímptota; la de l'esquerra és la simètrica respecte de l'origen.

### Exercici 41

Fes l'estudi complet de la funció $f(x)=x^2e^{-x}$ i dibuixa'n la gràfica.

??? note "Mostra la solució"

    **1. Domini.** $\mathbb{R}$, contínua a tot arreu.

    **2. Punts de tall i signe.** $f(x)=0\ \Leftrightarrow\ x=0$. Com que $x^2\ge0$ i $e^{-x}>0$, la funció no és mai negativa.

    **3. Simetries.** $f(-x)=x^2e^{x}$: ni parella ni senar.

    **4. Asímptotes.** No en té de verticals. A $+\infty$, l'exponencial guanya a la potència: $\lim\limits_{x\to+\infty}\dfrac{x^2}{e^{x}}=0$. **Asímptota horitzontal** $y=0$ a $+\infty$. A $-\infty$, $\lim\limits_{x\to-\infty}x^2e^{-x}=+\infty\cdot(+\infty)=+\infty$, i com que $\dfrac{f(x)}{x}=x\,e^{-x}\to-\infty$, tampoc no hi ha obliqua.

    **5. Monotonia.** $f'(x)=2x\,e^{-x}-x^2e^{-x}=x(2-x)\,e^{-x}$. Decreixent en $(-\infty,0)\cup(2,+\infty)$ i creixent en $(0,2)$. **Mínim relatiu** en $(0,0)$ (que és també el mínim absolut) i **màxim relatiu** en $\left(2,\dfrac{4}{e^2}\right)\approx(2;\;0{,}54)$.

    **6. Curvatura.** Derivant $f'(x)=\left(2x-x^2\right)e^{-x}$:

    $$\begin{aligned}f''(x)&=(2-2x)\,e^{-x}-\left(2x-x^2\right)e^{-x}\\[6pt]&=\left(x^2-4x+2\right)e^{-x}\end{aligned}$$

    $x^2-4x+2=0\ \Leftrightarrow\ x=2\pm\sqrt2$, és a dir, $x\approx0{,}59$ i $x\approx3{,}41$. Còncava $\smile$ en $\left(-\infty,2-\sqrt2\right)\cup\left(2+\sqrt2,+\infty\right)$ i convexa $\frown$ en $\left(2-\sqrt2,2+\sqrt2\right)$. **Punts d'inflexió** aproximadament en $(0{,}59;\;0{,}19)$ i $(3{,}41;\;0{,}38)$.

    **7. Taula resum.**

    | $x$ | $f'$ | $f''$ | $f$ |
    |:--|:-:|:-:|:--|
    | $(-\infty,0)$ | $-$ | $+$ | $\searrow\ \smile$ |
    | $0$ | $0$ | $+$ | mínim $(0,0)$ |
    | $\left(0,2-\sqrt2\right)$ | $+$ | $+$ | $\nearrow\ \smile$ |
    | $2-\sqrt2$ | $+$ | $0$ | inflexió |
    | $\left(2-\sqrt2,2\right)$ | $+$ | $-$ | $\nearrow\ \frown$ |
    | $2$ | $0$ | $-$ | màxim $\left(2,\frac{4}{e^2}\right)$ |
    | $\left(2,2+\sqrt2\right)$ | $-$ | $-$ | $\searrow\ \frown$ |
    | $2+\sqrt2$ | $-$ | $0$ | inflexió |
    | $\left(2+\sqrt2,+\infty\right)$ | $-$ | $+$ | $\searrow\ \smile$ |

    <div class="figura" markdown="1">
    ![Gràfica de y = x² e^(−x): baixa des de +∞ fins al mínim a l'origen, puja fins al màxim (2, 4/e²) i després s'acosta a l'eix OX; té dues inflexions, a x ≈ 0,59 i a x ≈ 3,41](../../img/derivades/prac_estudi_exponencial.svg)
    </div>

### Exercici 42

Considera la funció $f(x)=\dfrac{x^3}{x^2-1}$.

- **a)** Troba'n el domini, les simetries i les asímptotes.
- **b)** Comprova que $f'(x)=\dfrac{x^2\left(x^2-3\right)}{\left(x^2-1\right)^2}$ i estudia'n la monotonia i els extrems relatius.
- **c)** Què passa en $x=0$? Fes un esbós de la gràfica.

??? note "Mostra la solució"

    **a)** Domini: $\mathbb{R}\setminus\{-1,1\}$. És **senar**: $f(-x)=\dfrac{-x^3}{x^2-1}=-f(x)$.

    * Verticals $x=-1$ i $x=1$. Per exemple, $\lim\limits_{x\to1^+}f(x)=\dfrac{1}{0^+}=+\infty$ i $\lim\limits_{x\to1^-}f(x)=\dfrac{1}{0^-}=-\infty$; en $x=-1$ és a l'inrevés, per la simetria.
    * Obliqua: dividint, $\dfrac{x^3}{x^2-1}=x+\dfrac{x}{x^2-1}$, i l'últim terme tendeix a $0$. L'asímptota és $y=x$.

    **b)** Per la regla del quocient:

    $$\begin{aligned}f'(x)&=\frac{3x^2\left(x^2-1\right)-x^3\cdot2x}{\left(x^2-1\right)^2}\\[6pt]&=\frac{x^4-3x^2}{\left(x^2-1\right)^2}=\frac{x^2\left(x^2-3\right)}{\left(x^2-1\right)^2}\end{aligned}$$

    S'anul·la en $x=0$ i en $x=\pm\sqrt3$. Com que $x^2\ge0$ i el denominador és positiu, el signe és el de $x^2-3$: creixent en $\left(-\infty,-\sqrt3\right)\cup\left(\sqrt3,+\infty\right)$ i decreixent en $\left(-\sqrt3,-1\right)\cup(-1,1)\cup\left(1,\sqrt3\right)$.

    * **Màxim relatiu** en $\left(-\sqrt3,-\dfrac{3\sqrt3}{2}\right)\approx(-1{,}73;\;-2{,}60)$.
    * **Mínim relatiu** en $\left(\sqrt3,\dfrac{3\sqrt3}{2}\right)\approx(1{,}73;\;2{,}60)$.

    **c)** En $x=0$, $f'(0)=0$, però $f'$ és negativa a banda i banda: **no hi ha extrem**. És un punt amb tangent horitzontal on la funció continua decreixent. De fet, és un punt d'inflexió: $f''(x)=\dfrac{2x\left(x^2+3\right)}{\left(x^2-1\right)^3}$ canvia de signe en $x=0$.

    La gràfica té tres branques: a l'esquerra de $-1$ puja fins al màxim i baixa cap a $-\infty$; entre $-1$ i $1$ baixa de $+\infty$ a $-\infty$ passant per l'origen amb tangent horitzontal; a la dreta d'$1$ és la simètrica de la primera respecte de l'origen, amb el mínim en $\left(\sqrt3,\frac{3\sqrt3}{2}\right)$ i acostant-se a $y=x$.
