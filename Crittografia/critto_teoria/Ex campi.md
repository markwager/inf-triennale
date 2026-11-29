## Esercizio: Costruzione del campo finito $\mathbb{F}_8 = \mathbb{F}_{2^3}$

**Traccia:** Costruire esplicitamente il campo finito di ordine $8$ ($\mathbb{F}_8 = \mathbb{F}_{2^3}$) tramite il teorema dell'anello quoziente $\mathbb{Z}_p[x]/(f(x))$ (Teorema A.4.11 Stinson / Teorema 1.61 L&N). Individuare un polinomio irriducibile adatto, elencare tutti gli elementi del campo, costruire le tabelle di addizione e moltiplicazione e determinare l'inverso moltiplicativo di ogni elemento non nullo.

---

### Passo 1: Trovare un polinomio irriducibile di grado $3$ in $\mathbb{Z}_2[x]$

Poiché $q = 8 = 2^3$, lavoriamo sul campo base $\mathbb{Z}_2 = \{0, 1\}$ (dove somma e sottrazione coincidono: $-1 \equiv 1 \pmod 2$) e cerchiamo un polinomio **irriducibile** $f(x) \in \mathbb{Z}_2[x]$ di grado $k = 3$.

Per il criterio di irriducibilità di grado $2$ e $3$ (Corollario 1.64 L&N), un polinomio di grado $3$ in $\mathbb{Z}_2[x]$ è irriducibile **se e solo se non ha radici in $\mathbb{Z}_2$**, cioè se e solo se $f(0) \neq 0$ e $f(1) \neq 0$:

- Affinché $f(0) \neq 0$, il termine noto deve essere $1$ (altrimenti $f(x)$ è divisibile per $x$).
- Restano solo $4$ candidati monici di grado $3$ con termine noto $1$; valutiamoli in $x = 1$:
  1. $f_1(x) = x^3 + 1 \implies f_1(1) = 1 + 1 = 0 \pmod 2$ (**riducibile**: $x^3 + 1 = (x + 1)(x^2 + x + 1)$).
  2. $f_2(x) = x^3 + x + 1 \implies f_2(0) = 1 \neq 0,\; f_2(1) = 1 + 1 + 1 = 1 \neq 0$ (**irriducibile**).
  3. $f_3(x) = x^3 + x^2 + 1 \implies f_3(0) = 1 \neq 0,\; f_3(1) = 1 + 1 + 1 = 1 \neq 0$ (**irriducibile**).
  4. $f_4(x) = x^3 + x^2 + x + 1 \implies f_4(1) = 1 + 1 + 1 + 1 = 0 \pmod 2$ (**riducibile**: $x^3 + x^2 + x + 1 = (x + 1)(x^2 + 1) = (x + 1)^3$).

Scegliamo il polinomio irriducibile:

$$f(x) = x^3 + x + 1 \in \mathbb{Z}_2[x]$$

