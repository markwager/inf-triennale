

# Appendice A: Teoria dei Numeri e Concetti Algebrici per la Crittografia

## A.1 Aritmetica Modulare

- **Definizione A.1.1 (Congruenze):** Siano $a$ e $b$ numeri interi e $m$ un intero positivo. Diciamo che $a \equiv b \pmod m$ se $m$ divide la differenza $a - b$. L'espressione $a \equiv b \pmod m$ è chiamata **congruenza** e si legge "$a$ è congruo a $b$ modulo $m$". Il numero $m$ è chiamato **modulo**.
    
      
    
- **Definizione A.1.2 (Riduzione Modulare):** Dividendo $a$ e $b$ per $m$ otteniamo quozienti e resti interi: $a = q_1m + r_1$ e $b = q_2m + r_2$, con $0 \le r_1 \le m - 1$ e $0 \le r_2 \le m - 1$. Allora $a \equiv b \pmod m$ se e solo se $r_1 = r_2$. Utilizziamo la notazione $a \bmod m$ per indicare il resto $r_1$ quando $a$ è diviso per $m$. Sostituire $a$ con $a \bmod m$ si definisce **riduzione modulare** ($a$ è ridotto modulo $m$).
    
      
    

> [!example] Esempio A.1.3 (Calcolo di riduzioni modulari e numeri negativi) Valutiamo $a \bmod m$ sia con numeri positivi che negativi (ad esempio con modulo $m = 26$):
> 
>   
> 
> - **Caso positivo:** Per $a = 101$ e $m = 26$, dividendo otteniamo $101 = 3 \times 26 + 23$ (dove $0 \le 23 < 26$). Pertanto $101 \bmod 26 = 23$.
>     
>       
>     
> - **Caso negativo:** Per $a = -19$ e $m = 26$, poiché il resto $r_1$ deve soddisfare $0 \le r_1 \le 25$, scriviamo $-19 = (-1) \times 26 + 7$ (oppure usiamo la proprietà $(-a) \bmod m = m - (a \bmod m) = 26 - 19 = 7$). Pertanto $(-19) \bmod 26 = 7$.
>     
>       
>     

- **Definizione A.1.4 (Inverso Moltiplicativo Modulo $m$):** Siano $a$ un intero e $m$ un intero positivo. Un intero $b \in \mathbb{Z}_m$ si dice **inverso moltiplicativo** (_multiplicative inverse_) di $a$ modulo $m$, denotato con $a^{-1} \bmod m$, se soddisfa:

  $$a \cdot b \equiv 1 \pmod m$$

  L'inverso moltiplicativo di $a$ modulo $m$ esiste (ed è unico in $\mathbb{Z}_m$) **se e solo se** $a$ e $m$ sono coprimi, ovvero $\gcd(a, m) = 1$.

- **Calcolo Generale (`EXTENDED EUCLIDEAN ALGORITHM`):** Per numeri grandi, l'inverso $a^{-1} \bmod m$ si calcola in tempo polinomiale tramite l'`EXTENDED EUCLIDEAN ALGORITHM`, che trova due interi $s, t \in \mathbb{Z}$ tali da soddisfare l'**identità di Bézout** $sa + tm = \gcd(a, m) = 1$. Riducendo modulo $m$, il termine $tm$ si annulla e si ottiene $sa \equiv 1 \pmod m$, da cui:

  $$a^{-1} \equiv s \bmod m$$

- **Trucchi di Calcolo Rapido a Mano (senza Euclideo Esteso):** Quando i numeri sono piccoli o hanno una struttura favorevole, conviene ricavare $a^{-1} \bmod m$ direttamente con uno dei seguenti quattro metodi:

  1. **Formula del multiplo $(1 + km)/a$:** Poiché $a \cdot x \equiv 1 \pmod m$ equivale a $a \cdot x = 1 + km$ per qualche intero $k \ge 0$, si provano piccoli valori $k = 1, 2, 3, \dots$ finché $1 + km$ non risulta divisibile esattamente per $a$; il quoziente $x = (1 + km)/a$ è l'inverso cercato.
  2. **Sostituzione con il rappresentante negativo ($a - m$):** Se $a$ è vicino a $m$, conviene riscriverlo come $a \equiv -(m - a) \pmod m$ e usare la proprietà $(-c)^{-1} \equiv -(c^{-1}) \pmod m$. In particolare, per $a = m - 1 \equiv -1 \pmod m$ vale sempre $(m - 1)^{-1} \equiv m - 1 \pmod m$.
  3. **Scomposizione in fattori ($(bc)^{-1} \equiv b^{-1} c^{-1} \pmod m$):** Se $a$ è composto ($a = b \cdot c$), si possono calcolare separatamente gli inversi più piccoli $b^{-1}$ e $c^{-1}$ modulo $m$ e poi moltiplicarli tra loro riducendo modulo $m$.
  4. **Piccolo Teorema di Fermat (solo per modulo $m = p$ primo):** Se $p$ è primo e $a \not\equiv 0 \pmod p$, allora $a^{p-1} \equiv 1 \pmod p \implies a \cdot a^{p-2} \equiv 1 \pmod p$, da cui:

     $$a^{-1} \equiv a^{p-2} \pmod p$$

     *(Utile soprattutto per piccoli primi $p$, o via `SQUARE-AND-MULTIPLY` quando si dispone già dell'esponenziazione modulare.)*

> [!example] Esempio A.1.5 (Calcolo rapido di inversi modulari a mano)
> - **Metodo 1 – Formula $(1 + km)/a$:** Calcoliamo $7^{-1} \bmod 26$. Proviamo $k = 1, 2, 3, 4$:
>   - $k = 1 \to 27$, $k = 2 \to 53$, $k = 3 \to 79$ (non divisibili per $7$);
>   - $k = 4 \to 1 + 4 \times 26 = 105$, e $105 / 7 = \mathbf{15}$. Dunque $7^{-1} \bmod 26 = 15$.
> - **Metodo 2 – Rappresentante negativo:** Calcoliamo $23^{-1} \bmod 26$. Poiché $23 \equiv -3 \pmod{26}$ e $3^{-1} \bmod 26 = (1 + 26)/3 = 9$, otteniamo:
>   $$23^{-1} \equiv (-3)^{-1} \equiv -9 \equiv 26 - 9 = \mathbf{17} \pmod{26}$$
>   *(Verifica: $23 \times 17 = 391 = 15 \times 26 + 1 \equiv 1 \pmod{26}$.)*
> - **Metodo 3 – Scomposizione in fattori:** Calcoliamo $6^{-1} \bmod 29$ scrivendo $6 = 2 \times 3$:
>   - $2^{-1} \bmod 29 = (1 + 29)/2 = 15$ e $3^{-1} \bmod 29 = (1 + 29)/3 = 10$;
>   - $6^{-1} \equiv 15 \times 10 = 150 \equiv \mathbf{5} \pmod{29}$ *(poiché $6 \times 5 = 30 \equiv 1 \pmod{29}$)*.
> - **Metodo 4 – Piccolo Teorema di Fermat:** Calcoliamo $3^{-1} \bmod 7$. Poiché $7$ è primo:
>   $$3^{-1} \equiv 3^{7-2} = 3^5 \equiv (3^2)^2 \cdot 3 \equiv 2^2 \cdot 3 = 12 \equiv \mathbf{5} \pmod 7$$
## A.2 Gruppi

### 1. Definizione di Gruppo, Gruppo Abeliano e Notazioni

- **Definizione A.2.1 (Gruppo e Gruppo Abeliano):** Un **gruppo** $(G, \cdot)$ è un insieme $G$ dotato di un'operazione binaria $\cdot$ (ovvero una funzione $\cdot : G \times G \to G$) che soddisfa quattro proprietà (vale anche per l'addizione):
    
      
    1. **Chiusura:** Per ogni $a, b \in G$, si ha $a \cdot b \in G$.
        
          
        
    2. **Associatività (_Associative law_):** Per ogni $a, b, c \in G$, vale $(a \cdot b) \cdot c = a \cdot (b \cdot c)$.
        
          
        
    3. **Elemento neutro (_Identity element_):** Esiste un elemento $e \in G$, chiamato **identity** (identità), tale che $e \cdot a = a \cdot e = a$ per ogni $a \in G$.
        
          
        
    4. **Elemento inverso (_Inverses_):** Per ogni $a \in G$, esiste un elemento $a^{-1} \in G$, chiamato l'**inverse** (inverso) di $a$, tale che $a \cdot a^{-1} = a^{-1} \cdot a = e$. Se inoltre l'operazione è commutativa ($a \cdot b = b \cdot a$ per ogni $a, b \in G$), il gruppo si dice **abeliano** (_abelian_, o **commutativo**, _commutative_).
        
          
        
- **Notazione Moltiplicativa vs Notazione Additiva:**
    
      
    - **Multiplicative group $(G, \cdot)$:** Quando l'operazione di gruppo è scritta in notazione moltiplicativa $(G, \cdot)$, l'elemento _identity_ è denotato con $1$, l'_inverse_ di $a$ è denotato con $a^{-1}$, e l'applicazione ripetuta dell'operazione su $a$ per $n$ volte è l'**exponentiation** (esponenziazione) $a^n$ (con $a^0 = 1$ e $a^{-n} = (a^{-1})^n$).
        
          
        
    - **Additive group $(G, +)$:** Quando il gruppo è scritto in notazione additiva $(G, +)$, l'_identity_ è denotata con $0$ (o con $\mathcal{O}$, il _point at infinity_, sulle curve ellittiche), l'_inverse_ di $a$ è denotato con $-a$, e l'operazione ripetuta $n$ volte è scritta come multiplo scalare $n a$. In notazione additiva, il _Discrete Logarithm problem_ $\alpha^a = \beta$ diventa trovare l'intero $a$ tale che $a \alpha = \beta$.
        
          
        
- **Finite Group e Order of a Group:** Se l'insieme $G$ è finito, il gruppo $(G, \cdot)$ è detto un **finite group** (gruppo finito). L'**order** (ordine) di un gruppo finito $G$, denotato con $\vert{}G\vert{}$, è il numero di elementi contenuti in $G$.
    
      
    

> [!example] Esempio A.2.2 (Gruppo Additivo e Gruppo Moltiplicativo)
> 
>   
> 
> - **Gruppo additivo $(\mathbb{Z}_{26}, +)$:** L'insieme $\{0, 1, \dots, 25\}$ con l'addizione modulo $26$ forma un gruppo abeliano finito di ordine $26$: l'elemento neutro è $0$ e l'inverso additivo di ogni $a \in \mathbb{Z}_{26}$ è $(-a) \bmod 26 = (26 - a) \bmod 26$ (usato nel _Shift Cipher_ per decifrare tramite $d_K(y) = (y - K) \bmod 26$).
>     
>       
>     
> - **Gruppo moltiplicativo $(\mathbb{Z}_{26}^*, \cdot)$:** L'insieme degli elementi invertibili modulo $26$, ovvero $\{a \in \mathbb{Z}_{26} : \gcd(a, 26) = 1\} = \{1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25\}$, forma un gruppo abeliano di $12$ elementi rispetto alla moltiplicazione modulo $26$, con elemento neutro $1$ (ad esempio, l'inverso di $7$ è $7^{-1} \bmod 26 = 15$, poiché $7 \times 15 = 105 = 4 \times 26 + 1 \equiv 1 \pmod{26}$).
>     
>       
>     

### 2. Subgroups (Sottogruppi) e Lagrange's Theorem

> [!abstract] Definizione di Subgroup
>  Sia $(G, \cdot)$ un gruppo. Un sottoinsieme non vuoto $H \subseteq G$ è chiamato un **subgroup** (sottogruppo) di $G$ se $(H, \cdot)$ è esso stesso un gruppo rispetto all'operazione $\cdot$ ristretta a $H$ (ovvero $1 \in H$, e per ogni $a, b \in H$ si ha $a \cdot b \in H$ e $a^{-1} \in H$).
> 
>   

