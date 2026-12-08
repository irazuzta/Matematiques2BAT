# Curvatura i punts d'inflexió

A l'apartat anterior hem vist que el signe de $f'$ ens diu on creix i on decreix una funció. Però dues funcions creixents poden tenir formes molt diferents: $e^x$ creix cada vegada més de pressa, i $\ln x$, cada vegada més a poc a poc. Aquesta diferència és la **curvatura** de la gràfica. Com que la curvatura depèn de com canvia el pendent, és a dir, de com canvia $f'$, la informarà el signe de la **derivada segona** $f''$.

## Funcions còncaves i convexes

!!! abstract "Definició: còncava i convexa"
    Sigui $f$ una funció derivable en $x=a$.

    * $f$ és **còncava** $\smile$ en $a$ si, a prop d'$a$, la gràfica és **per sobre** de la recta tangent en $a$.
    * $f$ és **convexa** $\frown$ en $a$ si, a prop d'$a$, la gràfica és **per sota** de la recta tangent en $a$.

    Diem que $f$ és còncava o convexa en un interval si ho és en tots els seus punts.

!!! warning "Compte: els noms canvien segons el llibre"
    No tots els textos fan servir els mots *còncava* i *convexa* en el mateix sentit: n'hi ha que diuen *convexa* el que aquí anomenem *còncava*, i al revés. Per evitar confusions, escriu sempre el **símbol** al costat del nom: còncava $\smile$, convexa $\frown$. El que no canvia mai és el símbol.

!!! abstract "Definició: punt d'inflexió"
    Un **punt d'inflexió** és un punt del domini en què $f$ és contínua i **canvia de curvatura**: passa de còncava a convexa o de convexa a còncava. En un punt d'inflexió, la gràfica **travessa** la recta tangent.

La paràbola $y=x^2$ és còncava $\smile$ a tot $\mathbb{R}$, i $y=-x^2$ és convexa $\frown$. A la figura següent, la funció $y=x^3$ és convexa $\frown$ per a $x<0$ (la gràfica és per sota de la tangent en $x=-1$) i còncava $\smile$ per a $x>0$ (és per sobre de la tangent en $x=1$). A l'origen canvia de curvatura: és un punt d'inflexió, i la gràfica travessa la tangent $y=0$.

<div class="figura" markdown="1">
![Gràfica de y = x³ amb les tangents en x = −1, per sobre de la corba, en x = 1, per sota de la corba, i en x = 0, la recta y = 0, que la corba travessa](../img/derivades/curvatura_cubica.svg)
</div>

## Curvatura i derivada segona

Fixa't en el que passa amb els pendents de les tangents. En una zona còncava $\smile$, com la de $y=x^2$, els pendents **augmenten** d'esquerra a dreta: primer negatius, després zero, després positius. És a dir, $f'$ és creixent, i això passa quan $f''>0$. En una zona convexa $\frown$, els pendents disminueixen: $f'$ és decreixent i $f''<0$.

!!! tip "Propietat: signe de la derivada segona i curvatura"
    Sigui $f$ una funció dues vegades derivable en un interval obert $I$.

    * Si $f''(x)>0$ per a tot $x\in I$, aleshores $f$ és **còncava** $\smile$ en $I$.
    * Si $f''(x)<0$ per a tot $x\in I$, aleshores $f$ és **convexa** $\frown$ en $I$.

    A més, si $f$ té un punt d'inflexió en $a$ i $f''(a)$ existeix, aleshores $f''(a)=0$.

Estudiar la curvatura de $f$ és, doncs, estudiar la monotonia de $f'$. El mètode és el mateix de l'apartat anterior, «pujant un pis» de derivació:

| Monotonia de $f$ | Curvatura de $f$ |
|:--|:--|
| calculem $f'$ | calculem $f''$ |
| candidats: $f'(x)=0$ | candidats: $f''(x)=0$ |
| signe de $f'$ | signe de $f''$ |
| $f'>0$: creixent $\nearrow$ | $f''>0$: còncava $\smile$ |
| $f'<0$: decreixent $\searrow$ | $f''<0$: convexa $\frown$ |
| canvi de signe: extrem | canvi de signe: inflexió |

