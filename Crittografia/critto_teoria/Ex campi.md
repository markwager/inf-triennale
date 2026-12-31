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

Sì, per un modulo piccolo come $p = 11$ è decisamente meglio: non devi indovinare nessun completamento del quadrato, i conti sono tutti meccanici e a prova di errore, e la traccia non chiede una formula esplicita per l'isomorfismo ma solo di _provare che i due campi sono isomorfi_, quindi il Teorema 2.5 chiude il Passo 4 in tre righe pulite.
  
L'unico vantaggio del completamento del quadrato è che ti regala subito la mappa $\varphi([x]_1) = [y + 6]_2$ nel caso un prof te la chiedesse esplicitamente all'orale; per tutto il resto, questa versione è più lineare e sicura.
  

## Esercizio 2.1 (Risoluzione lineare con Metodo A e Teorema 2.5)

**Traccia:** Dimostrare che $x^2 + 1$ è irriducibile su $\mathbb{F}_{11}$ e mostrare direttamente che $\mathbb{F}_{11}[x]/(x^2 + 1)$ ha $121$ elementi. Dimostrare inoltre che $x^2 + x + 4$ è irriducibile su $\mathbb{F}_{11}$ e provare che $\mathbb{F}_{11}[x]/(x^2 + 1)$ è isomorfo a $\mathbb{F}_{11}[x]/(x^2 + x + 4)$.
  

### Passo 1: Irriducibilità di $f(x) = x^2 + 1$ su $\mathbb{F}_{11}$ (sostituzione diretta)

Poiché $f(x) = x^2 + 1$ ha grado $2$, per il **Corollario 1.69 L&N** è irriducibile su $\mathbb{F}_{11}$ se e solo se non possiede radici in $\mathbb{F}_{11} = \{0, 1, \dots, 10\}$. Sostituiamo uno per uno tutti i valori da $0$ a $10$ e riduciamo modulo $11$:
  

|**a∈F11​**|**Calcolo a2+1**|**Riduzione mod11**|
|---|---|---|
|$0$|$0^2 + 1 = 1$|$1$|
|$1$|$1^2 + 1 = 2$|$2$|
|$2$|$2^2 + 1 = 5$|$5$|
|$3$|$3^2 + 1 = 10$|$10$|
|$4$|$4^2 + 1 = 17$|$6$|
|$5$|$5^2 + 1 = 26$|$4$|
|$6$|$6^2 + 1 = 37$|$4$|
|$7$|$7^2 + 1 = 50$|$6$|
|$8$|$8^2 + 1 = 65$|$10$|
|$9$|$9^2 + 1 = 82$|$5$|
|$10$|$10^2 + 1 = 101$|$2$|

Poiché $f(a) \not\equiv 0 \pmod{11}$ per ogni $a \in \mathbb{F}_{11}$, il polinomio non ha radici in $\mathbb{F}_{11}$ ed è quindi **irriducibile su $\mathbb{F}_{11}$**.
  

### Passo 2: Dimostrazione diretta che $\mathbb{F}_{11}[x]/(x^2 + 1)$ ha $121$ elementi

Per l'**Algoritmo di Divisione Euclidea** in $\mathbb{F}_{11}[x]$ (Teorema 1.48 L&N), dividendo un qualunque polinomio $h(x) \in \mathbb{F}_{11}[x]$ per $x^2 + 1$ esistono e sono unici $q(x), r(x) \in \mathbb{F}_{11}[x]$ tali che:
  
$$h(x) = q(x)(x^2 + 1) + r(x)$$
con $r(x) = 0$ oppure grado di $r$ strettamente minore di $2$.
  

1. **Ogni classe ha un rappresentante di grado al massimo $1$:** passando alle classi di resto modulo l'ideale $(x^2 + 1)$, il multiplo $[q(x)(x^2 + 1)]$ vale $[0]$, quindi ogni classe si scrive nella forma $[r(x)] = [a_1 x + a_0]$ con $a_1, a_0 \in \mathbb{F}_{11}$.
    