> [!important] Theorem (Lagrange's Theorem)
>  Se $(G, \cdot)$ è un **finite group** e $H$ è un **subgroup** di $G$, allora l'ordine di $H$ divide l'ordine di $G$ (ovvero $\vert{}G\vert{} \equiv 0 \pmod{\vert{}H\vert{}}$).
> 
>   

### 3. Order of an Element, Subgroup Generated by $\alpha$ ($\langle \alpha \rangle$) e Cyclic Groups

> [!abstract] Definizione di Order di un Elemento, $\langle \alpha \rangle$, Cyclic Group e Primitive Element
>  Sia $(G, \cdot)$ un **finite multiplicative group** con identità $1$, e sia $\alpha \in G$:
> 
>   
> 
> 1. **Order of an element (Ordine di un elemento):** L'**order** di $\alpha$ è definito come il più piccolo intero positivo $n$ tale che:
>     
>       
>     
>     $$\alpha^n = 1$$
>     
> 2. **Subgroup generated by $\alpha$ (Sottogruppo generato da $\alpha$):** Per un elemento $\alpha \in G$ avente ordine $n$, l'insieme delle sue potenze:
>     
>       
>     
>     $$\langle \alpha \rangle = \{\alpha^i : 0 \le i \le n - 1\}$$
>     
>     è un **subgroup** di $G$ avente ordine $\vert{}\langle \alpha \rangle\vert{} = n$. Esso è chiamato il **subgroup generated by** $\alpha$.
>     
>       
>     
> 3. **Cyclic Group (Gruppo ciclico):** Un gruppo $G$ si dice **cyclic** (ciclico) se esiste un elemento $\alpha \in G$ tale che $\langle \alpha \rangle = G$ (il che equivale a dire che $\alpha$ ha ordine $n = \vert{}G\vert{}$).
>     
>       
>     
> 4. **Generator / Primitive Element (Generatore / Elemento primitivo):** Se $\langle \alpha \rangle = G$, l'elemento $\alpha$ è chiamato un **generator** (generatore) di $G$, oppure un **primitive element** (elemento primitivo) di $G$.
>     
>       
>     

- **Unicità del Logaritmo Discreto in $\langle \alpha \rangle$:** Anche se l'intero gruppo $G$ non fosse ciclico, per qualsiasi elemento $\alpha \in G$ di ordine $n$, il sottogruppo $\langle \alpha \rangle$ è sempre un **cyclic group** di ordine $n$ (avente $\alpha$ come generatore), e i suoi $n$ elementi $\alpha^0, \alpha^1, \dots, \alpha^{n-1}$ sono tutti distinti. Pertanto, per ogni $\beta \in \langle \alpha \rangle$, esiste un **unico** intero $a$ con $0 \le a \le n - 1$ tale che $\alpha^a = \beta$ (definito nella Sezione 7.1 come il **discrete logarithm** $a = \log_\alpha \beta$).
    
      
    

### 4. Proprietà Algebriche dell'Ordine e dei Gruppi Ciclici

Dal **Lagrange's Theorem** e dalla definizione di ordine di un elemento discendono le seguenti proprietà:

  

1. **L'ordine di un elemento divide l'ordine del gruppo:** Poiché $\vert{}\langle \alpha \rangle\vert{} = n$ e $\langle \alpha \rangle$ è un sottogruppo di $G$, per il _Lagrange's Theorem_ l'ordine $n$ di $\alpha$ divide sempre $\vert{}G\vert{}$. Di conseguenza, per ogni $\alpha \in G$ vale:
    
      
    
    $$\alpha^{\vert{}G\vert{}} = 1$$
    
2. **Aritmetica sugli esponenti (modulo l'ordine $n$ di $\alpha$):** Se $\alpha \in G$ ha ordine $n$, allora per qualsiasi coppia di interi $i, j \in \mathbb{Z}$:
    
      
    
    $$\alpha^i = \alpha^j \iff i \equiv j \pmod n$$
    
    In particolare, $\alpha^i = 1 \iff i \equiv 0 \pmod n$ (quando la base è un elemento $\alpha$ di ordine $n$, tutti i calcoli sugli esponenti vanno ridotti modulo $n$).
    
      
    
3. **Ordine di una potenza $\alpha^k$:** Se $\alpha \in G$ ha ordine $n$ e $k$ è un intero positivo, allora l'elemento $\alpha^k$ ha ordine uguale a:
    
      
    
    $$\frac{n}{\gcd(n, k)}$$
    
4. **Numero di generatori e costruzione di sottogruppi di ordine $q$:**
    
      
    - **Caratterizzazione dei generatori:** $\alpha^k$ ha ordine $n$ (cioè genera tutto $\langle \alpha \rangle$) se e solo se $\gcd(n, k) = 1$. Pertanto, un gruppo ciclico di ordine $n$ possiede esattamente $\phi(n)$ **generatori** (dove $\phi$ è la _Euler phi-function_).
        
          
        
    - **Costruzione di un elemento di ordine $q$:** Se $q$ è un divisore di $n$ (ovvero $n \equiv 0 \pmod q$), ponendo $k = n/q$, l'elemento:
        
          
        
        $$\gamma = \alpha^{n/q}$$
        
        ha ordine esattamente uguale a $\frac{n}{\gcd(n, n/q)} = \frac{n}{n/q} = q$. Di conseguenza, $\langle \alpha^{n/q} \rangle$ è l'unico sottogruppo ciclico di $\langle \alpha \rangle$ avente ordine $q$.
        


5. **Test di primitività (criterio sui fattori primi dell'ordine):** Sia $(G, \cdot)$ un gruppo ciclico finito di ordine $n$ (in particolare $G = \mathbb{Z}_p^*$ con $p$ primo e $n = p - 1$). Un elemento $\alpha \in G$ è un **elemento primitivo** (cioè ha ordine esattamente $n$) **se e solo se** per ogni fattore primo $q$ che divide $n$ vale:

   $$\alpha^{n/q} \neq 1 \qquad (\text{in } \mathbb{Z}_p^*:\; \alpha^{(p-1)/q} \not\equiv 1 \pmod p)$$

   *(Dimostrazione rapida: per la Proprietà 1, l'ordine $d$ di $\alpha$ divide $n$. Se $d < n$, allora $d$ è un divisore proprio di $n$, quindi esiste almeno un fattore primo $q \mid n$ tale che $d \mid (n/q)$, da cui $\alpha^{n/q} = 1$ per la Proprietà 2. Viceversa, se $\alpha^{n/q} \neq 1$ per ogni primo $q \mid n$, nessun divisore proprio di $n$ può essere l'ordine di $\alpha$, per cui $d = n$.)*
        

## A.3 Anelli, Classi di Resto e Omomorfismi

_(Sintesi integrata da Stinson, Appendice A.3, e Lidl & Niederreiter, Cap. 1, §2)_

  

### 1. Definizioni Fondamentali sugli Anelli e Gruppo delle Unità

- **Definizione A.3.1 (Anello - Ring):** Un anello $R = (X, +, \cdot)$ è un insieme $X$ dotato di due operazioni binarie, addizione ($+$) e moltiplicazione ($\cdot$), tali che:
    
      
    1. $(X, +)$ è un **gruppo abeliano** (chiusura, associatività, elemento neutro $0$, inverso additivo $-a$ e commutatività $a+b = b+a$).
        
          
        
    2. La moltiplicazione $\cdot$ è chiusa e **associativa**: $(a \cdot b) \cdot c = a \cdot (b \cdot c)$ per ogni $a,b,c \in X$.
        
          
        
    3. Valgono le **leggi distributive** (_distributive laws_) del prodotto rispetto alla somma: $a \cdot (b + c) = a \cdot b + a \cdot c$ e $(a + b) \cdot c = a \cdot c + b \cdot c$ per ogni $a, b, c \in X$.
        
          
        
- **Definizione A.3.2 (Tipi speciali di Anelli e Unità):**
    
      
    - **Anello Commutativo (_Commutative Ring_):** Un anello in cui anche la moltiplicazione è commutativa ($a \cdot b = b \cdot a$ per tutti gli $a, b \in R$).
        
          
        
    - **Anello con Identità (o Unitario):** Un anello che possiede un elemento neutro moltiplicativo $1 \neq 0$ tale che $1 \cdot a = a \cdot 1 = a$ per tutti gli $a \in R$.
        
          
        
    - **Unità (_Unit_):** Un elemento $a \in R$ è chiamato una **unit** (unità) se possiede un **multiplicative inverse** (inverso moltiplicativo) $a^{-1} \in R$ tale che $a \cdot a^{-1} = a^{-1} \cdot a = 1$.
        
          
        
- **Il Gruppo Moltiplicativo delle Unità ($R^*$ e $\mathbb{Z}_n^*$):**
    
      
    - L'insieme di tutte le _units_ in un _commutative ring_ $R$ forma un **multiplicative group** rispetto all'operazione di moltiplicazione $\cdot$, indicato con $R^*$.
        
          
        
    - **Caso di $\mathbb{Z}_n$:** L'insieme $\mathbb{Z}_n = \{0, 1, \dots, n - 1\}$ con addizione e moltiplicazione modulo $n$ è un _commutative ring_, in cui un elemento $a \in \mathbb{Z}_n$ è una _unit_ se e solo se $\gcd(a, n) = 1$.
        
          
        
    - Pertanto, il gruppo moltiplicativo delle unità di $\mathbb{Z}_n$ è:
        
          
        
        $$\mathbb{Z}_n^* = \{a \in \mathbb{Z}_n : \gcd(a, n) = 1\}$$
        
        che è un _finite multiplicative group_ di ordine $\vert{}\mathbb{Z}_n^*\vert{} = \phi(n)$ (da cui l'**Euler's Theorem**: $a^{\phi(n)} \equiv 1 \pmod n$ per ogni $a \in \mathbb{Z}_n^*$).
        

> [!abstract] Funzione Totiente di Eulero ($\phi(n)$) e confronto $n$ primo vs composto
> La **Euler phi-function** (o funzione totiente) $\phi(n)$ conta quanti interi in $\{1, 2, \dots, n - 1\}$ sono coprimi con $n$, cioè il numero di elementi invertibili in $\mathbb{Z}_n$:
>
> $$\phi(n) = |\mathbb{Z}_n^*| = |\{a \in \mathbb{Z}_n : \gcd(a, n) = 1\}|$$
>
> - **Se $n = p$ è primo:** ogni intero da $1$ a $p - 1$ è coprimo con $p$ (si esclude solo lo $0$), quindi $\mathbb{Z}_p^* = \{1, 2, \dots, p - 1\}$ e $\phi(p) = p - 1$.
> - **Se $n$ è composto:** oltre allo $0$, si escludono anche tutti gli elementi con $\gcd(a, n) > 1$, quindi $\phi(n) < n - 1$ (es. per $n = 4$ si escludono $0$ e $2$, per cui $\mathbb{Z}_4^* = \{1, 3\}$ e $\phi(4) = 2$).
> - **Formule rapide di calcolo:**
>   - **$n = p$ primo:** $\phi(p) = p - 1$
>   - **$n = p^k$ potenza di primo:** $\phi(p^k) = p^{k-1}(p - 1)$
>   - **$n = pq$ con $p, q$ primi distinti:** $\phi(pq) = (p - 1)(q - 1)$
>   - **Caso generale ($n = \prod p_i^{e_i}$):** $\phi(n) = \prod p_i^{e_i - 1}(p_i - 1)$

> [!example] Esempio A.3.3 (Anelli Commutativi e Non Commutativi in Crittografia)
> 
>   
> 
> - **Anello commutativo con identità:** $(\mathbb{Z}_{26}, +, \cdot)$ è un anello commutativo con identità $1$.
>     
>       
>     
> - **Anello NON commutativo con identità:** L'insieme delle matrici quadrate $2 \times 2$ a coefficienti in $\mathbb{Z}_{26}$ (alla base dell'_Hill Cipher_) forma un anello con identità $I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$, ma la moltiplicazione righe per colonne tra matrici non è commutativa ($AB \neq BA$).
>     
>       
>     

### 2. Sottoanelli, Ideali e Anelli delle Classi di Resto (Anelli Quoziente)

- **Definizione A.3.3 (Sottoanello - Subring):** Un sottoinsieme non vuoto $S \subseteq R$ è un **sottoanello** di $R$ se è chiuso rispetto alla sottrazione e alla moltiplicazione ($a - b \in S$ e $a \cdot b \in S$ per ogni $a,b \in S$).
    
      
    
- **Definizione A.3.4 (Ideale - Ideal):** Un sottoinsieme non vuoto $J \subseteq R$ è un **ideale** di $R$ se è un sottoanello e "assorbe" la moltiplicazione per qualsiasi elemento dell'anello esterno $R$: per ogni $a \in J$ e per ogni $r \in R$, si ha $ar \in J$ e $ra \in J$.
    
      
    
- **Definizione A.3.5 (Ideale Principale):** Un ideale $J$ di un anello commutativo con identità $R$ è detto **principale** se esiste un elemento $a \in R$ tale che $J$ coincida con l'insieme di tutti i multipli di $a$:
    
      
    
    $$J = (a) = \langle a \rangle = \{r \cdot a : r \in R\}$$
    
    - _Esempio 1 (Negli interi $\mathbb{Z}$):_ Fissato $n = 5$, l'ideale principale dei multipli di $5$ è $5\mathbb{Z} = (5) = \{\dots, -10, -5, 0, 5, 10, \dots\}$. (Nota che qualsiasi numero intero $r \in \mathbb{Z}$ moltiplicato per un multiplo di $5$ dà ancora un multiplo di $5$).
        
          
        
    - _Esempio 2 (Nei polinomi $\mathbb{Z}_2[x]$):_ L'ideale principale generato da $f(x) = x^2 + x + 1$ è l'insieme $(x^2 + x + 1) = \{g(x)(x^2 + x + 1) : g(x) \in \mathbb{Z}_2[x]\}$ di tutti i polinomi divisibili esattamente per $x^2 + x + 1$.
        
          
        
- **Definizione A.3.6 (Classi di Resto - Residue Classes):** Sia $J$ un ideale di $R$. Due elementi $a, b \in R$ sono congrui modulo $J$, scritto $a \equiv b \pmod J$, se la loro differenza appartiene all'ideale ($a - b \in J$). La **classe di resto** di $a$ modulo $J$ è l'insieme:
    
      
    
    $$a + J = [a]_J = [a] = \{a + c : c \in J\}$$
    
- **Teorema A.3.7 (Anello Quoziente):** L'insieme di tutte le classi di resto distinte $R/J$ forma un anello (chiamato **anello delle classi di resto** o **anello quoziente**) rispetto alle operazioni:
    
      
    
    $$[a] + [b] = (a + J) + (b + J) = (a + b) + J = [a + b]$$
    
    $$[a] \cdot [b] = (a + J) \cdot (b + J) = (a \cdot b) + J = [a \cdot b]$$
    
    L'elemento neutro additivo (lo zero di $R/J$) è l'ideale stesso $[0] = 0 + J = J$ (tutti i multipli che stanno in $J$ vengono "schiacciati a zero" nella classe $[0]$).
    
      
    

> [!example] Esempio A.3.8 (Costruzione esplicita delle Classi di Resto in $\mathbb{Z}/(5) = \mathbb{Z}_5$)
>  Prendiamo l'anello $R = \mathbb{Z}$ e l'ideale principale $J = (5) = 5\mathbb{Z}$. Tutto l'insieme infinito $\mathbb{Z}$ si suddivide esattamente in $5$ classi di resto ("scatole") disgiunte, a seconda del resto della divisione per $5$:
> 
>   
> 
> - $[0] = 0 + (5) = \{\dots, -10, -5, \mathbf{0}, 5, 10, 15, \dots\}$ _(lo zero dell'anello quoziente, che coincide con l'ideale $(5)$)_
>     
>       
>     
> - $[1] = 1 + (5) = \{\dots, -9, -4, \mathbf{1}, 6, 11, 16, \dots\}$
>     
>       
>     
> - $[2] = 2 + (5) = \{\dots, -8, -3, \mathbf{2}, 7, 12, 17, \dots\}$
>     
>       
>     
> - $[3] = 3 + (5) = \{\dots, -7, -2, \mathbf{3}, 8, 13, 18, \dots\}$
>     
>       
>     
> - $[4] = 4 + (5) = \{\dots, -6, -1, \mathbf{4}, 9, 14, 19, \dots\}$
>     
>       
>     
> 
> In $\mathbb{Z}/(5) = \mathbb{Z}_5$, sommare $[3] + [4]$ equivale a prendere $[3 + 4] = [7] = [2 + 5] = [2]$.
> 
>   

### 3. Omomorfismi, Isomorfismi e Induzione di Struttura

- **Definizione A.3.8 (Omomorfismo di Anelli):** Una funzione $\phi : R_1 \to R_2$ tra due anelli è un **omomorfismo** se preserva le operazioni di somma e prodotto per ogni $a, b \in R_1$:
    
      
    
    $$\phi(a + b) = \phi(a) + \phi(b) \qquad \text{e} \qquad \phi(a \cdot b) = \phi(a) \cdot \phi(b)$$
    
- **Definizione A.3.9 (Nucleo / Kernel):** Il **Kernel** di un omomorfismo $\phi : R_1 \to R_2$ è il sottoinsieme degli elementi di $R_1$ che vengono mappati nello zero di $R_2$:
    
      
    
    $$\ker(\phi) = \{a \in R_1 : \phi(a) = 0_{R_2}\}$$
    
    _Proprietà fondamentale:_ Il $\ker(\phi)$ è sempre un **ideale** di $R_1$, e $\phi$ è iniettivo se e solo se $\ker(\phi) = \{0_{R_1}\}$.
    
      
    
- **Definizione A.3.10 (Isomorfismo):** Un omomorfismo biunivoco (iniettivo e suriettivo) si chiama **isomorfismo** ($R_1 \cong R_2$), a indicare che i due anelli hanno esattamente la stessa struttura algebrica (cambiano solo i nomi degli elementi).
    
      
    
- **Teorema A.3.11 (Teorema Fondamentale dell'Omomorfismo):** Se $\phi : R_1 \to R_2$ è un omomorfismo di anelli, allora l'anello quoziente delle classi di resto $R_1 / \ker(\phi)$ è isomorfo all'immagine $\text{Im}(\phi) = \phi(R_1)$:
    
      
    
    $$R_1 / \ker(\phi) \cong \phi(R_1)$$
    

> [!example] Esempio A.3.12 (Omomorfismo di riduzione e Kernel su interi e polinomi)
> 
>   
> 
> 1. **Sugli interi:** Sia $\phi : \mathbb{Z} \to \mathbb{Z}_5$ la funzione $\phi(a) = a \bmod 5$. È un omomorfismo suriettivo perché $(a+b)\bmod 5 = (a\bmod 5 + b\bmod 5)\bmod 5$ e $(ab)\bmod 5 = ((a\bmod 5)(b\bmod 5))\bmod 5$. Il suo Kernel è l'insieme degli interi che hanno resto $0$ modulo $5$, cioè l'ideale principale $\ker(\phi) = 5\mathbb{Z} = (5)$. Per il Teorema A.3.11 otteniamo subito $\mathbb{Z}/(5) \cong \mathbb{Z}_5$ (dove ogni classe di resto $[a] \in \mathbb{Z}/(5)$ corrisponde al resto $a \in \mathbb{Z}_5$).
>     
>       
>     
> 2. **Sui polinomi (Valutazione in un punto):** Sia $\phi : \mathbb{Z}_2[x] \to \mathbb{Z}_2$ la mappa che valuta ogni polinomio in $x = 1$, cioè $\phi(g(x)) = g(1) \bmod 2$. È un omomorfismo di anelli il cui Kernel $\ker(\phi) = \{g(x) \in \mathbb{Z}_2[x] : g(1) = 0\}$ coincide con l'ideale principale $(x + 1)$ di tutti i polinomi divisibili per $x + 1$ (cioè tutti i polinomi con un numero pari di termini non nulli, come $x^2 + 1$ o $x^3 + x$).
>     
>       
>     
  

**Principio di Induzione della Struttura tramite Biiezione**
Sia $R$ un anello e sia $\varphi : R \to S$ una funzione biunivoca (iniettiva e suriettiva) da $R$ a un insieme $S$. Tramite $\varphi$ si definisce una struttura di anello su $S$ che rende $\varphi$ un isomorfismo:

  

- presi due elementi qualunque $s_1, s_2 \in S$, siano $r_1, r_2 \in R$ gli unici elementi tali che $\varphi(r_1) = s_1$ e $\varphi(r_2) = s_2$;
    
- si definiscono la somma e il prodotto su $S$ ponendo:
    

$$s_1 + s_2 = \varphi(r_1 + r_2) \qquad \text{e} \qquad s_1 s_2 = \varphi(r_1 r_2)$$

Dotato di queste due operazioni (dette _struttura di anello indotta da $\varphi$_), l'insieme $S$ diventa automaticamente un anello isomorfo a $R$.

  

L'unica cosa a cui fare attenzione leggendo le formule è il ruolo dei due lati dell'uguale: a sinistra ($s_1 + s_2$ e $s_1 s_2$) stai **definendo** le operazioni dentro $S$, mentre dentro le parentesi a destra ($r_1 + r_2$ e $r_1 r_2$) stai **eseguendo** le operazioni che già esistono in $R$.

  

### Applicazione diretta sull'Example 1.42 ($\mathbb{Z}/(5) \cong \mathbb{F}_5$)

- **Anello di partenza:** $R = \mathbb{Z}/(5) = \{[0], [1], [2], [3], [4]\}$.
    
- **Insieme di arrivo:** $S = \mathbb{F}_5 = \{0, 1, 2, 3, 4\}$.
    
- **Biiezione $\varphi : \mathbb{Z}/(5) \to \mathbb{F}_5$:** $\varphi([0]) = 0$, $\varphi([1]) = 1$, $\varphi([2]) = 2$, $\varphi([3]) = 3$, $\varphi([4]) = 4$.
    
- **Calcolo di somma e prodotto in $\mathbb{F}_5$:** prendendo ad esempio $s_1 = 3$ e $s_2 = 4$, gli unici elementi corrispondenti in $\mathbb{Z}/(5)$ sono $r_1 = [3]$ e $r_2 = [4]$, quindi:
    
    - **Somma:** $3 + 4 = \varphi([3] + [4]) = \varphi([7]) = \varphi([2]) = 2$
        
    - **Prodotto:** $3 \cdot 4 = \varphi([3][4]) = \varphi([12]) = \varphi([2]) = 2$
        

Ripetendo questo calcolo per tutte le coppie ottieni esattamente le tabelle di somma e moltiplicazione di $\mathbb{F}_5$ dell'Example 1.42.

### 4. The Chinese Remainder Theorem (Il Teorema Cinese del Resto)

Il **Chinese remainder theorem** (Teorema Cinese del Resto) afferma che un sistema di congruenze rispetto a moduli a due a due coprimi ammette un'unica soluzione modulo il prodotto dei moduli.

  

- **La Mappa $\chi$ e la Costruzione dell'Inversa $\chi^{-1}$:** Siano $m_1, \dots, m_r$ interi positivi **pairwise relatively prime** (a due a due relativamente primi, ovvero $\gcd(m_i, m_j) = 1$ per ogni $i \neq j$), e sia:
    
      
    
    $$M = m_1 \times m_2 \times \dots \times m_r = \prod_{i=1}^r m_i$$
    
    Si definisce la funzione (che è un isomorfismo di anelli):
    
      
    
    $$\chi : \mathbb{Z}_M \to \mathbb{Z}_{m_1} \times \dots \times \mathbb{Z}_{m_r}$$
    
    data da $\chi(x) = (x \bmod m_1, \dots, x \bmod m_r)$. Risolvere il sistema di congruenze $x \equiv a_i \pmod{m_i}$ equivale a invertire la mappa $\chi$, calcolando $x = \chi^{-1}(a_1, \dots, a_r)$.
    
      
    

> [!important] Theorem A.3.20 (Chinese remainder theorem)
>  Supponiamo che $m_1, \dots, m_r$ siano interi positivi **pairwise relatively prime** (a due a due relativamente primi), e supponiamo che $a_1, \dots, a_r$ siano interi. Allora il sistema di $r$ congruenze:
> 
>   
> 
> $$\begin{aligned} x &\equiv a_1 \pmod{m_1} \\ x &\equiv a_2 \pmod{m_2} \\ &\;\;\vdots \\ x &\equiv a_r \pmod{m_r} \end{aligned}$$
> 
> ha una **unique solution** (soluzione unica) modulo $M = m_1 \times \dots \times m_r$, che è data da:
> 
>   
> 
> $$x = \chi^{-1}(a_1, \dots, a_r)$$

- **Formula Esplicita di Risoluzione (Algoritmo per calcolare $\chi^{-1}$):** Per calcolare esplicitamente l'unica soluzione $x = \chi^{-1}(a_1, \dots, a_r) \in \mathbb{Z}_M$ si procede nei seguenti passi:
    
      
    1. Per ciascun $i = 1, \dots, r$, si calcola:
        
          
        
        $$M_i = \frac{M}{m_i}$$
        
    2. Poiché $\gcd(M_i, m_i) = 1$, l'intero $M_i$ possiede un **multiplicative inverse** modulo $m_i$ (calcolabile in modo efficiente tramite l'`EXTENDED EUCLIDEAN ALGORITHM`). Si calcola quindi per ciascun $i = 1, \dots, r$:
        
          
        
        $$y_i = M_i^{-1} \bmod m_i$$
        
    3. La soluzione unica modulo $M$ è data dalla combinazione lineare:
        
          
        
        $$x = \chi^{-1}(a_1, \dots, a_r) = \left( \sum_{i=1}^r a_i M_i y_i \right) \bmod M$$
        

> [!example] Example A.3.18 & Example A.3.21 (Applicazione del Chinese Remainder Theorem)
> 
>   
> 
> - **Costruzione della formula generale (Example A.3.18):** Consideriamo i moduli $m_1 = 7$, $m_2 = 11$ e $m_3 = 13$ (che sono primi distinti e quindi a due a due coprimi). Il modulo totale è:
>     
>       
>     
>     $$M = 7 \times 11 \times 13 = 1001$$
>     
>     Calcoliamo i parametri $M_i = M / m_i$, gli inversi $y_i = M_i^{-1} \bmod m_i$ e i moltiplicatori $M_i y_i$:
>     
>       
>     
>     - **Per $i = 1$ ($m_1 = 7$):**
>         
>           
>         
>         $$M_1 = \frac{1001}{7} = 143 \implies y_1 = 143^{-1} \bmod 7 = 3^{-1} \bmod 7 = 5 \implies M_1 y_1 = 143 \times 5 = \mathbf{715}$$
>         
>           
>         
>     - **Per $i = 2$ ($m_2 = 11$):**
>         
>           
>         
>         $$M_2 = \frac{1001}{11} = 91 \implies y_2 = 91^{-1} \bmod 11 = 3^{-1} \bmod 11 = 4 \implies M_2 y_2 = 91 \times 4 = \mathbf{364}$$
>         
>           
>         
>     - **Per $i = 3$ ($m_3 = 13$):**
>         
>           
>         
>         $$M_3 = \frac{1001}{13} = 77 \implies y_3 = 77^{-1} \bmod 13 = 12^{-1} \bmod 13 = 12 \implies M_3 y_3 = 77 \times 12 = \mathbf{924}$$
>         
>           
>         
>     
>     Pertanto, per qualsiasi tripla $(a_1, a_2, a_3)$, la formula risolutiva modulo $1001$ è:
>     
>       
>     
>     $$x = \chi^{-1}(a_1, a_2, a_3) = (715 a_1 + 364 a_2 + 924 a_3) \bmod 1001$$
>     
> - **Risoluzione del sistema specifico (Example A.3.21):** Utilizzando la formula appena sviluppata, il sistema di congruenze:
>     
>       
>     
>     $$\begin{aligned} x &\equiv 3 \pmod 7 \\ x &\equiv 6 \pmod{11} \\ x &\equiv 5 \pmod{13} \end{aligned}$$
>     
>     (in cui $a_1 = 3$, $a_2 = 6$, $a_3 = 5$) ha l'unica soluzione modulo $M = 1001$ data da:
>     
>       
>     
>     $$\begin{aligned} x &\equiv 715 \times 3 + 364 \times 6 + 924 \times 5 \pmod{1001} \\ &\equiv 8949 \pmod{1001} \\ &\equiv 941 \pmod{1001} \end{aligned}$$
>     

## A.4 Campi (Fields) e Polinomi su Campi

_(Sintesi integrata da Stinson, Appendice A.4, e Lidl & Niederreiter, Cap. 1, §3 e §4)_

  

### 1. Definizione di Campo, Gruppo Moltiplicativo $F^*$ e Campi Finiti $\mathbb{Z}_n$

- **Definizione A.4.1 (Campo e Campo Finito):** Un anello $R = (X, \cdot, +)$ è un **field** (campo) se è un anello commutativo con identità ($1 \neq 0$) in cui **ogni elemento diverso da zero è una unit** (ovvero ogni elemento $a \neq 0$ possiede un inverso moltiplicativo $a^{-1}$, per cui $R \setminus \{0\}$ forma un gruppo abeliano rispetto alla moltiplicazione). Un campo contenente un numero finito di elementi è chiamato un **finite field** (campo finito).
    
      
    
- **Il Multiplicative Group di un Campo ($F^*$ e $\mathbb{Z}_p^*$):**
    
      
    - In qualsiasi _field_ $F$, escludendo lo $0$ si ottiene l'insieme degli elementi non nulli $F^* = F \setminus \{0\}$. Poiché ogni elemento non nullo di un campo è una _unit_, $(F^*, \cdot)$ è sempre un **abelian multiplicative group**, chiamato il **multiplicative group** del campo $F$. Se $F$ è un _finite field_ di ordine $q$, allora $|F^*| = q - 1$.
        
          
        
    - Quando $p$ è primo, $\mathbb{Z}_p = \{0, 1, \dots, p - 1\}$ è un _finite field_ di ordine $p$ (spesso denotato con $\mathbb{F}_p$), e il suo _multiplicative group_ è:
        
          
        
        $$\mathbb{Z}_p^* = \{1, 2, \dots, p - 1\}$$
        
        avente ordine $|\mathbb{Z}_p^*| = \phi(p) = p - 1$, da cui discende il **Fermat's Theorem**: $\alpha^{p-1} \equiv 1 \pmod p$ per ogni $\alpha \in \mathbb{Z}_p^*$.
        
          
        
- **Definizione (Dominio di Integrità — _Integral Domain_, Definition 1.29(iii) L&N):** Un anello $R$ è chiamato **dominio di integrità** (_integral domain_) se è un anello commutativo con identità $e \neq 0$ (ovvero $1 \neq 0$) in cui, per ogni $a, b \in R$:

  $$ab = 0 \implies a = 0 \text{ oppure } b = 0$$

  In modo equivalente, è un anello commutativo con identità $e \neq 0$ privo di **divisori dello zero**. Se $R$ possiede un numero finito di elementi, viene chiamato **dominio di integrità finito** (_finite integral domain_).

  - _Osservazione (L&N, Cap. 1, §2):_ Ogni **campo** è in particolare un dominio di integrità: se $ab = 0$ con $a \neq 0$, moltiplicando entrambi i membri per l'inverso $a^{-1}$ si ottiene $b = eb = (a^{-1}a)b = a^{-1}(ab) = a^{-1} \cdot 0 = 0$. Il viceversa non vale in generale per anelli infiniti mentre vale sempre nel caso finito.

- **Teorema 1.31 L&N (Ogni dominio di integrità finito è un campo):** Ogni **dominio di integrità finito** (_finite integral domain_) è un **campo** (_field_).

  - **Dimostrazione:** Siano $a_1, a_2, \dots, a_n$ tutti gli elementi del dominio di integrità finito $R$, e sia $e \neq 0$ la sua identità moltiplicativa. Fissato un qualunque elemento non nullo $a \in R$ ($a \neq 0$), consideriamo gli $n$ prodotti:

    $$aa_1,\; aa_2,\; \dots,\; aa_n$$

    1. **I prodotti sono tutti distinti:** Se per due indici $i, j$ si avesse $aa_i = aa_j$, allora $a(a_i - a_j) = 0$. Poiché $R$ è un dominio di integrità e $a \neq 0$, ne segue necessariamente $a_i - a_j = 0$, cioè $a_i = a_j$ : quindi l'unico modo per avere lo stesso risultato è aver moltiplicato a per lo stesso identico elemento di prima (se moltiplicassimo a per due elementi diversi allora il risultato non può mai coincidere).
    2. **Esauriscono tutti gli elementi di $R$:** Poiché $R$ ha esattamente $n$ elementi e i prodotti $aa_1, aa_2, \dots, aa_n$ sono $n$ elementi distinti di $R$, ogni elemento di $R$ è della forma $aa_i$ per un opportuno indice $i$ con $1 \le i \le n$.
    3. **Esistenza dell'inverso moltiplicativo:** In particolare, anche l'identità $e \in R$ deve essere di questa forma: esiste quindi un indice $i$ ($1 \le i \le n$) tale che:

       $$aa_i = e$$

       Poiché $R$ è commutativo, vale anche $a_ia = e$, dunque $a_i$ è l'inverso moltiplicativo di $a$ ($a^{-1} = a_i$). Data l'arbitrarietà di $a \neq 0$, ogni elemento non nullo di $R$ possiede un inverso moltiplicativo, e pertanto $R$ è un campo. $\blacksquare$

- **Teorema (Theorem 1.38 L&N / Example A.4.2 Stinson):** L'anello delle classi di resto $\mathbb{Z}/(n)$ (isomorfo a $\mathbb{Z}_n$) è un campo finito **se e solo se** $n$ è un numero primo.

  - **Dimostrazione (collegata al Teorema 1.31):**
    1. **($\Leftarrow$ Se $n = p$ è primo, allora $\mathbb{Z}/(p)$ è un campo — Theorem 1.38 L&N):** L'anello delle classi di resto $\mathbb{Z}/(p)$ è un anello commutativo finito (di $p$ elementi) con identità $[1] \neq [0]$. Per il **Teorema 1.31**, è sufficiente dimostrare che $\mathbb{Z}/(p)$ è un **dominio di integrità**. Supponiamo che per due classi $[a], [b] \in \mathbb{Z}/(p)$ valga:

       $$[a][b] = [ab] = [0]$$

       Per definizione di classe di resto modulo l'ideale principale $(p)$, ciò accade se e solo se $ab = kp$ per qualche intero $k$, ovvero se e solo se $p$ divide $ab$. Poiché $p$ è un numero primo, $p$ divide il prodotto $ab$ se e solo se $p$ divide almeno uno dei due fattori ($p \mid a$ oppure $p \mid b$), il che equivale a $[a] = [0]$ oppure $[b] = [0]$. Dunque $\mathbb{Z}/(p)$ è un dominio di integrità finito, e per il **Teorema 1.31** è un campo finito.

    2. **($\Rightarrow$ Se $\mathbb{Z}/(n)$ è un campo, allora $n$ è primo):** Per contrapposizione, supponiamo che $n$ non sia primo. Se $n = 1$, in $\mathbb{Z}/(1)$ si ha $[1] = [0]$, quindi non è un campo. Se invece $n \ge 2$ è composto, esso ammette una fattorizzazione $n = n_1 n_2$ con $1 < n_1, n_2 < n$. In $\mathbb{Z}/(n)$ le classi $[n_1]$ e $[n_2]$ sono entrambe non nulle (poiché né $n_1$ né $n_2$ è multiplo di $n$), ma il loro prodotto è:

       $$[n_1][n_2] = [n_1 n_2] = [n] = [0]$$
       

       Pertanto $\mathbb{Z}/(n)$ possiede divisori dello zero e **non è un dominio di integrità**. Poiché ogni campo è in particolare un dominio di integrità, $\mathbb{Z}/(n)$ non può essere un campo. $\blacksquare$
          
        
- **Remark:** Il prodotto diretto tra due campi $A \times B$ non è mai un campo a causa della presenza dei divisori dello zero $(1,0)$ e $(0,1)$, per i quali $(1,0) \cdot (0,1) = (0,0)$.
    
      
    

### 2. Teoria dei Polinomi su un Campo $F[x]$ (da Lidl & Niederreiter, Cap. 1, §3)

Prima di costruire i campi finiti di ordine $p^k$, elenchiamo le definizioni e i teoremi fondamentali sull'anello dei polinomi $F[x]$ a coefficienti in un campo $F$ (come $\mathbb{Z}_p$):

  

- **Definizione (Grado e Polinomio Monico):** Dato un polinomio non nullo $f(x) = a_n x^n + a_{n-1}x^{n-1} + \dots + a_1 x + a_0 \in F[x]$ con $a_n \neq 0$, l'intero $n = \deg(f)$ è chiamato **grado** di $f(x)$, mentre $a_n$ è detto **coefficiente direttivo** (_leading coefficient_). Se $a_n = 1$, il polinomio $f(x)$ si dice **monico**. Per due polinomi non nulli $f, g \in F[x]$ vale sempre:
    
      
    
    $$\deg(f + g) \le \max(\deg(f), \deg(g)) \qquad \text{e} \qquad \deg(f \cdot g) = \deg(f) + \deg(g)$$
    
- **Teorema 1.48 L&N (Algoritmo di Divisione Euclidea per Polinomi):** Sia $g(x) \neq 0$ un polinomio in $F[x]$. Allora per ogni polinomio $f(x) \in F[x]$ esistono e sono **unici** due polinomi $q(x), r(x) \in F[x]$ (detti _quoziente_ e _resto_) tali che:
    
      
    
    $$f(x) = q(x)g(x) + r(x) \qquad \text{con } \deg(r) < \deg(g) \text{ oppure } r(x) = 0$$
    

> [!example] Esempio di Divisione Polinomiale in $\mathbb{Z}_2[x]$ Dividiamo $f(x) = x^4 + x^3 + x + 1$ per $g(x) = x^2 + x + 1$ nell'anello $\mathbb{Z}_2[x]$ (ricordando che in $\mathbb{Z}_2$ somma e sottrazione coincidono):
> 
>   
> 
> 1. Dividiamo i termini di grado massimo: $x^4 / x^2 = x^2$. Moltiplichiamo $x^2(x^2 + x + 1) = x^4 + x^3 + x^2$ e sommiamo a $f(x)$:
>     
>       
>     
>     $$(x^4 + x^3 + x + 1) + (x^4 + x^3 + x^2) = x^2 + x + 1$$
>     
> 2. Dividiamo ancora per $g(x)$: $(x^2 + x + 1) / (x^2 + x + 1) = 1$ con resto $0$! Quindi il quoziente è $q(x) = x^2 + 1$ e il resto è $r(x) = 0$ (ovvero $x^4 + x^3 + x + 1 = (x^2 + 1)(x^2 + x + 1) \in (x^2 + x + 1)$, per cui nella classe di resto modulo $(x^2+x+1)$ vale $[x^4 + x^3 + x + 1] = [0]$).
>     
>       
>     
> 
> Se invece dividiamo $h(x) = x^3 + x$ per $g(x) = x^2 + x + 1$:
> 
>   
> 
> - $x^3 + x = x(x^2 + x + 1) + (x^2) = (x + 1)(x^2 + x + 1) + (\mathbf{x + 1})$, quindi $q(x) = x + 1$ e resto $r(x) = x + 1$ (di grado $1 < 2$). Nelle classi di resto modulo l'ideale $(x^2 + x + 1)$ ciò equivale a scrivere **$[x^3 + x] = [x + 1]$**.
>     
>       
>     

- **Teorema 1.52 L&N ($F[x]$ è un Anello a Ideali Principali - PID):** Ogni ideale $J$ dell'anello dei polinomi $F[x]$ è **principale**, cioè $J = (g(x))$ per un opportuno polinomio generatore $g(x) \in F[x]$ (che è unico se scelto monico).
    
      
    
- **Definizione 1.54 e Teorema 1.55 L&N (Massimo Comune Divisore e Identità di Bézout per Polinomi):** Dati due polinomi non entrambi nulli $f(x), g(x) \in F[x]$, il loro **massimo comune divisore** $\gcd(f(x), g(x))$ è l'unico polinomio **monico** $d(x)$ di grado massimo che divide sia $f(x)$ che $g(x)$. Esso può essere calcolato tramite l'**Algoritmo Euclideo per Polinomi** (divisioni successive dei resti) ed è sempre esprimibile come combinazione lineare polinomiale (**Identità di Bézout**): esistono due polinomi $s(x), t(x) \in F[x]$ tali che:
    
      
    
    $$d(x) = \gcd(f(x), g(x)) = s(x)f(x) + t(x)g(x)$$
    
    Se $\gcd(f(x), g(x)) = 1$, i due polinomi si dicono **coprimi** (o relativamente primi).
    
      
    
- **Definizione 1.57 L&N (Polinomio Irriducibile):** Un polinomio $f(x) \in F[x]$ di grado $\ge 1$ è detto **irriducibile** in $F[x]$ se non può essere scritto come prodotto $f(x) = f_1(x)f_2(x)$ con $f_1, f_2 \in F[x]$ entrambi di grado strettamente positivo ($1 \le \deg(f_i) < \deg(f)$). (Per i polinomi i polinomi irriducibili svolgono esattamente lo stesso ruolo che i numeri primi svolgono per i numeri interi: il **Teorema 1.59 L&N** di Fattorizzazione Unica garantisce che ogni polinomio monico in $F[x]$ si scompone in modo unico nel prodotto di polinomi irriducibili monici).
    
      
    
- **Teorema 1.64 e Corollario 1.69 L&N (Teorema di Ruffini e Test di Irriducibilità per gradi 2 e 3):**
    
      
    1. Un elemento $a \in F$ è una **radice** (o zero) del polinomio $f(x) \in F[x]$ (cioè $f(a) = 0$) **se e solo se** il binomio di primo grado $(x - a)$ divide $f(x)$ in $F[x]$.
        
          
        
    2. **Criterio pratico per gradi $2$ e $3$:** Un polinomio $f(x) \in F[x]$ di grado $2$ oppure $3$ è **irriducibile** in $F[x]$ **se e solo se non possiede radici in $F$** (cioè $f(a) \neq 0$ per tutti gli elementi $a \in F$).
       - **Perché vale (ragionamento):**
         - Per definizione, $f(x)$ è **riducibile** se si può scrivere come prodotto $f(x) = f_1(x)f_2(x)$ di due polinomi in $F[x]$ entrambi di grado strettamente positivo ($1 \le \deg(f_i) < \deg(f)$), con $\deg(f) = \deg(f_1) + \deg(f_2)$.
         - Nei casi $\deg(f) = 2$ (l'unica scomposizione dei gradi è $1 + 1$) e $\deg(f) = 3$ (l'unica scomposizione è $1 + 2$), **almeno uno** dei due fattori deve avere per forza **grado $1$**.
         - Poiché $F$ è un campo, ogni fattore di grado $1$ (della forma $cx + d$ con $c \neq 0$) si riscrive come $c(x - a)$ con $a = -c^{-1}d \in F$; per il Teorema di Ruffini (punto 1), avere un fattore di grado $1$ equivale esattamente ad avere una **radice $a \in F$**:
           $$f(x) \text{ è riducibile} \iff f(x) \text{ ha un fattore di grado } 1 \iff f(x) \text{ ha almeno una radice in } F$$
         - Negando entrambi i lati dell'equivalenza si ottiene la condizione di irriducibilità:
           $$f(x) \text{ è irriducibile} \iff f(x) \text{ non possiede radici in } F$$
       - **Limite dal grado $4$ in poi:** per $\deg(f) \ge 4$ un polinomio può scomporsi senza alcun fattore di grado $1$ (ad esempio grado $4 = 2 + 2$, prodotto di due polinomi irriducibili di grado $2$); in tal caso non ha radici in $F$, ma resta comunque riducibile.
        
          
        

> [!example] Esempio A.4.5 (Test di Irriducibilità in $\mathbb{Z}_2[x]$ fino al grado 4)
> 
> Applichiamo il Corollario 1.64 ai polinomi su $\mathbb{Z}_2 = \{0, 1\}$:
> 
>   
> 
> - **Grado 2:**
>     
>       
>     - $f_1(x) = x^2 + 1$: valutiamo in $x=1 \implies f_1(1) = 1 + 1 = 0 \pmod 2$. Ha radice $1$, quindi è divisibile per $x - 1 \equiv x + 1$: infatti $x^2 + 1 = (x+1)(x+1)$ (**riducibile**).
>         
>           
>         
>     - $f_2(x) = x^2 + x$: ha radice $0$ ($f_2(0)=0$) e $1$ ($f_2(1)=0$), infatti $x^2 + x = x(x+1)$ (**riducibile**).
>         
>           
>         
>     - $f_3(x) = x^2 + x + 1$: $f_3(0) = 1 \neq 0$ e $f_3(1) = 1 + 1 + 1 = 1 \neq 0$. Non ha radici in $\mathbb{Z}_2$ ed è di grado 2 $\implies$ **irriducibile**!
>         
>           
>         
> - **Grado 3:**
>     
>       
>     - Un polinomio di grado 3 in $\mathbb{Z}_2[x]$ senza radici in $\{0, 1\}$ deve avere termine noto $1$ (altrimenti $0$ è radice) e un numero dispari di termini non nulli (altrimenti $1$ è radice). Gli unici due polinomi di grado 3 con queste proprietà sono **$x^3 + x + 1$** e **$x^3 + x^2 + 1$**: poiché hanno grado 3 e nessuna radice in $\mathbb{Z}_2$, sono **entrambi irriducibili**!
>         
>           
>         
> - **Attenzione al Grado $\ge 4$:** Per grado $\ge 4$, non avere radici è necessario ma _non sufficiente_! Ad esempio, il polinomio di grado 4 $h(x) = x^4 + x^2 + 1$ non ha radici in $\mathbb{Z}_2$ ($h(0)=1, h(1)=1$), ma è **riducibile** perché è il quadrato dell'irriducibile di grado 2:
>     
>       
>     
>     $$(x^2 + x + 1)(x^2 + x + 1) = x^4 + x^2 + 1 \pmod 2$$
>     
>     Invece $x^4 + x + 1$, $x^4 + x^3 + 1$ e $x^4 + x^3 + x^2 + x + 1$ non hanno radici e non sono divisibili per $x^2+x+1$, quindi sono **irriducibili** di grado 4.
>     
>       
>     

- **Teorema:** Su qualsiasi campo finito $F$ e per ogni intero $k \ge 1$, esiste sempre almeno un polinomio irriducibile di grado $k$ in $F[x]$.


> [!abstract] Definizione (Sottocampo ed Estensione di un Campo — _Subfield & Extension Field_, L&N Cap. 1, §4)
> Sia $F$ un campo. Un sottoinsieme $K$ di $F$ che è esso stesso un campo rispetto alle operazioni di $F$ è chiamato un **sottocampo** (_subfield_) di $F$. In questo contesto, $F$ è chiamato un'**estensione** (o **campo di estensione**, _extension field_) di $K$. Se $K \neq F$, si dice che $K$ è un **sottocampo proprio** (_proper subfield_) di $F$.


> [!abstract] Definizione 1.90 L&N (Campo di Spezzamento — _Splitting Field_)
>  Sia $f \in K[x]$ un polinomio di grado positivo e sia $F$ un'estensione del campo $K$ (_extension field_ di $K$). Si dice che $f$ **si spezza** (_splits_) in $F$ se $f$ può essere scritto come prodotto di fattori lineari in $F[x]$, cioè se esistono elementi $\alpha_1, \alpha_2, \dots, \alpha_n \in F$ radici tali che:
> 
>   
> 
> $$f(x) = a(x - \alpha_1)(x - \alpha_2) \cdots (x - \alpha_n)$$
> 
> dove $a$ è il coefficiente direttivo (_leading coefficient_) di $f$.
> 
>   
> 
> Il campo $F$ è detto un **campo di spezzamento** (_splitting field_) di $f$ su $K$ se $f$ si spezza in $F$ e se, inoltre, vale:
> 
>   
> 
> $$F = K(\alpha_1, \alpha_2, \dots, \alpha_n)$$

- **Notazione $K(\alpha_1, \dots, \alpha_n)$:** Rappresenta l'estensione di $K$ ottenuta aggiungendo gli elementi $\alpha_1, \dots, \alpha_n$, ovvero il **più piccolo sottocampo** di $F$ contenente $K$ e tutte le radici $\alpha_1, \dots, \alpha_n$.
    
- **Minimalità:** Un campo di spezzamento $F$ di $f$ su $K$ è quindi il campo più piccolo che contiene tutte le radici di $f$, nel senso che nessun sottoscampo proprio di $F$ che estende $K$ contiene tutte le radici di $f$.
    

> [!important] Teorema 1.91 L&N (Esistenza e Unicità del Campo di Spezzamento — _Existence and Uniqueness of Splitting Field_)
>  Se $K$ è un campo e $f$ è un qualsiasi polinomio di grado positivo in $K[x]$, allora **esiste** un campo di spezzamento di $f$ su $K$. Inoltre, due qualsiasi campi di spezzamento di $f$ su $K$ sono **isomorfi** tramite un isomorfismo che lascia fissi gli elementi di $K$ e manda le radici di $f$ le une nelle altre.

- **Osservazione:** Poiché due campi isomorfi possono essere identificati, il Teorema 1.91 permette di parlare **del** campo di spezzamento di $f$ su $K$ (unico a meno di isomorfismo). Inoltre, essendo ottenuto da $K$ aggiungendo un numero finito di elementi algebrici su $K$, il campo di spezzamento di $f$ su $K$ è sempre un'estensione finita di $K$.

> [!abstract] Definizione (Estensione Algebrica, Campo Algebricamente Chiuso e Chiusura Algebrica — _Algebraic Closure_)
> Sia $K$ un campo e sia $F$ un'estensione di $K$.
>
> 1. **Estensione algebrica (_Algebraic extension_):** Un elemento $\alpha \in F$ si dice **algebrico su $K$** se è radice di almeno un polinomio non nullo $f \in K[x]$. L'estensione $F$ si dice **algebrica su $K$** se ogni elemento $\alpha \in F$ è algebrico su $K$.
> 2. **Campo algebricamente chiuso (_Algebraically closed field_):** Un campo $F$ si dice **algebricamente chiuso** se ogni polinomio $f \in F[x]$ di grado positivo possiede almeno una radice in $F$ (o, equivalentemente, se ogni polinomio di grado positivo in $F[x]$ si spezza in $F$).
> 3. **Chiusura algebrica (_Algebraic closure_):** $\bar{K}$ si dice una **chiusura algebrica** di $K$ se:
>    - $\bar{K}$ è un'**estensione algebrica** di $K$;
>    - $\bar{K}$ è **algebricamente chiuso**.

> [!important] Teorema (Esistenza e Unicità della Chiusura Algebrica — _Existence and Uniqueness of Algebraic Closure_)
> Sia $K$ un campo. Allora **esiste** una chiusura algebrica $\bar{K}$ di $K$. Inoltre, due qualsiasi chiusure algebriche $\bar{K}_1$ e $\bar{K}_2$ di $K$ sono **isomorfe** tramite un isomorfismo $\varphi : \bar{K}_1 \to \bar{K}_2$ che lascia fissi gli elementi di $K$ (cioè tale che $\varphi(a) = a$ per ogni $a \in K$).

- **Osservazione:** Poiché due chiusure algebriche di $K$ sono isomorfe su $K$, si parla **della** chiusura algebrica di $K$ (denotata con $\bar{K}$), unica a meno di isomorfismo. Inoltre, ogni polinomio $f \in K[x]$ di grado positivo si spezza in fattori lineari in $\bar{K}[x]$: indicate con $\alpha_1, \dots, \alpha_n \in \bar{K}$ le sue radici, il sottocampo $K(\alpha_1, \dots, \alpha_n) \subseteq \bar{K}$ è un campo di spezzamento di $f$ su $K$ (collegando direttamente questo teorema alla **Definizione 1.90** e al **Teorema 1.91**).
### 3. Costruzione di Campi Finiti (Campi di Galois) e Dimostrazioni Complete

- **Definizione (Caratteristica di un Campo — Stinson, Cap. 7 / L&N, Cap. 1, §2):** Sia $F$ un campo con elemento neutro additivo $0$ e identità moltiplicativa $1 \neq 0$. La **caratteristica** di $F$ è il più piccolo intero positivo $p$ tale che la somma di $p$ copie di $1$ sia uguale a $0$:

  $$p \cdot 1 = \underbrace{1 + 1 + \dots + 1}_{p \text{ volte}} = 0$$

  Se tale intero positivo non esiste, si dice che il campo ha **caratteristica $0$**.

- **Teorema A.4.9 (Esistenza e Ordine dei Campi Finiti — Stinson):** Esiste un campo finito di ordine $q$ **se e solo se** $q = p^k$, dove $p$ è un numero primo e $k \ge 1$ è un intero positivo.

  - **Dimostrazione:**
    1. **Condizione Necessaria ($\Rightarrow$ Se $F$ è un campo finito di ordine $q$, allora $q = p^k$ con $p$ primo e $k \ge 1$):** Sia $F$ un campo finito con $q$ elementi, con elemento neutro additivo $0$ e identità moltiplicativa $1 \neq 0$. Consideriamo i multipli dell'identità $1, 2 \cdot 1, 3 \cdot 1, \dots$ in $F$ (dove $n \cdot 1$ indica la somma di $n$ copie di $1$). Poiché $F$ contiene solo un numero finito di elementi, nella sequenza esistono necessariamente due interi positivi $r < s$ tali che $r \cdot 1 = s \cdot 1$, ovvero $(s - r) \cdot 1 = 0$. Dunque $F$ ha caratteristica positiva finita: esiste un minimo intero positivo $p \ge 2$ tale che $p \cdot 1 = 0$ (non può essere $p = 1$ poiché $1 \neq 0$).
       - **Passo 1a ($p$ deve essere primo):** Se per assurdo $p$ fosse composto ($p = ab$ con $1 < a, b < p$), allora in $F$ si avrebbe:

         $$(a \cdot 1)(b \cdot 1) = (ab) \cdot 1 = p \cdot 1 = 0$$

         Poiché in un campo non esistono divisori dello zero, dovrebbe essere $a \cdot 1 = 0$ oppure $b \cdot 1 = 0$, contraddicendo la minimalità di $p$. Pertanto la caratteristica $p$ è necessariamente un **numero primo**.
       - **Passo 1b ($F$ come spazio vettoriale su $\mathbb{Z}_p$):** I $p$ elementi $\{0, 1, 2 \cdot 1, \dots, (p-1) \cdot 1\} \subseteq F$ sono tutti distinti (altrimenti la loro differenza darebbe un multiplo positivo minore di $p$ uguale a $0$) e formano un sottocampo di $F$ isomorfo a $\mathbb{Z}_p$ (il _sottocampo primo_ di $F$). Poiché $F$ è un campo finito che contiene $\mathbb{Z}_p$, esso può essere visto come uno **spazio vettoriale di dimensione finita** $k \ge 1$ su $\mathbb{Z}_p$. Sia $\{b_1, b_2, \dots, b_k\}$ una base di $F$ su $\mathbb{Z}_p$: ogni elemento $x \in F$ si scrive in modo unico come combinazione lineare:

         $$x = a_1 b_1 + a_2 b_2 + \dots + a_k b_k \qquad \text{con } a_1, \dots, a_k \in \mathbb{Z}_p$$

         Poiché ciascuno dei $k$ coefficienti $a_i$ può assumere esattamente $p$ valori distinti in $\mathbb{Z}_p$, il numero totale di elementi di $F$ è necessariamente:

         $$q = |F| = \underbrace{p \times p \times \dots \times p}_{k \text{ volte}} = p^k$$

    2. **Condizione Sufficiente ($\Leftarrow$ Esistenza per ogni $q = p^k$ con $p$ primo e $k \ge 1$):**
       - **Caso $k = 1$:** Poiché $p$ è primo, l'anello $\mathbb{Z}_p \cong \mathbb{Z}/(p)$ è un campo finito di ordine $p = p^1$.
       - **Caso $k \ge 2$:** Assumendo come noto che per ogni primo $p$ e ogni intero $k \ge 2$ esista almeno un polinomio irriducibile $f(x) \in \mathbb{Z}_p[x]$ di grado $k$, dal **Teorema A.4.11** (dimostrato subito sotto) segue immediatamente che l'anello quoziente $\mathbb{Z}_p[x]/(f(x))$ è un campo finito di ordine $p^k$. $\blacksquare$

  - _Osservazione (Raccordo con la Definizione A.4.10 — Stinson):_ Dalla dimostrazione appena svolta segue direttamente che ogni campo finito di ordine $q = p^k$ (con $p$ primo) ha esattamente **caratteristica $p$**.
    
      
    
- **Teorema (Costruzione di Campi Finiti tramite Anello Quoziente — Teorema 1.61 L&N / A.4.11 Stinson):** Sia $p$ un numero primo e $k \ge 2$ un intero. Se $f(x) \in \mathbb{Z}_p[x]$ è un polinomio **irriducibile** di grado $k$, allora $\mathbb{Z}_p[x]$ quoziente (o modulo) l'ideale principale $(f(x))$:
    
      
    
    $$F = \mathbb{Z}_p[x] / (f(x))$$
    
    è un **campo finito di ordine $p^k$**, i cui elementi sono le classi di resto $[r(x)] = r(x) + (f(x))$ rappresentate univocamente da tutti i polinomi $r(x)$ di grado $< k$ a coefficienti in $\mathbb{Z}_p$. _(Equivalenza fondamentale tra Ideale e Classe di Resto: l'ideale principale $(f(x))$ coincide con la classe di resto nulla $[0] = [f(x)]$; pertanto per ogni polinomio $g(x) \in (f(x))$ multiplo di $f(x)$ vale $[g(x)] = [0]$)_.
    
      
    - **Dimostrazione (in 2 Parti):**
        
          
        1. **Parte 1 – Cardinalità dell'anello quoziente ($\vert{}F\vert{} = p^k$):** Per il Teorema A.3.7, gli elementi di $F = \mathbb{Z}_p[x]/(f(x))$ sono le classi di resto $[a(x)] = a(x) + (f(x))$. Per il Teorema 1.48 (Divisione Euclidea per polinomi), dividendo qualsiasi polinomio $a(x) \in \mathbb{Z}_p[x]$ per il polinomio $f(x)$ di grado $k$, esistono e sono unici il quoziente $q(x)$ e il resto $r(x)$ tali che:
            
              
            
            $$a(x) = q(x)f(x) + r(x) \qquad \text{con } \deg(r) < k \text{ oppure } r(x) = 0$$
            
            Poiché la differenza $a(x) - r(x) = q(x)f(x)$ è un multiplo di $f(x)$, essa appartiene all'ideale principale $(f(x))$. Per definizione di classe di resto (Def. A.3.6), ciò equivale esattamente a dire che $a(x)$ e $r(x)$ generano la **stessa classe di resto**:
            
              
            
            $$[a(x)] = [q(x)f(x) + r(x)] = \underbrace{[q(x)f(x)]}_{= [0]} + [r(x)] = [r(x)]$$
            
            Descrivendo $[r(x)]$:
            
              
            
            $$[r(x)] = [r_{k-1}x^{k-1} + r_{k-2}x^{k-2} + \dots + r_1 x + r_0]$$
            
            . Poiché ciascuno dei $k$ coefficienti $(r_{k-1}, \dots, r_0)$ appartiene a $\mathbb{Z}_p$ e può essere scelto indipendentemente in $p$ modi diversi ($0, 1, \dots, p-1$), il numero totale di classi di resto $[r(x)]$ distinte in $F$ è esattamente:
            
              
            
            $$\underbrace{p \times p \times \dots \times p}_{k \text{ volte}} = p^k$$
            
        1. **Parte 2 – Esistenza dell'inverso moltiplicativo per ogni classe di resto non nulla:** Poiché $\mathbb{Z}_p[x]$ è un anello commutativo con identità $1$, anche l'anello quoziente $F = \mathbb{Z}_p[x]/(f(x))$ è un anello commutativo con identità $[1]$. Per dimostrare che $F$ è un campo, dobbiamo provare che ogni classe di resto non nulla $[a(x)] \neq [0]$ possiede una classe inversa $[a(x)]^{-1} \in F$ tale che $[a(x)] \cdot [a(x)]^{-1} = [1]$. Consideriamo il massimo comune divisore $d(x) = \gcd(a(x), f(x))$ in $\mathbb{Z}_p[x]$:
            
              
            - Per ipotesi **$f(x)$ è irriducibile** di grado $k$, quindi i suoi unici divisori monici in $\mathbb{Z}_p[x]$ sono il polinomio costante $1$ e $f(x)$ stesso (a meno di una costante).
                
                  
                
            - Poiché $a(x) \neq 0$ ha grado $\deg(a) < k = \deg(f)$, il polinomio $f(x)$ di grado $k$ **non può dividere** $a(x)$.
                
                  
                
            - Pertanto l'unico divisore monico comune a $a(x)$ e $f(x)$ è $1$:
                
                  
                
                $$\gcd(a(x), f(x)) = 1$$
                
                Per il Teorema 1.55 (Identità di Bézout per polinomi), esistono due polinomi $s(x), t(x) \in \mathbb{Z}_p[x]$ tali che:
                
                  
                
                $$s(x)f(x) + t(x)a(x) = 1$$
                
                Passando alle classi di resto modulo l'ideale $(f(x))$, applichiamo le operazioni dell'anello quoziente (Teorema A.3.7):
                
                  
                
                $$[s(x)f(x) + t(x)a(x)] = [1] \implies [s(x)f(x)] + [t(x)] \cdot [a(x)] = [1]$$
                
                Poiché $s(x)f(x)$ è un multiplo di $f(x)$, appartiene all'ideale $(f(x)) = [0]$, quindi la sua classe di resto è nulla ($[s(x)f(x)] = [0]$) e l'equazione si riduce a:
                
                  
                
                $$[t(x)] \cdot [a(x)] = [1]$$
                
                Dunque la classe di resto $[t(x) \bmod f(x)]$ è l'**inverso moltiplicativo** $[a(x)]^{-1}$ di $[a(x)]$ in $F$. Ogni classe di resto non nulla di $F$ è invertibile, perciò $\mathbb{Z}_p[x]/(f(x))$ è un campo finito di ordine $p^k$. $\blacksquare$
                
                  
                

> [!example] Esempio A.4.6 (Tabelle complete di Addizione e Moltiplicazione delle Classi di Resto di $\mathbb{F}_4$)
>  Costruiamo il campo di $4$ elementi $\mathbb{F}_4 = \mathbb{Z}_2[x]/(x^2 + x + 1)$ modulo l'ideale principale $J = (x^2 + x + 1)$. Le $4$ classi di resto distinte (i polinomi resto di grado $< 2$) sono:
> 
>   
> 
> $$\mathbb{F}_4 = \{[0], [1], [x], [x+1]\}$$
> 
> Poiché il generatore dell'ideale appartiene alla classe zero, vale $[x^2 + x + 1] = [0]$, da cui la regola di sostituzione nelle classi di resto (ricordando che in $\mathbb{Z}_2$ vale $[-1] = [1]$):
> 
>   
> 
> $$[x^2] = [x + 1]$$
> 
> **Tabella dell'Addizione $+$ tra classi di resto ($[a(x)] + [b(x)] = [a(x) + b(x)]$, XOR dei coefficienti)**:
> 
>   
> 
> |**+**|**[0]**|**[1]**|**[x]**|**[x+1]**|
> |---|---|---|---|---|
> |**$[0]$**|$[0]$|$[1]$|$[x]$|$[x+1]$|
> |**$[1]$**|$[1]$|$[0]$|$[x+1]$|$[x]$|
> |**$[x]$**|$[x]$|$[x+1]$|$[0]$|$[1]$|
> |**$[x+1]$**|$[x+1]$|$[x]$|$[1]$|$[0]$|
> 
> **Tabella della Moltiplicazione $\cdot$ tra classi di resto ($[a(x)] \cdot [b(x)] = [a(x)b(x) \bmod (x^2 + x + 1)]$)**:
> 
>   
> 
> - $[x] \cdot [x] = [x^2] = [x + 1]$
>     
>       
>     
> - $[x] \cdot [x + 1] = [x^2 + x] = [(x + 1) + x] = [2x + 1] = [1]$
>     
>       
>     
> - $[x + 1] \cdot [x + 1] = [x^2 + 2x + 1] = [x^2 + 1] = [(x + 1) + 1] = [x]$
>     
>       
>     
> 
> |**⋅**|**[0]**|**[1]**|**[x]**|**[x+1]**|
> |---|---|---|---|---|
> |**$[0]$**|$[0]$|$[0]$|$[0]$|$[0]$|
> |**$[1]$**|$[0]$|$[1]$|$[x]$|$[x+1]$|
> |**$[x]$**|$[0]$|$[x]$|$[x+1]$|$[1]$|
> |**$[x+1]$**|$[0]$|$[x+1]$|$[1]$|$[x]$|
> 
> _(Osserva che nella tabella di moltiplicazione ogni classe di resto non nulla contiene la classe identità $[1]$ sulla propria riga: $[1]^{-1} = [1]$, $[x]^{-1} = [x+1]$ e $[x+1]^{-1} = [x]$!)_.
> 
>   

### 4. Inversi Moltiplicativi per Classi di Resto di Polinomi (Algoritmo Euclideo Esteso)

- **Remark A.4.13:** Gli inversi moltiplicativi $[a(x)]^{-1}$ in un campo finito $\mathbb{Z}_p[x]/(f(x))$ si calcolano con l'**Algoritmo Euclideo Esteso per Polinomi**, calcolando una sequenza di resti $r_i(x)$, quozienti $q_i(x)$ e coefficienti di Bézout $s_i(x), t_i(x)$ tali che $s_i(x)f(x) + t_i(x)a(x) = r_i(x)$, fino a ottenere l'ultimo resto non nullo $r_k(x) = 1$. Dall'identità finale $s_k(x)f(x) + t_k(x)a(x) = 1$, passando alle classi di resto modulo l'ideale $(f(x))$ il termine multiplo appartiene a $(f(x)) = [0]$ ($[s_k(x)f(x)] = [0]$), da cui:
    
      
    
    $$[t_k(x)] \cdot [a(x)] = [1] \implies [a(x)]^{-1} = [t_k(x) \bmod f(x)]$$
    

> [!example] Esempio A.4.14 (Svolgimento Passo-Passo dell'Algoritmo Euclideo Esteso in $\mathbb{F}_{16}$)
>  Calcoliamo la classe di resto inversa $[x^3 + x]^{-1}$ nel campo finito $\mathbb{F}_{16} = \mathbb{Z}_2[x]/(x^4 + x + 1)$, dove l'ideale principale è generato dal polinomio irriducibile $f(x) = x^4 + x + 1$ (quindi $[x^4 + x + 1] = [0]$ e in $\mathbb{Z}_2$ vale $- = +$):
> 
>   
> 
> - **Inizializzazione:**
>     
>       
>     - $r_0(x) = x^4 + x + 1$, $\quad t_0(x) = 0$
>         
>           
>         
>     - $r_1(x) = x^3 + x$, $\quad t_1(x) = 1$
>         
>           
>         
> - **Passo 1:** Dividiamo $r_0(x)$ per $r_1(x)$:
>     
>       
>     
>     $$x^4 + x + 1 = \underbrace{x}_{q_1(x)} \cdot (x^3 + x) + \underbrace{(x^2 + x + 1)}_{r_2(x)}$$
>     
>     Aggiorniamo $t_2(x) = t_0(x) + q_1(x)t_1(x) = 0 + x \cdot 1 = \mathbf{x}$.
>     
>       
>     
> - **Passo 2 (Calcolo esatto in $\mathbb{Z}_2[x]$):** Dividendo $r_1(x) = x^3 + x$ per $r_2(x) = x^2 + x + 1$, poiché $(x+1)(x^2+x+1) = x^3 + 1$, si ha:
>     
>       
>     
>     $$x^3 + x = \underbrace{(x + 1)}_{q_2(x)} \cdot (x^2 + x + 1) + \underbrace{(x + 1)}_{r_3(x)}$$
>     
>     Aggiorniamo $t_3(x) = t_1(x) + q_2(x)t_2(x) = 1 + (x + 1)x = \mathbf{x^2 + x + 1}$.
>     
>       
>     
> - **Passo 3:** Dividiamo $r_2(x) = x^2 + x + 1$ per $r_3(x) = x + 1$:
>     
>       
>     
>     $$x^2 + x + 1 = \underbrace{x}_{q_3(x)} \cdot (x + 1) + \underbrace{1}_{r_4(x)}$$
>     
>     Siamo arrivati al resto $r_4(x) = 1$! Calcoliamo $t_4(x)$:
>     
>       
>     
>     $$t_4(x) = t_2(x) + q_3(x)t_3(x) = x + x(x^2 + x + 1) = x + x^3 + x^2 + x = \mathbf{x^3 + x^2}$$
>     
> 
> Otteniamo esattamente l'identità di Bézout del libro in $\mathbb{Z}_2[x]$:
> 
>   
> 
> $$(x^2 + x + 1)(x^4 + x + 1) + (x^3 + x^2)(x^3 + x) = 1$$
> 
> Passando alle classi di resto nell'anello quoziente $\mathbb{Z}_2[x]/(x^4 + x + 1)$, poiché il primo addendo appartiene all'ideale principale $(x^4 + x + 1)$, la sua classe di resto è $[0]$:
> 
>   
> 
> $$\underbrace{[(x^2 + x + 1)(x^4 + x + 1)]}_{= [0]} + [x^3 + x^2] \cdot [x^3 + x] = [1] \implies [x^3 + x^2] \cdot [x^3 + x] = [1]$$
> 
> Pertanto in $\mathbb{Z}_2[x]/(x^4 + x + 1)$ l'inverso della classe $[x^3 + x]$ è **$[x^3 + x]^{-1} = [x^3 + x^2]$**.
> 
>   

### 5. Isomorfismi tra Campi Finiti ed Elementi Primitivi

- **Remark (Isomorfismo Additivo):** Per ogni polinomio $f(x) \in \mathbb{Z}_p[x]$ di grado $k$, il gruppo additivo delle classi di resto $(\mathbb{Z}_p[x]/(f(x)), +)$ è isomorfo allo spazio vettoriale $(\mathbb{Z}_p)^k$ tramite la biiezione $[a_{k-1}x^{k-1} + \dots + a_0] \leftrightarrow (a_{k-1}, \dots, a_0)$.
    
      
    
- **Teorema (Unicità):** Tutti i campi finiti dello stesso ordine $q = p^k$ sono **isomorfi** tra loro e si denotano con **$\mathbb{F}_q$** (o $GF(q)$).
    
      
    
- **Teorema (Ciclicità del Gruppo Moltiplicativo):** Per qualsiasi _finite field_ $\mathbb{F}_q$, il gruppo moltiplicativo delle classi di resto non nulle $\mathbb{F}_q^* = (\mathbb{F}_q \setminus \{[0]\}, \cdot)$ è sempre un **cyclic group** (gruppo ciclico) di ordine $q - 1$.
    
      
    
- **Definizione (Elemento Primitivo):** Una classe di resto $\alpha = [g(x)]$ che genera il gruppo moltiplicativo $\mathbb{F}_q^* = (\mathbb{F}_q \setminus \{[0]\}, \cdot)$ (tale cioè che le sue potenze $\alpha^0, \alpha^1, \dots, \alpha^{q-2}$ generino tutte le $q-1$ classi di resto non nulle di $\mathbb{F}_q$) si chiama **primitive element** (elemento primitivo) di $\mathbb{F}_q$.
    
      
    

> [!example] Esempio A.4.15 (Elementi Primitivi e Isomorfismo esplicito tra le Classi di Resto di $\mathbb{F}_8$)
> 
>   
> 
> 1. **Potenze della Classe Primitiva $[x]$ in $\mathbb{F}_8$:** Consideriamo $\mathbb{F}_8 = \mathbb{Z}_2[x]/(x^3 + x + 1)$, costruito modulo l'ideale principale $(x^3 + x + 1)$. Il gruppo moltiplicativo $(\mathbb{F}_8 \setminus \{[0]\}, \cdot)$ ha ordine $8 - 1 = 7$ (che è un numero primo, quindi ogni classe di resto diversa da $[0]$ e $[1]$ ha ordine $7$ ed è primitiva!). Poiché il generatore dell'ideale appartiene alla classe zero ($[x^3 + x + 1] = [0]$), vale la relazione tra classi di resto **$[x^3] = [x + 1]$**. Prendendo $\alpha = [x]$ e calcolando le sue potenze $[x]^i = [x^i]$, otteniamo tutte le $7$ classi di resto non nulle del campo:
>     
>       
>     - $[x]^0 = [1]$
>         
>           
>         
>     - $[x]^1 = [x]$
>         
>           
>         
>     - $[x]^2 = [x^2]$
>         
>           
>         
>     - $[x]^3 = [x^3] = [x + 1]$
>         
>           
>         
>     - $[x]^4 = [x] \cdot [x + 1] = [x^2 + x]$
>         
>           
>         
>     - $[x]^5 = [x] \cdot [x^2 + x] = [x^3 + x^2] = [x + 1 + x^2] = [x^2 + x + 1]$
>         
>           
>         
>     - $[x]^6 = [x] \cdot [x^2 + x + 1] = [x^3 + x^2 + x] = [x + 1 + x^2 + x] = [x^2 + 2x + 1] = [x^2 + 1]$
>         
>           
>         
>     - _(Verifica di chiusura del ciclo: $[x]^7 = [x] \cdot [x^2 + 1] = [x^3 + x] = [x + 1 + x] = [1] = [x]^0$)_. _(Nota pratica: questa tabella delle potenze rende immediato il calcolo degli inversi e dei prodotti tra classi! Ad esempio, poiché $[x]^7 = [1]$, l'inverso della classe $[x^2 + x + 1] = [x]^5$ è semplicemente $[x]^{7-5} = [x]^2 = [x^2]$!)_.
>         
>           
>         
> 2. **Costruzione dell'Isomorfismo tra i due campi quoziente $\mathbb{F}_8$:** Se costruiamo $\mathbb{F}_8$ usando l'ideale generato dall'altro polinomio irriducibile di grado 3, $R_2 = \mathbb{Z}_2[y]/(y^3 + y^2 + 1)$ (dove $[y^3 + y^2 + 1]_2 = [0]_2$), si verifica facilmente che la classe di resto $[y + 1]_2 \in R_2$ soddisfa:
>     
>       
>     
>     $$[y + 1]^3_2 + [y + 1]_2 + [1]_2 = [y^3 + y^2 + y + 1]_2 + [y + 1]_2 + [1]_2 = [y^3 + y^2 + 1]_2 = [0]_2$$
>     
>     Ovvero la classe di resto $[y + 1]_2$ in $R_2$ soddisfa la stessa identica equazione algebrica ($[x]^3_1 + [x]_1 + [1]_1 = [0]_1$) della classe $[x]_1$ in $R_1 = \mathbb{Z}_2[x]/(x^3 + x + 1)$! Pertanto la mappa $\phi : R_1 \to R_2$ che sostituisce la classe $[x]_1 \mapsto [y + 1]_2$ (cioè $\phi([a(x)]_1) = [a(y + 1)]_2$) è un **isomorfismo di campi** esplicito tra le due costruzioni di $\mathbb{F}_8$.



### 6. Caratterizzazione dei Campi Finiti (Lidl & Niederreiter, Cap. 2, §1)


**Premessa:** Per ogni numero primo $p$, l'anello delle classi di resto $\mathbb{Z}/(p)$ forma un campo finito con $p$ elementi (**Sez. A.4.1**, Teorema su $\mathbb{Z}/(n)$), che può essere identificato con il campo di Galois $\mathbb{F}_p$ di ordine $p$ (**Sez. A.3.3** e **Sez. A.4.1**). Poiché ogni campo finito ha caratteristica prima (**Sez. A.4.3**, Teorema A.4.9, Passo 1a) e contiene un sottocampo isomorfo a $\mathbb{Z}_p$ come sottocampo primo (**Sez. A.4.3**, Teorema A.4.9, Passo 1b), ogni campo finito può essere visto come un'estensione di $\mathbb{Z}_p$, cioè ogni campo finito F ha una copia esatta di $\mathbb{Z}_p$.

- **Lemma 2.1 L&N:** Sia $F$ un campo finito contenente un sottocampo $K$ con $q$ elementi. Allora $F$ ha esattamente $q^m$ elementi, dove $m = [F : K]$ è il grado di $F$ su $K$.

  - **Dimostrazione:** Il campo $F$ è uno spazio vettoriale su $K$ e, poiché $F$ è finito, è di dimensione finita come spazio vettoriale su $K$. Posto $[F : K] = m$, il campo $F$ possiede una base su $K$ formata da $m$ elementi, diciamo $\{b_1, b_2, \dots, b_m\}$. Ogni elemento di $F$ può quindi essere rappresentato in modo **unico** nella forma:

    $$a_1 b_1 + a_2 b_2 + \dots + a_m b_m \qquad \text{con } a_1, a_2, \dots, a_m \in K$$

    Poiché ciascuno degli $m$ coefficienti $a_i$ può assumere $q$ valori distinti in $K$, il campo $F$ ha esattamente $q^m$ elementi. $\blacksquare$

- **Teorema 2.2 L&N:** Sia $F$ un campo finito. Allora $F$ ha $p^n$ elementi, dove il numero primo $p$ è la caratteristica di $F$ e $n$ è il grado di $F$ sul suo sottocampo primo.

  - **Dimostrazione:** Poiché $F$ è un campo finito, la sua caratteristica è un numero primo $p$ (**Sez. A.4.3**, Teorema A.4.9, Passo 1a) e il suo sottocampo primo $K$ è isomorfo a $\mathbb{F}_p$ (**Sez. A.4.3**, Teorema A.4.9, Passo 1b), contenendo quindi $p$ elementi. Applicando il **Lemma 2.1** con $q = p$ e $m = n = [F : K]$, segue che $F$ ha esattamente $p^n$ elementi. $\blacksquare$

- **Lemma 2.3 L&N:** Se $F$ è un campo finito con $q$ elementi, allora ogni $a \in F$ soddisfa:

  $$a^q = a$$

  - **Dimostrazione:** L'identità $a^q = a$ è banale per $a = 0$. D'altra parte, gli elementi non nulli di $F$ formano un gruppo moltiplicativo $F^*$ di ordine $q - 1$. Per il Teorema di Lagrange (**Sez. A.2.2**) si ha quindi $a^{q-1} = 1$ per ogni $a \in F$ con $a \neq 0$; moltiplicando entrambi i membri per $a$ si ottiene $a^q = a$. $\blacksquare$

- **Lemma 2.4 L&N:** Se $F$ è un campo finito con $q$ elementi e $K$ è un sottocampo di $F$, allora il polinomio $x^q - x \in K[x]$ si fattorizza in $F[x]$, cioè si spezza in $F$ come:

  $$x^q - x = \prod_{a \in F} (x - a)$$

  e $F$ è un **campo di spezzamento** (_splitting field_) di $x^q - x$ su $K$.

  - **Dimostrazione:** Il polinomio $x^q - x$ ha grado $q$, quindi ha al massimo $q$ radici in $F$. Per il **Lemma 2.3** conosciamo già $q$ radici distinte — precisamente tutti i $q$ elementi di $F$. Pertanto il polinomio $x^q - x$ si spezza in $F$ nella forma indicata, e non può spezzarsi in alcun campo più piccolo (che non conterrebbe tutte le $q$ radici). $\blacksquare$

- **Teorema 2.5 L&N (Esistenza e Unicità dei Campi Finiti — _Existence and Uniqueness of Finite Fields_):** Per ogni numero primo $p$ e ogni intero positivo $n$ esiste un campo finito con $p^n$ elementi. Ogni campo finito con $q = p^n$ elementi è isomorfo al campo di spezzamento di $x^q - x$ su $\mathbb{F}_p$.

  - **Dimostrazione:**
    1. **Esistenza:** Posto $q = p^n$, consideriamo il polinomio $x^q - x \in \mathbb{F}_p[x]$ e sia $F$ il suo campo di spezzamento su $\mathbb{F}_p$ (esistente per il **Teorema 1.91**, **Sez. A.4.2**). Tale polinomio ha $q$ radici **distinte** in $F$, poiché la sua derivata formale in $\mathbb{F}_p[x]$ è:

       $$(x^q - x)' = q x^{q-1} - 1 = -1 \in \mathbb{F}_p[x]$$ (solo -1 rimane perchè la quantità di prima è 0).
       e quindi non può avere alcuna radice comune con $x^q - x$ (per il criterio della derivata, un polinomio ha radici multiple se e solo se condivide almeno una radice con la propria derivata formale). Definiamo il sottoinsieme di tutte le radici in $F$:

       $$S = \{a \in F : a^q - a = 0\}$$

       Allora $S$ è un **sottocampo** di $F$, poiché:
       - **(i)** $S$ contiene $0$ e $1$;
       - **(ii)** se $a, b \in S$, allora in caratteristica $p$ (per la proprietà del binomio in caratteristica $p$, dove tutti i coefficienti binomiali intermedi sono multipli di $p$) vale $(a - b)^q = a^q - b^q = a - b$, e quindi $a - b \in S$;
       - **(iii)** se $a, b \in S$ con $b \neq 0$, si ha $(a b^{-1})^q = a^q b^{-q} = a b^{-1}$, e quindi $a b^{-1} \in S$.

       D'altra parte, $x^q - x$ deve spezzarsi in $S$ perché $S$ contiene tutte le sue radici. Per la minimalità del campo di spezzamento $F$, deve essere $F = S$; poiché $S$ ha $q$ elementi, $F$ è un campo finito con $q = p^n$ elementi.

    2. **Unicità:** Sia $E$ un qualsiasi campo finito con $q = p^n$ elementi (usiamo $E$ per distinguerlo dal campo di spezzamento $F$ costruito nella Parte 1). Per il **Teorema 2.2**, $E$ ha caratteristica $p$ e quindi contiene (una copia isomorfa di) $\mathbb{F}_p$ come sottocampo primo. Applicando il **Lemma 2.4** al campo $E$ e al suo sottocampo $\mathbb{F}_p$, segue che **anche $E$ è un campo di spezzamento** di $x^q - x$ su $\mathbb{F}_p$. Poiché sia $E$ sia $F$ sono campi di spezzamento dello stesso polinomio $x^q - x$ sullo stesso campo base $\mathbb{F}_p$, per l'unicità a meno di isomorfismo dei campi di spezzamento (**Teorema 1.91**, **Sez. A.4.2**) si ottiene:

       $$E \cong F$$

       Di conseguenza, ogni campo finito $E$ di ordine $q = p^n$ è isomorfo al campo di spezzamento $F$ di $x^q - x$ su $\mathbb{F}_p$ (e quindi due qualsiasi campi finiti $E_1, E_2$ di ordine $q = p^n$ sono isomorfi tra loro: $E_1 \cong F \cong E_2$). $\blacksquare$

  - _Notazione:_ La parte di unicità del Teorema 2.5 giustifica parlare **del** campo finito (o **campo di Galois**) con $q$ elementi (o di ordine $q$), denotato con **$\mathbb{F}_q$** (oppure $GF(q)$), dove $q = p^n$ è una potenza della caratteristica prima $p$.

- **Teorema 2.6 L&N (Criterio dei Sottocampi — _Subfield Criterion_):** Sia $\mathbb{F}_q$ il campo finito con $q = p^n$ elementi. Allora ogni sottocampo di $\mathbb{F}_q$ ha ordine $p^m$, dove $m$ è un divisore positivo di $n$. Viceversa, se $m$ è un divisore positivo di $n$, esiste **esattamente un** sottocampo di $\mathbb{F}_q$ con $p^m$ elementi.

  - **Dimostrazione:**
    1. **($\Rightarrow$)** È chiaro che un sottocampo $K$ di $\mathbb{F}_q$ ha caratteristica $p$, e quindi ordine $p^m$ per un intero positivo $m \le n$. Il **Lemma 2.1** mostra che $q = p^n$ deve essere una potenza di $p^m$, quindi $m$ è necessariamente un divisore di $n$.
    2. **($\Leftarrow$)** Viceversa, se $m$ è un divisore positivo di $n$, allora $p^m - 1$ divide $p^n - 1$, e perciò $x^{p^m - 1} - 1$ divide $x^{p^n - 1} - 1$ in $\mathbb{F}_p[x]$. Di conseguenza, $x^{p^m} - x$ divide $x^{p^n} - x = x^q - x$ in $\mathbb{F}_p[x]$. Quindi ogni radice di $x^{p^m} - x$ è anche radice di $x^q - x$ e appartiene dunque a $\mathbb{F}_q$. Ne segue che $\mathbb{F}_q$ deve contenere come sottocampo un campo di spezzamento di $x^{p^m} - x$ su $\mathbb{F}_p$, che (come visto nella dimostrazione del **Teorema 2.5**) ha esattamente ordine $p^m$. Se esistessero due sottocampi distinti di ordine $p^m$ in $\mathbb{F}_q$, insieme essi conterrebbero più di $p^m$ radici di $x^{p^m} - x$ in $\mathbb{F}_q$ (per il **Lemma 2.3**), il che è un'evidente contraddizione. $\blacksquare$

  - _Osservazione:_ La dimostrazione mostra che l'unico sottocampo di $\mathbb{F}_{p^n}$ di ordine $p^m$ (con $m \mid n$) consiste precisamente di tutte le radici in $\mathbb{F}_{p^n}$ del polinomio $x^{p^m} - x \in \mathbb{F}_p[x]$.

> [!example] Esempio 2.7 L&N (Sottocampi di $\mathbb{F}_{2^{30}}$)
> I sottocampi del campo finito $\mathbb{F}_{2^{30}}$ si determinano elencando tutti i divisori positivi di $30$, ovvero $\{1, 2, 3, 5, 6, 10, 15, 30\}$:
>
> $$\mathbb{F}_2,\quad \mathbb{F}_{2^2},\quad \mathbb{F}_{2^3},\quad \mathbb{F}_{2^5},\quad \mathbb{F}_{2^6},\quad \mathbb{F}_{2^{10}},\quad \mathbb{F}_{2^{15}},\quad \mathbb{F}_{2^{30}}$$
>
> Per il **Teorema 2.6**, le relazioni di inclusione tra questi sottocampi sono esattamente equivalenti alle relazioni di divisibilità tra i divisori positivi di $30$:
>
> ```text
>             F_{2^30}
>           /    |     \
>     F_{2^6}  F_{2^10}  F_{2^15}
>      /   \   /    \    /   \
>   F_{2^2}   F_{2^3}   F_{2^5}
>        \       |       /
>               F_2
> ```
>
> *(Più precisamente: $\mathbb{F}_{2^2}$ è contenuto in $\mathbb{F}_{2^6}$ e $\mathbb{F}_{2^{10}}$; $\mathbb{F}_{2^3}$ è contenuto in $\mathbb{F}_{2^6}$ e $\mathbb{F}_{2^{15}}$; $\mathbb{F}_{2^5}$ è contenuto in $\mathbb{F}_{2^{10}}$ e $\mathbb{F}_{2^{15}}$; e tutti sono contenuti in $\mathbb{F}_{2^{30}}$ e contengono $\mathbb{F}_2$.)*

- **Teorema 2.8 L&N (Ciclicità del Gruppo Moltiplicativo):** Per ogni campo finito $\mathbb{F}_q$, il gruppo moltiplicativo $\mathbb{F}_q^*$ degli elementi non nulli di $\mathbb{F}_q$ è **ciclico**.

  - **Dimostrazione:** Per $q = 2$ si ha $\mathbb{F}_2^* = \{1\}$, che è banalmente ciclico; possiamo quindi supporre $q \ge 3$. Sia $h = q - 1$ l'ordine del gruppo $\mathbb{F}_q^*$, e sia:

    $$h = p_1^{r_1} p_2^{r_2} \cdots p_m^{r_m}$$

    la sua fattorizzazione in potenze di numeri primi distinti.
    1. Per ciascun $i$ con $1 \le i \le m$, il polinomio $x^{h/p_i} - 1$ possiede al massimo $h/p_i$ radici in $\mathbb{F}_q$. Poiché $h/p_i < h = |\mathbb{F}_q^*|$, esistono elementi non nulli in $\mathbb{F}_q$ che non sono radici di tale polinomio. Sia $a_i \in \mathbb{F}_q^*$ uno di questi elementi (quindi $a_i^{h/p_i} \neq 1$), e poniamo:

       $$b_i = a_i^{h / p_i^{r_i}}$$

    2. Si verifica che $b_i^{p_i^{r_i}} = a_i^h = 1$, per cui l'ordine di $b_i$ divide $p_i^{r_i}$ ed è dunque della forma $p_i^{s_i}$ con $0 \le s_i \le r_i$. D'altra parte, $b_i^{p_i^{r_i - 1}} = a_i^{h/p_i} \neq 1$, quindi l'ordine di $b_i$ è esattamente $p_i^{r_i}$.
    3. Affermiamo che il prodotto $b = b_1 b_2 \cdots b_m$ ha ordine esattamente $h$. Supponiamo per assurdo che l'ordine di $b$ sia un divisore proprio di $h$: esso deve allora dividere almeno uno degli $m$ interi $h/p_i$ ($1 \le i \le m$), diciamo senza perdita di generalità $h/p_1$. Allora:

       $$1 = b^{h/p_1} = b_1^{h/p_1} b_2^{h/p_1} \cdots b_m^{h/p_1}$$

       Per ogni $2 \le i \le m$, il fattore $p_i^{r_i}$ divide $h/p_1$, e perciò $b_i^{h/p_1} = 1$. Rimane dunque $b_1^{h/p_1} = 1$, il che implica che l'ordine di $b_1$ dovrebbe dividere $h/p_1$: impossibile, poiché $\operatorname{ord}(b_1) = p_1^{r_1}$ non divide $h/p_1$. Pertanto $\operatorname{ord}(b) = h = q - 1$, e $\mathbb{F}_q^*$ è un gruppo ciclico con generatore $b$. $\blacksquare$

- **Teorema 2.10 L&N:** Sia $\mathbb{F}_q$ un campo finito e sia $\mathbb{F}_r$ un campo di estensione finito di $\mathbb{F}_q$. Allora $\mathbb{F}_r$ è un'**estensione algebrica semplice** di $\mathbb{F}_q$, e ogni elemento primitivo di $\mathbb{F}_r$ può fungere da elemento definente (_defining element_) di $\mathbb{F}_r$ su $\mathbb{F}_q$.

  - **Dimostrazione:** Sia $\zeta$ un elemento primitivo di $\mathbb{F}_r$ (esistente per il **Teorema 2.8**). È ovvio che $\mathbb{F}_q(\zeta) \subseteq \mathbb{F}_r$. D'altro canto, il campo $\mathbb{F}_q(\zeta)$ contiene lo $0$ e tutte le potenze di $\zeta$, ossia tutti gli elementi di $\mathbb{F}_r$. Pertanto $\mathbb{F}_r = \mathbb{F}_q(\zeta)$, e poiché l'estensione è finita essa è automaticamente anche algebrica. $\blacksquare$

  - _Osservazione:_ In particolare, scegliendo $\mathbb{F}_q = \mathbb{F}_p$, ogni campo finito può essere visto come un'estensione algebrica semplice del proprio sottocampo primo.

- **Corollario 2.11 L&N (Esistenza di Polinomi Irriducibili di Ogni Grado):** Per ogni campo finito $\mathbb{F}_q$ e per ogni intero positivo $n$, esiste almeno un polinomio irriducibile in $\mathbb{F}_q[x]$ di grado $n$.

  - **Dimostrazione:** Sia $\mathbb{F}_r$ il campo di estensione di $\mathbb{F}_q$ di ordine $q^n$ (esistente per il **Teorema 2.5**), per cui $[\mathbb{F}_r : \mathbb{F}_q] = n$ (per il **Lemma 2.1**). Per il **Teorema 2.10** si ha $\mathbb{F}_r = \mathbb{F}_q(\zeta)$ per qualche elemento $\zeta \in \mathbb{F}_r$. Per le proprietà del polinomio minimo di un elemento algebrico, il polinomio minimo di $\zeta$ su $\mathbb{F}_q$ è irriducibile in $\mathbb{F}_q[x]$ e il suo grado coincide esattamente con il grado dell'estensione semplice $[\mathbb{F}_q(\zeta) : \mathbb{F}_q] = n$. $\blacksquare$


---

## A.5 Schema Riepilogativo (Mappa di Studio dell'Appendice A)

### 1. Gli Isomorfismi Principali

| Isomorfismo | Condizioni / Mappa | Significato pratico | Riferimento |
| :--- | :--- | :--- | :--- |
| $R_1 / \ker(\phi) \cong \phi(R_1)$ | $\phi : R_1 \to R_2$ omomorfismo di anelli | **Teorema Fondamentale dell'Omomorfismo**: il quoziente per il nucleo è isomorfo all'immagine. | Sez. A.3.3 (Teo. A.3.11) |
| $\mathbb{Z}/(n) \cong \mathbb{Z}_n$ | $\phi(a) = a \bmod n$, $\ker(\phi) = (n)$ | Le classi di resto modulo $(n)$ si identificano con i resti $\{0, \dots, n-1\}$. | Sez. A.3.3 (Es. A.3.12) |
| $\mathbb{Z}/(p) \cong \mathbb{Z}_p \cong \mathbb{F}_p$ | $p$ numero primo | Per $p$ primo l'anello è un **campo finito** di ordine $p$ (campo di Galois $\mathbb{F}_p$). | Sez. A.3.3, A.4.1 |
| $\mathbb{Z}_M \cong \mathbb{Z}_{m_1} \times \dots \times \mathbb{Z}_{m_r}$ | $M = \prod m_i$, $\gcd(m_i, m_j) = 1$ | **Teorema Cinese del Resto (CRT)**: $\chi(x) = (x \bmod m_1, \dots, x \bmod m_r)$ è invertibile. | Sez. A.3.4 (Teo. A.3.20) |
| $(\mathbb{Z}_p[x]/(f(x)), +) \cong (\mathbb{Z}_p)^k$ | $\deg(f) = k$ | **Isomorfismo additivo**: i polinomi di grado $< k$ si sommano come vettori di lunghezza $k$ in $\mathbb{Z}_p$. | Sez. A.4.5 |
| $K_{\text{primo}} \cong \mathbb{Z}_p \cong \mathbb{F}_p$ | $F$ campo finito di caratteristica $p$ | Ogni campo finito contiene una copia di $\mathbb{Z}_p$ ed è una sua estensione. | Sez. A.4.3 (Teo. A.4.9), A.4.6 |
| $F_1 \cong F_2 \cong \mathbb{F}_q$ | $|F_1| = |F_2| = q = p^k$ | **Unicità**: tutti i campi finiti dello stesso ordine sono isomorfi tra loro (e al campo di spezzamento di $x^q - x$ su $\mathbb{F}_p$). | Sez. A.4.5 (Es. A.4.15), A.4.6 (Teo. 2.5) |

---

### 2. Calcolo degli Ordini (Gruppi, Anelli, Campi ed Elementi)

| Struttura / Oggetto | Ordine (Cardinalità) | Note e formule rapide | Riferimento |
| :--- | :--- | :--- | :--- |
| Gruppo additivo $(\mathbb{Z}_n, +)$ | $n$ | Elementi $\{0, 1, \dots, n-1\}$. | Sez. A.2.1 |
| Gruppo delle unità $(\mathbb{Z}_n^*, \cdot)$ | $\phi(n)$ | $\phi(p) = p-1$; $\;\phi(p^k) = p^{k-1}(p-1)$; $\;\phi(pq) = (p-1)(q-1)$. | Sez. A.3.1 |
| Gruppo moltiplicativo $(\mathbb{Z}_p^*, \cdot)$ | $p - 1$ | Con $p$ primo: si esclude solo lo $0$. | Sez. A.4.1 |
| Campo finito $\mathbb{F}_q = \mathbb{Z}_p[x]/(f(x))$ | $q = p^k$ | $p$ primo, $f(x)$ irriducibile di grado $k$. | Sez. A.4.3 (Teo. A.4.11) |
| Gruppo moltiplicativo $\mathbb{F}_q^* = \mathbb{F}_q \setminus \{[0]\}$ | $q - 1 = p^k - 1$ | È **sempre ciclico** (Teo. 2.8). | Sez. A.4.1, A.4.6 |
| Estensione $F$ su sottocampo $K$ | $q^m$ | Con $|K| = q$ e grado $m = [F : K]$. | Sez. A.4.6 (Lemma 2.1) |
| Sottogruppo generato $\langle \alpha \rangle$ | $n = \operatorname{ord}(\alpha)$ | Per Lagrange, $n$ divide sempre $|G|$. | Sez. A.2.2, A.2.3 |
| Potenza $\alpha^k$ (con $\operatorname{ord}(\alpha) = n$) | $\dfrac{n}{\gcd(n, k)}$ | Se $q \mid n$, allora $\gamma = \alpha^{n/q}$ ha ordine esattamente $q$. | Sez. A.2.4 |
| Numero di generatori (elementi primitivi) | $\phi(n)$ | In un gruppo ciclico di ordine $n$; in $\mathbb{F}_q^*$ sono $\phi(q - 1)$. | Sez. A.2.4, A.4.6 |

---

### 3. Definizioni Fondamentali da Padroneggiare

- **Gruppi (Sez. A.2):** Gruppo e Gruppo Abeliano (4 + 1 assiomi), Sottogruppo, Ordine di un elemento ($\alpha^n = 1$), Gruppo Ciclico e Generatore / Elemento Primitivo.
- **Anelli e Quozienti (Sez. A.3):** Anello (commutativo, con identità), Unità ($R^*$), Ideale e Ideale Principale $(a)$, Classe di resto $[a] = a + J$, Anello Quoziente $R/J$, Omomorfismo, Kernel ($\ker \phi$) e Isomorfismo.
- **Campi e Polinomi (Sez. A.4):** Campo e Campo Finito, Dominio di Integrità (assenza di divisori dello zero), Polinomio Irriducibile, Sottocampo ed Estensione di campo, Campo di Spezzamento (*Splitting Field*), Caratteristica di un campo ($p \cdot 1 = 0$).

---

### 4. Teoremi con Dimostrazione più Importanti (Percorso Completo)

1. **Teorema 1.31 L&N (Sez. A.4.1):** *Ogni dominio di integrità finito è un campo.*
   - **Idea chiave:** i prodotti $aa_1, \dots, aa_n$ ($a \neq 0$) sono tutti distinti (perché non ci sono divisori dello zero), quindi esauriscono $R$ e uno di essi deve essere $e = 1$ (esistenza dell'inverso).
2. **Teorema 1.38 L&N / Es. A.4.2 (Sez. A.4.1):** *$\mathbb{Z}/(n)$ è un campo $\iff n$ è primo.*
   - **Idea chiave:** ($\Leftarrow$) se $p$ è primo, $p \mid ab \implies p \mid a$ o $p \mid b$, quindi è dominio di integrità finito $\implies$ campo (per Teo. 1.31); ($\Rightarrow$) se $n = n_1 n_2$ è composto, $[n_1][n_2] = [0]$ (divisori dello zero).
3. **Teorema A.4.9 Stinson (Sez. A.4.3):** *Esiste un campo finito di ordine $q \iff q = p^k$ ($p$ primo, $k \ge 1$).*
   - **Idea chiave:** ($\Rightarrow$) caratteristica $p$ deve essere prima (no divisori dello zero), $F$ è spazio vettoriale di dimensione $k$ su $\mathbb{Z}_p \implies |F| = p^k$; ($\Leftarrow$) $\mathbb{Z}_p$ per $k=1$, $\mathbb{Z}_p[x]/(f(x))$ per $k \ge 2$.
4. **Teorema 1.61 L&N / A.4.11 Stinson (Sez. A.4.3):** *Se $f(x) \in \mathbb{Z}_p[x]$ è irriducibile di grado $k$, allora $\mathbb{Z}_p[x]/(f(x))$ è un campo di ordine $p^k$.*
   - **Idea chiave:** (1) divisione euclidea $\implies$ resti di grado $< k \implies p^k$ classi; (2) $f$ irriducibile $\implies \gcd(a, f) = 1 \implies$ Bézout $sf + ta = 1 \implies [t] = [a]^{-1}$.
5. **Lemmi 2.1, 2.3 e 2.4 L&N (Sez. A.4.6):**
   - **Lemma 2.1:** $|F| = q^m$ con $m = [F:K]$ (spazio vettoriale su $K$).
   - **Lemma 2.3:** $a^q = a$ per ogni $a \in \mathbb{F}_q$ (da Lagrange su $F^*$ di ordine $q-1$).
   - **Lemma 2.4:** $x^q - x = \prod_{a \in F} (x - a)$ e $F$ è campo di spezzamento di $x^q - x$ su $K$.
6. **Teorema 2.5 L&N (Sez. A.4.6):** *Esistenza e Unicità dei campi finiti di ordine $q = p^n$.*
   - **Idea chiave:** *Esistenza:* campo di spezzamento $F$ di $x^q - x$ su $\mathbb{F}_p$; derivata $(x^q - x)' = -1 \implies q$ radici distinte; l'insieme delle radici $S$ è un sottocampo $\implies F = S$ ha $q$ elementi. *Unicità:* per Lemma 2.4 ogni campo di ordine $q$ è campo di spezzamento di $x^q - x$ su $\mathbb{F}_p$, unico a meno di isomorfismo (Teo. 1.91).
7. **Teorema 2.6 L&N (Sez. A.4.6):** *Criterio dei Sottocampi ($\mathbb{F}_{p^m} \subseteq \mathbb{F}_{p^n} \iff m \mid n$, e tale sottocampo è unico).*
   - **Idea chiave:** ($\Rightarrow$) dal Lemma 2.1; ($\Leftarrow$) $m \mid n \implies (p^m - 1) \mid (p^n - 1) \implies (x^{p^m} - x) \mid (x^{p^n} - x)$, quindi tutte le radici stanno già in $\mathbb{F}_{p^n}$.
8. **Teorema 2.8 L&N (Sez. A.4.6):** *Il gruppo moltiplicativo $\mathbb{F}_q^*$ è ciclico.*
   - **Idea chiave:** si fattorizza $h = q - 1 = \prod p_i^{r_i}$, si costruisce per ogni fattore un elemento $b_i$ di ordine esatto $p_i^{r_i}$, e il prodotto $b = b_1 \cdots b_m$ ha ordine esattamente $h = q - 1$.
9. **Teorema 2.10 e Corollario 2.11 L&N (Sez. A.4.6):** *Ogni estensione finita $\mathbb{F}_r / \mathbb{F}_q$ è semplice ($\mathbb{F}_r = \mathbb{F}_q(\zeta)$ con $\zeta$ primitivo) ed esiste almeno un polinomio irriducibile di ogni grado $n$ in $\mathbb{F}_q[x]$.*
   - **Idea chiave:** il polinomio minimo di $\zeta$ su $\mathbb{F}_q$ è irriducibile di grado $[\mathbb{F}_q(\zeta) : \mathbb{F}_q] = n$.