*(Nota: scegliendo l'altro polinomio irriducibile $x^3 + x^2 + 1$ otterremmo un campo finito di ordine $8$ isomorfo a questo.)*

---

### Passo 2: Costruzione dell'anello quoziente ed elenco degli $8$ elementi

Per il **Teorema A.4.11**, essendo $f(x) = x^3 + x + 1$ irriducibile di grado $3$ su $\mathbb{Z}_2$, l'anello quoziente delle classi di resto modulo l'ideale principale $(x^3 + x + 1)$:

$$\mathbb{F}_8 = \mathbb{Z}_2[x] / (x^3 + x + 1)$$

è un **campo finito di ordine $2^3 = 8$**.

I suoi elementi sono le $8$ classi di resto $[r(x)] = r(x) + (x^3 + x + 1)$ rappresentate univocamente da tutti i polinomi $r(x) = a_2 x^2 + a_1 x + a_0 \in \mathbb{Z}_2[x]$ di grado strettamente minore di $3$:

$$\mathbb{F}_8 = \big\{\,[0],\; [1],\; [x],\; [x+1],\; [x^2],\; [x^2+1],\; [x^2+x],\; [x^2+x+1]\,\big\}$$

**Regole di riduzione modulo $(x^3 + x + 1)$:**
Poiché il generatore dell'ideale coincide con la classe zero, vale $[x^3 + x + 1] = [0]$. Portando $[x + 1]$ a destra (ricordando che in $\mathbb{Z}_2$ vale $[-1] = [1]$) si ottengono subito le due relazioni chiave per ridurre qualunque prodotto di grado fino a $4$:

$$[x^3] = [x + 1]$$

$$[x^4] = [x] \cdot [x^3] = [x(x + 1)] = [x^2 + x]$$

---

### Passo 3: Tabella dell'Addizione ($+$)

L'addizione tra classi di resto si esegue sommando i polinomi rappresentanti coefficiente per coefficiente modulo $2$ (XOR dei coefficienti), senza bisogno di ridurre modulo $f(x)$ perché il grado rimane sempre $< 3$. Ogni elemento è l'opposto di sé stesso ($[a(x)] + [a(x)] = [0]$).

| $+$ | $[0]$ | $[1]$ | $[x]$ | $[x+1]$ | $[x^2]$ | $[x^2+1]$ | $[x^2+x]$ | $[x^2+x+1]$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$[0]$** | $[0]$ | $[1]$ | $[x]$ | $[x+1]$ | $[x^2]$ | $[x^2+1]$ | $[x^2+x]$ | $[x^2+x+1]$ |
| **$[1]$** | $[1]$ | $[0]$ | $[x+1]$ | $[x]$ | $[x^2+1]$ | $[x^2]$ | $[x^2+x+1]$ | $[x^2+x]$ |
| **$[x]$** | $[x]$ | $[x+1]$ | $[0]$ | $[1]$ | $[x^2+x]$ | $[x^2+x+1]$ | $[x^2]$ | $[x^2+1]$ |
| **$[x+1]$** | $[x+1]$ | $[x]$ | $[1]$ | $[0]$ | $[x^2+x+1]$ | $[x^2+x]$ | $[x^2+1]$ | $[x^2]$ |
| **$[x^2]$** | $[x^2]$ | $[x^2+1]$ | $[x^2+x]$ | $[x^2+x+1]$ | $[0]$ | $[1]$ | $[x]$ | $[x+1]$ |
| **$[x^2+1]$** | $[x^2+1]$ | $[x^2]$ | $[x^2+x+1]$ | $[x^2+x]$ | $[1]$ | $[0]$ | $[x+1]$ | $[x]$ |
| **$[x^2+x]$** | $[x^2+x]$ | $[x^2+x+1]$ | $[x^2]$ | $[x^2+1]$ | $[x]$ | $[x+1]$ | $[0]$ | $[1]$ |
| **$[x^2+x+1]$** | $[x^2+x+1]$ | $[x^2+x]$ | $[x^2+1]$ | $[x^2]$ | $[x+1]$ | $[x]$ | $[1]$ | $[0]$ |

---

### Passo 4: Tabella della Moltiplicazione ($\cdot$)

Per moltiplicare due classi $[a(x)] \cdot [b(x)]$, si calcola il prodotto polinomiale $a(x)b(x)$ in $\mathbb{Z}_2[x]$ e poi si riduce modulo $x^3 + x + 1$ (tramite divisione euclidea o sostituendo $[x^3] = [x + 1]$ e $[x^4] = [x^2 + x]$).

**Esempi espliciti di calcolo:**
- $[x] \cdot [x^2 + 1] = [x^3 + x] = [(x + 1) + x] = [2x + 1] = [1]$
- $[x + 1] \cdot [x^2 + x] = [x^3 + x^2 + x^2 + x] = [x^3 + x] = [(x + 1) + x] = [1]$
- $[x^2 + 1] \cdot [x^2 + x + 1] = [x^4 + x^3 + x^2 + x^2 + x + 1] = [x^4 + x^3 + x + 1]$
  - *Con sostituzione:* $[(x^2 + x) + (x + 1) + x + 1] = [x^2 + 3x + 2] = [x^2 + x]$
  - *Verifica con divisione lunga:* $x^4 + x^3 + x + 1 = (x + 1)(x^3 + x + 1) + (x^2 + x)$, quindi il resto è esattamente $x^2 + x$.

| $\cdot$ | $[0]$ | $[1]$ | $[x]$ | $[x+1]$ | $[x^2]$ | $[x^2+1]$ | $[x^2+x]$ | $[x^2+x+1]$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$[0]$** | $[0]$ | $[0]$ | $[0]$ | $[0]$ | $[0]$ | $[0]$ | $[0]$ | $[0]$ |
| **$[1]$** | $[0]$ | $[1]$ | $[x]$ | $[x+1]$ | $[x^2]$ | $[x^2+1]$ | $[x^2+x]$ | $[x^2+x+1]$ |
| **$[x]$** | $[0]$ | $[x]$ | $[x^2]$ | $[x^2+x]$ | $[x+1]$ | $[1]$ | $[x^2+x+1]$ | $[x^2+1]$ |
| **$[x+1]$** | $[0]$ | $[x+1]$ | $[x^2+x]$ | $[x^2+1]$ | $[x^2+x+1]$ | $[x^2]$ | $[1]$ | $[x]$ |
| **$[x^2]$** | $[0]$ | $[x^2]$ | $[x+1]$ | $[x^2+x+1]$ | $[x^2+x]$ | $[x]$ | $[x^2+1]$ | $[1]$ |
| **$[x^2+1]$** | $[0]$ | $[x^2+1]$ | $[1]$ | $[x^2]$ | $[x]$ | $[x^2+x+1]$ | $[x+1]$ | $[x^2+x]$ |
| **$[x^2+x]$** | $[0]$ | $[x^2+x]$ | $[x^2+x+1]$ | $[1]$ | $[x^2+1]$ | $[x+1]$ | $[x]$ | $[x^2]$ |
| **$[x^2+x+1]$** | $[0]$ | $[x^2+x+1]$ | $[x^2+1]$ | $[x]$ | $[1]$ | $[x^2+x]$ | $[x^2]$ | $[x+1]$ |

---

### Passo 5: Inversi moltiplicativi e verifica con l'Algoritmo Euclideo Esteso

Osservando la tabella della moltiplicazione, ogni riga non nulla contiene esattamente una volta l'identità $[1]$, a conferma che $\mathbb{F}_8$ è un campo. Gli inversi moltiplicativi sono:

| Elemento $[a(x)]$ | $[1]$ | $[x]$ | $[x+1]$ | $[x^2]$ | $[x^2+1]$ | $[x^2+x]$ | $[x^2+x+1]$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Inverso $[a(x)]^{-1}$** | $[1]$ | $[x^2+1]$ | $[x^2+x]$ | $[x^2+x+1]$ | $[x]$ | $[x+1]$ | $[x^2]$ |

**Verifica di $[x^2 + x + 1]^{-1}$ tramite Algoritmo Euclideo Esteso in $\mathbb{Z}_2[x]$:**

1. Dividiamo $f(x) = x^3 + x + 1$ per $a(x) = x^2 + x + 1$:

   $$x^3 + x + 1 = (x + 1)(x^2 + x + 1) + x$$

2. Dividiamo $x^2 + x + 1$ per il resto $x$:

   $$x^2 + x + 1 = (x + 1) \cdot x + 1$$

3. Risaliamo a ritroso (ricordando che in $\mathbb{Z}_2$ vale $- = +$ e $(x + 1)^2 = x^2 + 1$):

   $$\begin{aligned}
   1 &= (x^2 + x + 1) + (x + 1)x \\
     &= (x^2 + x + 1) + (x + 1)\big[(x^3 + x + 1) + (x + 1)(x^2 + x + 1)\big] \\
     &= (x + 1)(x^3 + x + 1) + \big[1 + (x + 1)^2\big](x^2 + x + 1) \\
     &= (x + 1)(x^3 + x + 1) + x^2(x^2 + x + 1)
   \end{aligned}$$

Passando alle classi di resto modulo $(x^3 + x + 1)$, il termine multiplo di $x^3 + x + 1$ si annulla e otteniamo:

$$[x^2] \cdot [x^2 + x + 1] = [1] \implies [x^2 + x + 1]^{-1} = [x^2]$$

---

## Esercizio 2.1 (L&N, Cap. 2): Irriducibilità su $\mathbb{F}_{11}$, cardinalità $121$ e isomorfismo

**Traccia:** Dimostrare che $x^2 + 1$ è irriducibile su $\mathbb{F}_{11}$ e mostrare direttamente che $\mathbb{F}_{11}[x]/(x^2 + 1)$ ha $121$ elementi. Dimostrare inoltre che $x^2 + x + 4$ è irriducibile su $\mathbb{F}_{11}$ e provare che $\mathbb{F}_{11}[x]/(x^2 + 1)$ è isomorfo a $\mathbb{F}_{11}[x]/(x^2 + x + 4)$.

---

### Passo 1: Irriducibilità di $f(x) = x^2 + 1$ su $\mathbb{F}_{11}$

Poiché $f(x)$ ha grado $2$, per il **Teorema 1.69 L&N** esso è irriducibile su $\mathbb{F}_{11}$ **se e solo se non possiede radici in $\mathbb{F}_{11}$**, cioè se e solo se non esiste alcun $a \in \mathbb{F}_{11}$ tale che $a^2 + 1 \equiv 0 \pmod{11}$ (ovvero $a^2 \equiv 10 \pmod{11}$).

Calcoliamo $a^2 \bmod 11$ per tutti gli elementi di $\mathbb{F}_{11} = \{0, 1, \dots, 10\}$ (sfruttando il fatto che $(-a)^2 = a^2$):

| $a \in \mathbb{F}_{11}$ | $0$ | $1,\; 10$ | $2,\; 9$ | $3,\; 8$ | $4,\; 7$ | $5,\; 6$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **$a^2 \bmod 11$** | $0$ | $1$ | $4$ | $9$ | $5$ | $3$ |
| **$f(a) = (a^2 + 1) \bmod 11$** | $1$ | $2$ | $5$ | $10$ | $6$ | $4$ |

I quadrati in $\mathbb{F}_{11}$ sono $\{0, 1, 3, 4, 5, 9\}$, tra i quali non compare $10 \equiv -1$. Pertanto $f(a) \neq 0$ per ogni $a \in \mathbb{F}_{11}$, e dunque **$x^2 + 1$ è irriducibile su $\mathbb{F}_{11}$**.

---

### Passo 2: Dimostrazione diretta che $\mathbb{F}_{11}[x]/(x^2 + 1)$ ha $121$ elementi

Per l'Algoritmo di Divisione Euclidea in $\mathbb{F}_{11}[x]$ (Teorema 1.48 L&N), dividendo un qualunque polinomio $h(x) \in \mathbb{F}_{11}[x]$ per $x^2 + 1$, esistono e sono unici due polinomi $q(x), r(x) \in \mathbb{F}_{11}[x]$ tali che:

$$h(x) = q(x)(x^2 + 1) + r(x) \qquad \text{con } r(x) = 0 \text{ oppure } \deg(r) < 2$$

Passando alle classi di resto modulo l'ideale principale $(x^2 + 1)$, poiché $[q(x)(x^2 + 1)] = [0]$, ogni classe $[h(x)] \in \mathbb{F}_{11}[x]/(x^2 + 1)$ si può scrivere come $[r(x)] = [a_1 x + a_0]$ con $a_0, a_1 \in \mathbb{F}_{11}$.

Mostriamo ora che polinomi distinti di grado $< 2$ individuano **classi di resto distinte**: supponiamo che $[a_1 x + a_0] = [b_1 x + b_0]$ in $\mathbb{F}_{11}[x]/(x^2 + 1)$. Allora la differenza $(a_1 - b_1)x + (a_0 - b_0)$ appartiene all'ideale $(x^2 + 1)$, cioè è divisibile per $x^2 + 1$. Poiché un polinomio di grado $< 2$ può essere divisibile per un polinomio di grado $2$ solo se è il polinomio nullo, deve necessariamente essere $a_1 - b_1 = 0$ e $a_0 - b_0 = 0$, ossia $a_1 = b_1$ e $a_0 = b_0$.

Esiste quindi una corrispondenza biunivoca tra gli elementi di $\mathbb{F}_{11}[x]/(x^2 + 1)$ e le coppie ordinate $(a_0, a_1) \in \mathbb{F}_{11} \times \mathbb{F}_{11}$. Poiché ciascuno dei due coefficienti può assumere indipendentemente $11$ valori, il numero totale di elementi è esattamente:

$$\left|\mathbb{F}_{11}[x]/(x^2 + 1)\right| = 11 \times 11 = 11^2 = 121$$

---

### Passo 3: Irriducibilità di $g(x) = x^2 + x + 4$ su $\mathbb{F}_{11}$

Completiamo il quadrato in $\mathbb{F}_{11}[x]$. Osservando che in $\mathbb{F}_{11}$ vale $1 \equiv 12 \pmod{11}$ e $4 \equiv 37 = 36 + 1 \pmod{11}$, possiamo riscrivere $g(x)$ come:

$$g(x) = x^2 + x + 4 = x^2 + 12x + 37 = (x + 6)^2 + 1 \in \mathbb{F}_{11}[x]$$

Un elemento $a \in \mathbb{F}_{11}$ è radice di $g(x)$ se e solo se $(a + 6)^2 + 1 = 0$ in $\mathbb{F}_{11}$, ossia se e solo se $u = a + 6 \in \mathbb{F}_{11}$ soddisfa $u^2 + 1 = 0$. Ma al **Passo 1** abbiamo già dimostrato che $u^2 + 1 = 0$ non ha soluzioni in $\mathbb{F}_{11}$.

Dunque $g(x)$ non ha radici in $\mathbb{F}_{11}$; essendo di grado $2$, per il **Teorema 1.69 L&N** **$x^2 + x + 4$ è irriducibile su $\mathbb{F}_{11}$**.

---

### Passo 4: Isomorfismo tra $\mathbb{F}_{11}[x]/(x^2 + 1)$ e $\mathbb{F}_{11}[x]/(x^2 + x + 4)$

Per chiarezza notazionale indichiamo la variabile del secondo quoziente con $y$ e poniamo:

$$F_1 = \mathbb{F}_{11}[x]/(x^2 + 1) \qquad \text{e} \qquad F_2 = \mathbb{F}_{11}[y]/(y^2 + y + 4)$$

*(Nota teorica: già per il Teorema 2.5 L&N entrambi sono campi finiti di ordine $121$ e quindi isomorfi; qui costruiamo esplicitamente l'isomorfismo.)*

Dall'identità $y^2 + y + 4 = (y + 6)^2 + 1$ in $\mathbb{F}_{11}[y]$, nell'anello quoziente $F_2$ la classe $[y + 6]_2$ soddisfa esattamente l'equazione del generatore di $F_1$:

$$[y + 6]_2^2 + [1]_2 = [y^2 + 12y + 37]_2 = [y^2 + y + 4]_2 = [0]_2 \implies [y + 6]_2^2 = [-1]_2$$

Definiamo allora la mappa $\varphi : F_1 \to F_2$ mandando $[x]_1 \mapsto [y + 6]_2$ e lasciando fissi gli elementi di $\mathbb{F}_{11}$:

$$\varphi([a + bx]_1) = [a + b(y + 6)]_2 = [(a + 6b) + by]_2 \qquad \forall\, a, b \in \mathbb{F}_{11}$$

Verifichiamo che $\varphi$ è un **isomorfismo di campi**:

1. **Conservazione della somma:** Per ogni $[a + bx]_1, [c + dx]_1 \in F_1$:
   $$\begin{aligned}
   \varphi([a + bx]_1 + [c + dx]_1) &= \varphi([(a + c) + (b + d)x]_1) \\
   &= [(a + c) + (b + d)(y + 6)]_2 \\
   &= [a + b(y + 6)]_2 + [c + d(y + 6)]_2 = \varphi([a + bx]_1) + \varphi([c + dx]_1)
   \end{aligned}$$

2. **Conservazione del prodotto:** In $F_1$ vale $[x]_1^2 = [-1]_1$, quindi $[a + bx]_1 \cdot [c + dx]_1 = [(ac - bd) + (ad + bc)x]_1$. Applicando $\varphi$:
   $$\varphi([a + bx]_1 \cdot [c + dx]_1) = [(ac - bd) + (ad + bc)(y + 6)]_2$$
   D'altra parte, in $F_2$ vale $[y + 6]_2^2 = [-1]_2$, perciò:
   $$\begin{aligned}
   \varphi([a + bx]_1) \cdot \varphi([c + dx]_1) &= [a + b(y + 6)]_2 \cdot [c + d(y + 6)]_2 \\
   &= [ac + (ad + bc)(y + 6) + bd(y + 6)^2]_2 \\
   &= [(ac - bd) + (ad + bc)(y + 6)]_2
   \end{aligned}$$
   I due risultati coincidono.

3. **Biunivocità:** La mappa ammette inversa esplicita $\varphi^{-1} : F_2 \to F_1$ definita sostituendo $[y]_2 \mapsto [x - 6]_1 = [x + 5]_1$:
   $$\varphi^{-1}([u + vy]_2) = [u + v(x + 5)]_1 = [(u + 5v) + vx]_1$$
   Infatti:
   - $\varphi(\varphi^{-1}([u + vy]_2)) = [(u + 5v) + v(y + 6)]_2 = [u + 11v + vy]_2 = [u + vy]_2$;
   - $\varphi^{-1}(\varphi([a + bx]_1)) = [(a + 6b) + 5b + bx]_1 = [a + 11b + bx]_1 = [a + bx]_1$.

Pertanto $\varphi$ è un isomorfismo di campi e $\mathbb{F}_{11}[x]/(x^2 + 1) \cong \mathbb{F}_{11}[x]/(x^2 + x + 4)$. $\blacksquare$

---

## Esercizio 2.5 (L&N, Cap. 2): Determinare tutti gli elementi primitivi di $\mathbb{F}_{17}$

**Traccia:** Determinare tutti gli elementi primitivi del campo finito $\mathbb{F}_{17}$.

---

### Passo 1: Struttura del gruppo moltiplicativo $\mathbb{F}_{17}^*$ e criterio di primitività

Il gruppo moltiplicativo degli elementi non nulli di $\mathbb{F}_{17}$ è $\mathbb{F}_{17}^* = \{1, 2, \dots, 16\}$, che per il **Teorema 2.8 L&N** è un gruppo ciclico di ordine:

$$|\mathbb{F}_{17}^*| = 17 - 1 = 16 = 2^4$$

Il numero totale di elementi primitivi (generatori di $\mathbb{F}_{17}^*$) è quindi:

$$\phi(16) = \phi(2^4) = 2^4 - 2^3 = 16 - 8 = 8$$

Poiché l'ordine di ogni elemento $a \in \mathbb{F}_{17}^*$ divide $16 = 2^4$, gli ordini possibili sono $\{1, 2, 4, 8, 16\}$. Un elemento $a \in \mathbb{F}_{17}^*$ ha ordine $16$ (cioè è primitivo) **se e solo se $a^8 \not\equiv 1 \pmod{17}$** (ovvero $a^8 \equiv -1 \equiv 16 \pmod{17}$).

---

### Passo 2: Trovare un primo elemento primitivo

- **Test su $a = 2$:**
  $$2^2 = 4, \qquad 2^4 = 16 \equiv -1 \pmod{17}, \qquad 2^8 \equiv (-1)^2 = 1 \pmod{17}$$
  Quindi $\operatorname{ord}(2) = 8 \neq 16$: $2$ **non** è primitivo.

- **Test su $a = 3$:**
  $$3^2 = 9, \qquad 3^4 = 81 = 4 \cdot 17 + 13 \equiv 13 \equiv -4 \pmod{17}, \qquad 3^8 \equiv (-4)^2 = 16 \equiv -1 \not\equiv 1 \pmod{17}$$
  Poiché $3^8 \not\equiv 1 \pmod{17}$, l'ordine di $3$ non divide $8$; dovendo dividere $16$, è necessariamente $\operatorname{ord}(3) = 16$. Dunque **$3$ è un elemento primitivo di $\mathbb{F}_{17}$**.

---

### Passo 3: Generare tutti gli $8$ elementi primitivi

Se $g$ è un generatore di un gruppo ciclico di ordine $n$, allora $g^k$ è anch'esso generatore **se e solo se $\gcd(k, n) = 1$**. Nel nostro caso $n = 16 = 2^4$, quindi i generatori sono esattamente le potenze $3^k \bmod 17$ con **$k$ dispari**, ossia $k \in \{1, 3, 5, 7, 9, 11, 13, 15\}$.

Calcoliamo le potenze di $3$ modulo $17$ (per $k > 8$ sfruttiamo $3^{j+8} = 3^j \cdot 3^8 \equiv -3^j \equiv 17 - 3^j \pmod{17}$):

| $k$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ | $14$ | $15$ | $16$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$3^k \bmod 17$** | **$3$** | $9$ | **$10$** | $13$ | **$5$** | $15$ | **$11$** | $16$ | **$14$** | $8$ | **$7$** | $4$ | **$12$** | $2$ | **$6$** | $1$ |
| **$\gcd(k, 16) = 1$?** | **Sì** | No | **Sì** | No | **Sì** | No | **Sì** | No | **Sì** | No | **Sì** | No | **Sì** | No | **Sì** | No |

Selezionando i valori corrispondenti agli esponenti dispari e ordinandoli in senso crescente, tutti gli $8$ elementi primitivi di $\mathbb{F}_{17}$ sono:

$$\{3,\; 5,\; 6,\; 7,\; 10,\; 11,\; 12,\; 14\}$$

*(Verifica rapida: per ogni $a$ dell'elenco, anche il suo opposto $17 - a$ e il suo inverso $a^{-1} \bmod 17$ appartengono all'elenco: coppie di opposti $(3,14), (5,12), (6,11), (7,10)$; coppie di inversi $(3,6), (5,7), (10,12), (11,14)$.)*

---

## Esercizio 2.23 (L&N, Cap. 2): Polinomi con derivata formale nulla su $\mathbb{F}_q$

**Traccia:** Sia $\mathbb{F}_q$ un campo finito di caratteristica $p$. Dimostrare che un polinomio $f \in \mathbb{F}_q[x]$ soddisfa $f'(x) = 0$ **se e solo se** $f$ è la potenza $p$-esima di qualche polinomio in $\mathbb{F}_q[x]$ (cioè esiste $g \in \mathbb{F}_q[x]$ tale che $f(x) = (g(x))^p$).

---

### Dimostrazione

Poiché $\mathbb{F}_q$ è un campo finito di caratteristica prima $p$, per il **Teorema 2.2 L&N** si ha $q = p^r$ per un opportuno intero $r \ge 1$. Scriviamo il polinomio generico $f \in \mathbb{F}_q[x]$ come:

$$f(x) = \sum_{i=0}^{n} a_i x^i \qquad (a_i \in \mathbb{F}_q)$$

La sua derivata formale in $\mathbb{F}_q[x]$ è:

$$f'(x) = \sum_{i=1}^{n} i a_i x^{i-1}$$

#### 1. Condizione Sufficiente ($\Leftarrow$: se $f = g^p$, allora $f' = 0$)

Supponiamo che esista $g(x) \in \mathbb{F}_q[x]$ tale che $f(x) = (g(x))^p$.

- **Via regola della derivata di una potenza:** Derivando formalmente otteniamo:
  $$f'(x) = p \cdot (g(x))^{p-1} g'(x)$$
  Poiché $\operatorname{char}(\mathbb{F}_q) = p$, in $\mathbb{F}_q[x]$ il fattore intero $p$ è nullo ($p \cdot 1 = 0$), dunque **$f'(x) = 0$**.

- *(In alternativa, sviluppando direttamente: scrivendo $g(x) = \sum_{j=0}^{m} b_j x^j$ e applicando il Teorema 1.46 L&N in caratteristica $p$, si ha $f(x) = (g(x))^p = \sum_{j=0}^{m} b_j^p x^{pj}$; derivando termine a termine, $f'(x) = \sum_{j=1}^{m} (pj) b_j^p x^{pj-1} = 0$ perché $p \mid pj$.)*

#### 2. Condizione Necessaria ($\Rightarrow$: se $f' = 0$, allora $f = g^p$ per qualche $g \in \mathbb{F}_q[x]$)

Supponiamo che $f'(x) = 0$ in $\mathbb{F}_q[x]$. Allora ogni coefficiente della derivata deve annullarsi in $\mathbb{F}_q$:

$$i a_i = 0 \qquad \forall\, i \in \{1, 2, \dots, n\}$$

Poiché $\mathbb{F}_q$ è un campo (quindi privo di divisori dello zero) di caratteristica prima $p$, si ha $i \cdot 1 = 0$ in $\mathbb{F}_q$ **se e solo se** $p$ divide $i$. Pertanto, per ogni indice $i$ non divisibile per $p$ vale $i \cdot 1 \neq 0$, e la condizione $i a_i = 0$ obbliga **$a_i = 0$**.

Sopravvivono dunque solo i termini il cui esponente è un multiplo di $p$. Posto $m = \lfloor n / p \rfloor$, il polinomio $f(x)$ ha necessariamente la forma:

$$f(x) = \sum_{j=0}^{m} a_{pj} x^{pj}$$

Resta da mostrare che ogni coefficiente $a_{pj} \in \mathbb{F}_q$ è la potenza $p$-esima di un elemento $b_j \in \mathbb{F}_q$. Poiché $q = p^r$ con $r \ge 1$, dal **Lemma 2.3 L&N** sappiamo che ogni elemento $c \in \mathbb{F}_q$ soddisfa $c^q = c$, cioè $c^{p^r} = c$. Definiamo allora per ciascun $j = 0, 1, \dots, m$:

$$b_j = a_{pj}^{p^{r-1}} \in \mathbb{F}_q$$

(si tratta di una potenza ben definita in $\mathbb{F}_q$ perché $p^{r-1} \ge 1$). Elevando alla $p$-esima potenza otteniamo:

$$b_j^p = \left(a_{pj}^{p^{r-1}}\right)^p = a_{pj}^{p^r} = a_{pj}^q = a_{pj}$$

Definiamo infine il polinomio $g(x) = \sum_{j=0}^{m} b_j x^j \in \mathbb{F}_q[x]$. Applicando ripetutamente l'identità $(u + v)^p = u^p + v^p$ valida in caratteristica $p$ (Teorema 1.46 L&N), risulta:

$$(g(x))^p = \left(\sum_{j=0}^{m} b_j x^j\right)^p = \sum_{j=0}^{m} (b_j x^j)^p = \sum_{j=0}^{m} b_j^p x^{pj} = \sum_{j=0}^{m} a_{pj} x^{pj} = f(x)$$

Dunque $f$ è la potenza $p$-esima di $g \in \mathbb{F}_q[x]$. $\blacksquare$

> [!note] Osservazione (Perché serve che il campo sia finito)
> Nell'implicazione ($\Rightarrow$), il fatto che $\mathbb{F}_q$ sia **finito** è fondamentale per garantire che ogni coefficiente $a_{pj}$ ammetta una radice $p$-esima $b_j \in \mathbb{F}_q$ (tramite la suriettività dell'endomorfismo di Frobenius $b \mapsto b^p$, equivalente alla formula $b_j = a_{pj}^{p^{r-1}}$). Su un campo infinito di caratteristica $p$ questo può fallire: ad esempio sul campo delle funzioni razionali $\mathbb{F}_p(t)$, il polinomio $x^p - t$ ha derivata nulla ma non è una potenza $p$-esima in $\mathbb{F}_p(t)[x]$.