# Operacions amb límits i indeterminacions

A l'apartat anterior hem calculat límits de funcions senzilles. Però la majoria de funcions es construeixen **combinant-ne** d'altres: sumant-les, multiplicant-les o dividint-les. Volem poder calcular el límit del conjunt a partir dels límits de cada part. Veurem que gairebé sempre funciona com esperaríem, i que hi ha uns pocs casos, les **indeterminacions**, en què les regles no ens donen la resposta i cal treballar més.

## Propietats dels límits

Quan els límits de $f$ i $g$ són nombres reals, el límit d'una suma, d'un producte o d'un quocient es calcula operant els límits.

!!! tip "Propietat: operacions amb límits finits"
    Si $\lim\limits_{x\to a}f(x)=L$ i $\lim\limits_{x\to a}g(x)=M$, amb $L,M\in\mathbb{R}$, aleshores:

    * **Suma i diferència:** $\lim\limits_{x\to a}\big(f(x)\pm g(x)\big)=L\pm M$.
    * **Producte:** $\lim\limits_{x\to a}\big(f(x)\cdot g(x)\big)=L\cdot M$.
    * **Quocient:** si $M\neq0$, $\lim\limits_{x\to a}\dfrac{f(x)}{g(x)}=\dfrac{L}{M}$.

    Les mateixes regles valen per als límits laterals i per als límits quan $x\to\pm\infty$.

!!! example "**Exemple 1:** operar amb límits coneguts"
    Sabem que $\lim\limits_{x\to1}f(x)=3$ i $\lim\limits_{x\to1}g(x)=-2$. Calcula $\lim\limits_{x\to1}\big(2f(x)-g(x)\big)$ i $\lim\limits_{x\to1}\dfrac{f(x)\,g(x)}{f(x)+g(x)}$.

    * $\lim\limits_{x\to1}\big(2f(x)-g(x)\big)=2\cdot3-(-2)=8$.
    * El denominador tendeix a $3+(-2)=1\neq0$, de manera que podem aplicar la regla del quocient:

        $$\lim_{x\to1}\frac{f(x)\,g(x)}{f(x)+g(x)}=\frac{3\cdot(-2)}{1}=-6.$$

Els límits també respecten les desigualtats, amb un matís important.

!!! tip "Propietat: conservació de l'ordre"
    Si $f(x)<g(x)$ per a tots els $x$ propers a $a$ i existeixen $\lim\limits_{x\to a}f(x)=L$ i $\lim\limits_{x\to a}g(x)=M$, aleshores $L\leq M$.

!!! warning "Compte: la desigualtat estricta no es conserva"
    Encara que $f(x)<g(x)$, els límits poden ser iguals. Per exemple, $0<x^2$ per a tot $x\neq0$, però $\lim\limits_{x\to0}0=0=\lim\limits_{x\to0}x^2$. Per això la conclusió és $L\leq M$ i no $L<M$.

## Operacions amb infinits i amb zero

Quan algun dels límits és $\pm\infty$, o quan un denominador tendeix a $0$, les regles anteriors no serveixen directament. Tot i així, en la majoria de casos el resultat es pot deduir raonant què passa amb nombres molt grans o molt petits. Per abreujar, escrivim les operacions «amb» els límits, entenent per exemple que $L+\infty$ vol dir «una funció que tendeix a $L$ més una que tendeix a $+\infty$».

!!! tip "Suma i diferència"
    | Operació | Resultat |
    |:--|:-:|
    | $L+(+\infty)$, $\ L\in\mathbb{R}$ | $+\infty$ |
    | $L+(-\infty)$, $\ L\in\mathbb{R}$ | $-\infty$ |
    | $(+\infty)+(+\infty)$ | $+\infty$ |
    | $(-\infty)+(-\infty)$ | $-\infty$ |
    | $(+\infty)-(+\infty)$ | **indeterminació** |

!!! tip "Producte"
    | Operació | Resultat |
    |:--|:-:|
    | $L\cdot(\pm\infty)$, $\ L>0$ | $\pm\infty$ |
    | $L\cdot(\pm\infty)$, $\ L<0$ | $\mp\infty$ |
    | $(\pm\infty)\cdot(\pm\infty)$ | $\pm\infty$, segons la regla dels signes |
    | $0\cdot(\pm\infty)$ | **indeterminació** |

!!! tip "Quocient"
    | Operació | Resultat |
    |:--|:-:|
    | $\dfrac{L}{\pm\infty}$, $\ L\in\mathbb{R}$ | $0$ |
    | $\dfrac{\pm\infty}{L}$, $\ L\neq0$ | $\pm\infty$, segons la regla dels signes |
    | $\dfrac{L}{0}$, $\ L\neq0$ | $\pm\infty$, cal estudiar els límits laterals |
    | $\dfrac{0}{0}$ | **indeterminació** |
    | $\dfrac{\pm\infty}{\pm\infty}$ | **indeterminació** |

Totes aquestes regles es poden entendre pensant en nombres concrets. Per exemple, $\dfrac{L}{\pm\infty}=0$ perquè dividir un nombre fix entre un de molt gran dona un resultat molt petit, i $\dfrac{L}{0}$ és infinit perquè dividir entre un nombre molt petit dona un resultat molt gran. El signe d'aquest darrer cas depèn de si el denominador s'acosta a $0$ per valors positius o negatius; ho estudiarem a l'apartat següent.

