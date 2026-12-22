# Potències de matrius

Exercicis 12–17. Intenta resoldre cada exercici abans de desplegar-ne la solució pas a pas.

### Exercici 12

**Potència per inducció.** Donada la matriu $A=\begin{pmatrix}1&0\\1&1\end{pmatrix}$:

- **a)** Calcula $A^2$, $A^3$ i $A^4$.
- **b)** Dedueix l'expressió general d'$A^n$.
- **c)** Calcula $A^{100}$.

??? note "Mostra la solució"

    **a)** Cada potència s'obté multiplicant l'anterior per $A$:

    $$\begin{aligned}A^2&=\begin{pmatrix}1&0\\1&1\end{pmatrix}\begin{pmatrix}1&0\\1&1\end{pmatrix}=\begin{pmatrix}1&0\\2&1\end{pmatrix}\\[6pt]A^3&=A^2\cdot A=\begin{pmatrix}1&0\\3&1\end{pmatrix},\qquad A^4=\begin{pmatrix}1&0\\4&1\end{pmatrix}\end{aligned}$$

    **b)** L'element de baix a l'esquerra coincideix amb l'exponent, i la resta no canvia:

    $$A^n=\begin{pmatrix}1&0\\n&1\end{pmatrix}$$

    **c)** $A^{100}=\begin{pmatrix}1&0\\100&1\end{pmatrix}$.

### Exercici 13

**Una matriu cíclica.** Sigui $B=\begin{pmatrix}1&-1\\1&0\end{pmatrix}$.

- **a)** Calcula $B^2$ i $B^3$, i dedueix que $B^6=I$.
- **b)** Calcula $B^{17}$ i $B^{40}$.

??? note "Mostra la solució"

    **a)** Calculem les primeres potències:

    $$\begin{aligned}B^2&=\begin{pmatrix}1&-1\\1&0\end{pmatrix}\begin{pmatrix}1&-1\\1&0\end{pmatrix}=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}\\[6pt]B^3&=B^2\cdot B=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}\begin{pmatrix}1&-1\\1&0\end{pmatrix}\\[6pt]&=\begin{pmatrix}-1&0\\0&-1\end{pmatrix}=-I\end{aligned}$$

    Per tant, $B^6=B^3\cdot B^3=(-I)(-I)=I$.

    **b)** El període és $6$. Dividim els exponents entre $6$:

    * $17=6\cdot2+5$, de manera que $B^{17}=B^5=B^3\cdot B^2=-B^2=\begin{pmatrix}0&1\\-1&1\end{pmatrix}$.
    * $40=6\cdot6+4$, de manera que $B^{40}=B^4=B^3\cdot B=-B=\begin{pmatrix}-1&1\\-1&0\end{pmatrix}$.

### Exercici 14

**Una matriu nilpotent.** Comprova que la matriu $C=\begin{pmatrix}0&1&1\\0&0&1\\0&0&0\end{pmatrix}$ és nilpotent d'ordre $3$. Quant val $C^n$ per a $n\geq3$?

??? note "Mostra la solució"

    $$\begin{aligned}C^2&=\begin{pmatrix}0&1&1\\0&0&1\\0&0&0\end{pmatrix}\begin{pmatrix}0&1&1\\0&0&1\\0&0&0\end{pmatrix}=\begin{pmatrix}0&0&1\\0&0&0\\0&0&0\end{pmatrix}\\[6pt]C^3&=C^2\cdot C=\begin{pmatrix}0&0&0\\0&0&0\\0&0&0\end{pmatrix}\end{aligned}$$

    $C^2\neq O$ i $C^3=O$: $C$ és nilpotent d'ordre $3$. Per a $n\geq3$, $C^n=C^3\cdot C^{n-3}=O$.

### Exercici 15

**Potència n-èsima d'una matriu d'ordre 3.** Sigui $A=\begin{pmatrix}1&0&0\\1&1&0\\1&0&1\end{pmatrix}$.

- **a)** Calcula $A^2$ i $A^3$.
- **b)** Dedueix una fórmula general per a $A^n$.

??? note "Mostra la solució"

    **a)** Multiplicant successivament per $A$:

    $$\begin{gathered}A^2=\begin{pmatrix}1&0&0\\2&1&0\\2&0&1\end{pmatrix}\\[6pt]A^3=A^2\cdot A=\begin{pmatrix}1&0&0\\3&1&0\\3&0&1\end{pmatrix}\end{gathered}$$

    **b)** Els dos elements de la primera columna per sota de la diagonal coincideixen amb l'exponent:

    $$A^n=\begin{pmatrix}1&0&0\\n&1&0\\n&0&1\end{pmatrix}$$

    Es comprova per inducció: $A^n\cdot A$ té a la primera columna $(1,\ n+1,\ n+1)$ i la resta igual.

### Exercici 16

**Una potència molt gran.** Comprova que la matriu $M=\begin{pmatrix}0&1\\-1&-1\end{pmatrix}$ compleix $M^3=I$ i fes-ho servir per calcular $M^{2026}$.

??? note "Mostra la solució"

    $$\begin{aligned}M^2&=\begin{pmatrix}0&1\\-1&-1\end{pmatrix}\begin{pmatrix}0&1\\-1&-1\end{pmatrix}=\begin{pmatrix}-1&-1\\1&0\end{pmatrix}\\[6pt]M^3&=M^2\cdot M=\begin{pmatrix}-1&-1\\1&0\end{pmatrix}\begin{pmatrix}0&1\\-1&-1\end{pmatrix}\\[6pt]&=\begin{pmatrix}1&0\\0&1\end{pmatrix}\end{aligned}$$

    Com que $2026=3\cdot675+1$:

    $$M^{2026}=\left(M^3\right)^{675}\cdot M=I\cdot M=\begin{pmatrix}0&1\\-1&-1\end{pmatrix}$$

### Exercici 17

**Arrels quadrades de la identitat.** Donada $A=\begin{pmatrix}a&0\\1&a\end{pmatrix}$, hi ha algun valor d'$a$ per al qual $A^2=I$?

??? note "Mostra la solució"

    $$A^2=\begin{pmatrix}a&0\\1&a\end{pmatrix}\begin{pmatrix}a&0\\1&a\end{pmatrix}=\begin{pmatrix}a^2&0\\2a&a^2\end{pmatrix}$$

    Igualant amb $I$, cal que $a^2=1$ i $2a=0$ alhora. De la segona, $a=0$, però aleshores $a^2=0\neq1$. **No hi ha cap valor d'$a$** que ho compleixi.
