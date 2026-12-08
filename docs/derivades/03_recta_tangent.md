# Recta tangent i recta normal

Al primer apartat hem vist que la recta tangent a una corba és la posició límit de les rectes secants i que el seu pendent és la derivada. Ara que ja sabem calcular derivades amb facilitat, podem escriure l'**equació de la recta tangent** en qualsevol punt d'una gràfica. És un dels exercicis més habituals de les PAU, sovint combinat amb una condició: que la tangent sigui horitzontal, que sigui paral·lela a una recta donada o que hi sigui perpendicular.

## Equació de la recta tangent

Ja coneixes l'equació punt-pendent d'una recta: la recta que passa pel punt $(x_0,y_0)$ i té pendent $m$ és $y-y_0=m\,(x-x_0)$. La tangent a la gràfica de $f$ en $x=a$ passa pel punt $\big(a,f(a)\big)$ i té pendent $f'(a)$.

!!! tip "Propietat: recta tangent"
    Si $f$ és derivable en $x=a$, la **recta tangent** a la gràfica de $f$ en el punt $\big(a,f(a)\big)$ és

    $$y-f(a)=f'(a)\,(x-a)$$

Per escriure-la, doncs, calen tres números: l'abscissa $a$, l'ordenada $f(a)$ i el pendent $f'(a)$.

!!! example "**Exemple 1:** tangent a una paràbola"
    Troba la recta tangent a $f(x)=x^2$ en el punt d'abscissa $x=1$.

    * Punt: $f(1)=1$. La tangent passa per $(1,1)$.
    * Pendent: $f'(x)=2x$, i per tant $f'(1)=2$.

    $$y-1=2\,(x-1)\quad\Leftrightarrow\quad y=2x-1$$

!!! example "**Exemple 2:** tangent a una funció irracional"
    Troba la recta tangent a $f(x)=\sqrt{x+3}$ en $x=1$.

    * Punt: $f(1)=\sqrt4=2$.
    * Pendent: $f'(x)=\dfrac{1}{2\sqrt{x+3}}$, i per tant $f'(1)=\dfrac14$.

    $$y-2=\frac14\,(x-1)\quad\Leftrightarrow\quad y=\frac14\,x+\frac74$$

!!! note "Pendent i angle d'inclinació"
    Si una recta forma un angle $\alpha$ amb el sentit positiu de l'eix d'abscisses, el seu pendent és $m=\tan\alpha$. Per exemple, la tangent de l'exemple 2 forma un angle $\alpha=\arctan\dfrac14\approx14{,}04^\circ$ amb l'eix $OX$.

## Tangents horitzontals

Una recta és horitzontal quan el seu pendent és $0$. Per tant, la gràfica de $f$ té **tangent horitzontal** en els punts on $f'(x)=0$. En aquests punts la tangent és la recta $y=f(a)$. Són els candidats a màxims i mínims, que estudiarem a l'apartat següent.

!!! example "**Exemple 3:** punts de tangent horitzontal"
    Troba els punts de la gràfica de $f(x)=x^3-3x^2$ en què la tangent és horitzontal.

    $$\begin{gathered}f'(x)=3x^2-6x=3x\,(x-2)=0\\[6pt]\Leftrightarrow\quad x=0\ \text{ o }\ x=2\end{gathered}$$

    Calculem les ordenades: $f(0)=0$ i $f(2)=8-12=-4$. **Resposta:** els punts són $(0,0)$ i $(2,-4)$, amb tangents $y=0$ i $y=-4$.

!!! example "**Exemple 4:** tangent horitzontal d'una funció racional"
    Troba la tangent a $f(x)=\dfrac{x^2}{x-1}$ en $x=2$.

    A l'apartat anterior hem calculat $f'(x)=\dfrac{x^2-2x}{(x-1)^2}$. Per tant, $f'(2)=0$ i $f(2)=4$. La tangent és la recta horitzontal $y=4$.

Recorda que en els punts on el quocient incremental tendeix a $\pm\infty$ la tangent és **vertical**, de la forma $x=a$, i la funció no és derivable, com passa amb $\sqrt[3]{x}$ en $x=0$.

## Tangent paral·lela a una recta donada