També hi ha candidats a inflexió on $f''$ no existeix, però en els exemples d'aquest curs gairebé sempre els trobarem resolent $f''(x)=0$. Com amb la monotonia, cal marcar a la recta real els punts que no són del domini.

!!! example "**Exemple 1:** un punt d'inflexió amb tangent inclinada"
    Estudia la curvatura de $f(x)=x^3+3x$.

    * $f'(x)=3x^2+3$ i $f''(x)=6x$. Candidat: $f''(x)=0\ \Leftrightarrow\ x=0$.

    | Interval | Signe de $f''$ | $f$ |
    |:--|:--|:--|
    | $(-\infty,0)$ | $f''(-1)=-6<0$ | convexa $\frown$ |
    | $(0,+\infty)$ | $f''(1)=6>0$ | còncava $\smile$ |

    En $x=0$ canvia la curvatura: hi ha un **punt d'inflexió** en $(0,0)$. La tangent en aquest punt té pendent $f'(0)=3$: no cal que sigui horitzontal.

!!! warning "Compte: $f''(a)=0$ no assegura que hi hagi inflexió"
    La funció $f(x)=x^4$ té $f''(x)=12x^2$, que s'anul·la en $x=0$. Però $f''(x)>0$ a banda i banda de $0$: la funció és còncava $\smile$ a tot $\mathbb{R}$ i en $x=0$ no hi ha inflexió, sinó un mínim. Com passava amb $f'$ i els extrems, cal comprovar que $f''$ **canvia de signe**.

!!! example "**Exemple 2:** estudi de la curvatura"
    Estudia la curvatura de $f(x)=e^x-\dfrac12\,x^2$ i troba la tangent en el punt d'inflexió.

    * Domini: $\mathbb{R}$. Derivades: $f'(x)=e^x-x$ i $f''(x)=e^x-1$.
    * Candidats: $e^x-1=0\ \Leftrightarrow\ e^x=1\ \Leftrightarrow\ x=0$.

    | Interval | Signe de $f''$ | $f$ |
    |:--|:--|:--|
    | $(-\infty,0)$ | $f''(-1)=\dfrac1e-1<0$ | convexa $\frown$ |
    | $(0,+\infty)$ | $f''(1)=e-1>0$ | còncava $\smile$ |

    Hi ha un **punt d'inflexió** en $\big(0,f(0)\big)=(0,1)$. La tangent en aquest punt té pendent $f'(0)=1$:

    $$y-1=1\cdot(x-0)\quad\Leftrightarrow\quad y=x+1$$

<div class="figura" markdown="1">
![Gràfica de y = eˣ − x²/2 amb el punt d'inflexió (0, 1) i la tangent y = x + 1, que la gràfica travessa: per sota a l'esquerra i per sobre a la dreta](../img/derivades/inflexio_exponencial.svg)
</div>

!!! example "**Exemple 3:** curvatura d'una funció racional"
    Estudia la curvatura de $f(x)=\dfrac{x^2}{x^2-1}$, la funció de l'exemple 3 de l'apartat anterior.

    Derivant $f'(x)=\dfrac{-2x}{\left(x^2-1\right)^2}$ amb la regla del quocient i simplificant, s'obté

    $$f''(x)=\frac{6x^2+2}{\left(x^2-1\right)^3}$$

    * El numerador és sempre positiu: $f''$ no s'anul·la mai i no hi ha candidats a inflexió.
    * El signe de $f''$ és el de $\left(x^2-1\right)^3$, és a dir, el de $x^2-1$. Hem de marcar $x=\pm1$, que no són del domini.

    | Interval | Signe de $f''$ | $f$ |
    |:--|:--|:--|
    | $(-\infty,-1)$ | $+$ | còncava $\smile$ |
    | $(-1,1)$ | $-$ | convexa $\frown$ |
    | $(1,+\infty)$ | $+$ | còncava $\smile$ |

    La curvatura canvia en $x=\pm1$, però **no hi ha punts d'inflexió**, perquè aquests punts no són del domini.