2. **Nessun doppione tra polinomi di grado minore di $2$:** se due classi coincidono, $[a_1 x + a_0] = [b_1 x + b_0]$, allora la loro differenza sta nella classe zero, cioè nell'ideale $(x^2 + 1)$:
    
    $$(a_1 - b_1)x + (a_0 - b_0) = q(x)(x^2 + 1)$$
    
    Un polinomio di grado al massimo $1$ può essere divisibile per $x^2 + 1$ (grado $2$) solo se è il polinomio nullo; quindi tutti i suoi coefficienti devono annullarsi: $a_1 - b_1 = 0$ e $a_0 - b_0 = 0$, ossia $a_1 = b_1$ e $a_0 = b_0$.
    

Gli elementi di $\mathbb{F}_{11}[x]/(x^2 + 1)$ sono quindi in corrispondenza biunivoca con le coppie $(a_1, a_0) \in \mathbb{F}_{11} \times \mathbb{F}_{11}$. Essendoci $11$ scelte indipendenti per $a_1$ e $11$ per $a_0$, la cardinalità è esattamente:
  
$$\left\vert{}\mathbb{F}_{11}[x]/(x^2 + 1)\right\vert{} = 11 \times 11 = 11^2 = 121$$

### Passo 3: Irriducibilità di $g(x) = x^2 + x + 4$ su $\mathbb{F}_{11}$ (Metodo A — sostituzione diretta)

Anche $g(x) = x^2 + x + 4$ ha grado $2$, quindi per il **Corollario 1.69 L&N** basta verificare che non abbia radici in $\mathbb{F}_{11}$ valutando $g(a) \bmod 11$ per ogni $a \in \{0, 1, \dots, 10\}$:
  

|**a∈F11​**|**Calcolo a2+a+4**|**Riduzione mod11**|
|---|---|---|
|$0$|$0 + 0 + 4 = 4$|$4$|
|$1$|$1 + 1 + 4 = 6$|$6$|
|$2$|$4 + 2 + 4 = 10$|$10$|
|$3$|$9 + 3 + 4 = 16$|$5$|
|$4$|$16 + 4 + 4 = 24$|$2$|
|$5$|$25 + 5 + 4 = 34$|$1$|
|$6$|$36 + 6 + 4 = 46$|$2$|
|$7$|$49 + 7 + 4 = 60$|$5$|
|$8$|$64 + 8 + 4 = 76$|$10$|
|$9$|$81 + 9 + 4 = 94$|$6$|
|$10$|$100 + 10 + 4 = 114$|$4$|

Il risultato non è mai $0 \pmod{11}$: dunque $g(x)$ non ha radici in $\mathbb{F}_{11}$ ed è **irriducibile su $\mathbb{F}_{11}$**.
  

### Passo 4: Isomorfismo tra $\mathbb{F}_{11}[x]/(x^2 + 1)$ e $\mathbb{F}_{11}[x]/(x^2 + x + 4)$

1. Dai Passi 1 e 3 sappiamo che sia $x^2 + 1$ sia $x^2 + x + 4$ sono polinomi **irriducibili di grado $2$** in $\mathbb{F}_{11}[x]$.
    
2. Per il **Teorema di costruzione tramite anello quoziente** (Teorema 1.61 L&N / A.4.11 Stinson), entrambi gli anelli quoziente $\mathbb{F}_{11}[x]/(x^2 + 1)$ e $\mathbb{F}_{11}[x]/(x^2 + x + 4)$ sono **campi finiti di ordine $11^2 = 121$**.
    
3. Per il **Teorema 2.5 L&N (Esistenza e Unicità dei Campi Finiti)**, tutti i campi finiti aventi lo stesso ordine $q = p^n$ sono isomorfi tra loro (essendo tutti isomorfi al campo di spezzamento di $x^{121} - x$ su $\mathbb{F}_{11}$).
    

Pertanto:
$$\mathbb{F}_{11}[x]/(x^2 + 1) \cong \mathbb{F}_{11}[x]/(x^2 + x + 4) \qquad \blacksquare$$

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