Dues rectes no verticals són **paral·leles** si i només si tenen el **mateix pendent**. Per trobar on la tangent és paral·lela a una recta de pendent $m$ cal resoldre l'equació $f'(x)=m$: la incògnita és ara el punt de tangència.

!!! example "**Exemple 5:** tangent paral·lela a una recta"
    Troba la recta tangent a $f(x)=x^2-4x+5$ que és paral·lela a la recta $y=2x+1$.

    * La recta $y=2x+1$ té pendent $2$. Busquem on $f'(x)=2$: $\ 2x-4=2\ \Rightarrow\ x=3$.
    * Punt de tangència: $f(3)=9-12+5=2$.

    $$y-2=2\,(x-3)\quad\Leftrightarrow\quad y=2x-4$$

    **Comprovació:** té el mateix pendent que $y=2x+1$ i una ordenada a l'origen diferent, de manera que és paral·lela i no coincident.

## Recta normal

La **recta normal** a una corba en un punt és la recta **perpendicular** a la tangent en aquest punt. Dues rectes no verticals de pendents $m$ i $m'$ són perpendiculars si i només si $m\cdot m'=-1$, és a dir, $m'=-\dfrac1m$.

!!! tip "Propietat: recta normal"
    Si $f'(a)\neq0$, la **recta normal** a la gràfica de $f$ en el punt $\big(a,f(a)\big)$ és

    $$y-f(a)=-\frac{1}{f'(a)}\,(x-a)$$

    Si $f'(a)=0$, la tangent és horitzontal i la normal és la recta vertical $x=a$.

!!! example "**Exemple 6:** tangent i normal a una paràbola"
    Troba la normal a $f(x)=x^2$ en el punt $(1,1)$.

    A l'exemple 1 hem vist que la tangent en aquest punt té pendent $2$. La normal té pendent $-\dfrac12$:

    $$y-1=-\frac12\,(x-1)\quad\Leftrightarrow\quad y=-\frac12\,x+\frac32$$

<div class="figura" markdown="1">
![La paràbola y = x² amb la recta tangent y = 2x − 1 i la recta normal y = −x/2 + 3/2 al punt (1, 1), perpendiculars entre elles](../img/derivades/tangent_normal.svg)
</div>

## Aproximació lineal

Prop del punt de tangència, la tangent i la corba gairebé es confonen. Per això podem fer servir la tangent, que és molt fàcil d'avaluar, per **aproximar** els valors de la funció en punts propers:

$$f(a+h)\approx f(a)+f'(a)\cdot h\qquad\text{si }h\text{ és petit}$$

!!! example "**Exemple 7:** aproximar una arrel"
    Fes servir la tangent a $f(x)=\sqrt x$ en $x=4$ per aproximar $\sqrt{4{,}1}$.

    * $f(4)=2$ i $f'(x)=\dfrac{1}{2\sqrt x}$, de manera que $f'(4)=\dfrac14$.
    * La tangent és $y=2+\dfrac14\,(x-4)$. Per a $x=4{,}1$:

    $$\sqrt{4{,}1}\approx2+\frac14\cdot0{,}1=2{,}025$$

    La calculadora dona $\sqrt{4{,}1}=2{,}02484\ldots$: l'error és inferior a una deumil·lèsima. Com més a prop del punt de tangència, millor és l'aproximació.

## Taula resum

| Dades | Què cal fer |
|:--|:--|
| abscissa $a$ del punt | calcular $f(a)$ i $f'(a)$ i substituir a $y-f(a)=f'(a)(x-a)$ |
| tangent horitzontal | resoldre $f'(x)=0$ |
| tangent paral·lela a una recta de pendent $m$ | resoldre $f'(x)=m$ |
| tangent perpendicular a una recta de pendent $m$ | resoldre $f'(x)=-\dfrac1m$ |
| recta normal en $a$ | pendent $-\dfrac{1}{f'(a)}$ |
| aproximar $f(a+h)$ | $f(a)+f'(a)\cdot h$ |

Els punts de tangent horitzontal no són qualssevol: sovint són el cim o el fons de la gràfica. A l'apartat següent veurem com la derivada ens diu on creix i on decreix una funció i on té els **màxims i mínims**.