!!! example "**Exemple 2:** operacions que no són indeterminacions"
    * $\lim\limits_{x\to+\infty}\left(x^3+2x^2\right)$: és $(+\infty)+(+\infty)=+\infty$.
    * $\lim\limits_{x\to0^+}\left(5+\dfrac{1}{x}\right)$: és $5+(+\infty)=+\infty$.
    * $\lim\limits_{x\to+\infty}\big(-4\left(x^2+1\right)\big)$: és $-4\cdot(+\infty)=-\infty$.
    * $\lim\limits_{x\to-\infty}\dfrac{7}{2-x^3}$: el denominador tendeix a $2-(-\infty)=+\infty$, de manera que és $\dfrac{7}{+\infty}=0$.

## Les indeterminacions

!!! abstract "Definició: indeterminació"
    Diem que un límit presenta una **indeterminació** quan, en aplicar les regles anteriors, obtenim una expressió que no determina el resultat. El límit pot existir i valer qualsevol cosa, o pot no existir: per saber-ho cal **transformar** primer l'expressió.

Per veure que una indeterminació realment no determina res, n'hi ha prou de comparar tres límits del tipus $\dfrac{0}{0}$ en $x=0$:

$$
\lim_{x\to0}\frac{x^2}{x}=0,\qquad
\lim_{x\to0}\frac{2x}{x}=2,\qquad
\lim_{x\to0}\frac{x}{x^2}=\infty.
$$

En tots tres casos numerador i denominador tendeixen a $0$, però el resultat és diferent cada vegada: depèn de **com de ràpid** tendeix a zero cadascun.

Hi ha **set** tipus d'indeterminació. La taula recull en quina situació sol aparèixer cadascuna i la idea per resoldre-la, que desenvoluparem a l'apartat següent:

| Tipus | On sol aparèixer | Com es resol |
|:-:|:--|:--|
| $\dfrac{0}{0}$ | quocients en un punt on s'anul·len numerador i denominador | factoritzar i simplificar, o multiplicar pel conjugat |
| $\dfrac{\infty}{\infty}$ | quocients quan $x\to\pm\infty$ | comparar els termes dominants |
| ${\infty-\infty}$ | diferència de fraccions o d'arrels | reduir a comú denominador, o multiplicar pel conjugat |
| ${0\cdot\infty}$ | producte de funcions | escriure-ho com un quocient |
| $1^{\infty}$ | potències amb base i exponent variables | fer servir el nombre $e$ |
| $0^{0}$, $\ \infty^{0}$ | potències amb base i exponent variables | prendre logaritmes (ho veurem al tema de derivades) |

!!! warning "Compte: no tot el que hi sembla és una indeterminació"
    $(+\infty)+(+\infty)$, $\ 0\cdot L$, $\ \dfrac{0}{L}$ amb $L\neq0$, $\ \dfrac{L}{\infty}$ o $\ (+\infty)^{2}$ **no** són indeterminacions: el resultat queda determinat. Abans de posar-te a transformar, comprova si l'expressió és realment una de les set de la taula.

!!! example "**Exemple 3:** indeterminació o no?"
    Identifica de quin tipus és cada límit en substituir directament.

    * $\lim\limits_{x\to2}\dfrac{x^2-4}{x-2}$: numerador i denominador valen $0$. És una **indeterminació** $\dfrac{0}{0}$.
    * $\lim\limits_{x\to+\infty}\dfrac{3x^2+1}{x^2-5}$: tots dos tendeixen a $+\infty$. És una **indeterminació** $\dfrac{\infty}{\infty}$.
    * $\lim\limits_{x\to+\infty}\left(x^2-x\right)$: és del tipus $\infty-\infty$, una **indeterminació**. (De fet, amb la propietat dels polinomis de l'apartat anterior sabem que val $+\infty$.)
    * $\lim\limits_{x\to+\infty}\left(x^2+x\right)$: és $(+\infty)+(+\infty)=+\infty$. **No** és una indeterminació.
    * $\lim\limits_{x\to1}\dfrac{x-1}{x+1}$: és $\dfrac{0}{2}=0$. **No** és una indeterminació.

## Taula resum

| Expressió | Resultat |
|:--|:--|
| $L\pm M$, $\ L\cdot M$, $\ \dfrac{L}{M}$ ($M\neq0$) | s'opera directament |
| $L\pm\infty$, $\ \infty+\infty$ | $\pm\infty$ |
| $L\cdot\infty$ ($L\neq0$), $\ \infty\cdot\infty$ | $\pm\infty$, regla dels signes |
| $\dfrac{L}{\infty}$ | $0$ |
| $\dfrac{L}{0}$ ($L\neq0$) | $\pm\infty$, estudiant els laterals |
| $\infty-\infty$, $\ 0\cdot\infty$, $\ \dfrac00$, $\ \dfrac{\infty}{\infty}$, $\ 1^\infty$, $\ 0^0$, $\ \infty^0$ | **indeterminació** |

A l'apartat següent aprendrem a resoldre els casos $\dfrac{L}{0}$ i les indeterminacions que apareixen més sovint, i ho reunirem tot en un guió general per calcular qualsevol límit.