## Criteri de la derivada segona per als extrems

La curvatura ofereix una altra manera de classificar els punts de tangent horitzontal. Si $f'(a)=0$ i la gràfica és còncava $\smile$, la tangent horitzontal queda per sota: és el fons d'una vall, un mínim. Si és convexa $\frown$, la tangent queda per sobre: és un cim, un màxim.

!!! tip "Propietat: criteri de la derivada segona"
    Sigui $f$ dues vegades derivable amb $f'(a)=0$.

    * Si $f''(a)>0$, en $a$ hi ha un **mínim relatiu**.
    * Si $f''(a)<0$, en $a$ hi ha un **màxim relatiu**.
    * Si $f''(a)=0$, el criteri no decideix: cal estudiar el signe de $f'$.

!!! example "**Exemple 4:** classificar extrems amb la derivada segona"
    Classifica els punts crítics de $f(x)=x^3-3x$ amb el criteri de la derivada segona.

    Ja sabem que $f'(x)=3x^2-3$ s'anul·la en $x=\pm1$. Com que $f''(x)=6x$:

    * $f''(-1)=-6<0$: **màxim relatiu** en $(-1,2)$.
    * $f''(1)=6>0$: **mínim relatiu** en $(1,-2)$.

    És el mateix resultat que vam obtenir amb el signe de $f'$, amb menys feina.

El criteri és molt còmode als problemes d'optimització, però no sempre decideix: per a $x^4$, $x^3$ i $-x^4$ es té $f'(0)=f''(0)=0$, i en $x=0$ hi ha, respectivament, un mínim, un punt d'inflexió i un màxim. En aquests casos cal tornar al signe de $f'$.

## Problemes amb paràmetres

Les dades sobre la curvatura també es tradueixen en equacions: «$f$ té un punt d'inflexió en $x=a$» implica $f''(a)=0$.

!!! example "**Exemple 5:** extrem i inflexió"
    Troba $a$ i $b$ perquè $f(x)=x^3+ax^2+bx$ tingui un punt d'inflexió en $x=1$ i un extrem relatiu en $x=3$. Classifica l'extrem.

    * $f'(x)=3x^2+2ax+b$ i $f''(x)=6x+2a$.
    * Inflexió en $x=1$: $f''(1)=6+2a=0\ \Rightarrow\ a=-3$.
    * Extrem en $x=3$: $f'(3)=27-18+b=0\ \Rightarrow\ b=-9$.

    La funció és $f(x)=x^3-3x^2-9x$. Com que $f''(3)=18-6=12>0$, en $x=3$ hi ha un **mínim relatiu**, el punt $(3,-27)$. I, com que $f''(x)=6x-6$ canvia de signe en $x=1$, el punt $(1,-11)$ és efectivament d'inflexió.

## Taula resum

| Volem… | Fem… |
|:--|:--|
| saber on és còncava $\smile$ o convexa $\frown$ | estudiar el signe de $f''$ |
| trobar els candidats a inflexió | resoldre $f''(x)=0$ |
| confirmar una inflexió | comprovar que $f''$ canvia de signe i que el punt és del domini |
| classificar un punt amb $f'(a)=0$ | $f''(a)>0$: mínim; $f''(a)<0$: màxim; $f''(a)=0$: signe de $f'$ |
| fer servir una inflexió coneguda en $a$ | imposar $f''(a)=0$ |

Ja tenim totes les eines per descriure una funció: domini, punts de tall, asímptotes, monotonia i curvatura. A l'apartat següent les combinarem per fer l'**estudi complet** d'una funció i dibuixar-ne la gràfica.
