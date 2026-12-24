# Capitolo 5: Funzioni di Hash e Autenticazione dei Messaggi

Nei capitoli precedenti abbiamo studiato i crittosistemi a chiave segreta, il cui obiettivo è garantire la confidenzialità (_secrecy_). Tuttavia, la sola cifratura non protegge l'**integrità dei dati** (_data integrity_) né la **message authentication** (autenticazione dei messaggi) contro un avversario attivo.

## 5.1 Hash Functions and Data Integrity (Funzioni di Hash e Integrità dei Dati)

Una **cryptographic hash function** può essere utilizzata per fornire **data integrity**. Prende in input un messaggio di lunghezza arbitraria e produce in output un valore di lunghezza fissa (e ridotta) chiamato **message digest**.

Le funzioni di hash si dividono in due tipologie:

- **Keyed hash functions (Funzioni di hash con chiave):** Utilizzano una chiave segreta $K$; una _keyed hash function_ viene utilizzata come **message authentication code** (**MAC**).
- **Unkeyed hash functions (Funzioni di hash senza chiave):** Non utilizzano alcuna chiave segreta. Quando nel seguito si usa il termine **hash function** senza ulteriori specificazioni, ci si riferisce sempre a una **unkeyed hash function**.

### 5.1.1 Definizione Formale di Hash Family

> [!abstract] Definition 5.1: Hash Family
> Una **hash family** è una 4-tupla $(\mathcal{X}, \mathcal{Y}, \mathcal{K}, \mathcal{H})$, dove sono soddisfatte le seguenti condizioni:
>
> 1. $\mathcal{X}$ è un insieme di possibili **messages** (messaggi).
> 2. $\mathcal{Y}$ è un insieme finito di possibili **message digests** (o **authentication tags**).
> 3. $\mathcal{K}$, il **keyspace**, è un insieme finito di possibili **keys** (chiavi).
> 4. Per ogni $K \in \mathcal{K}$, esiste una **hash function** $h_K \in \mathcal{H}$. Ciascuna $h_K : \mathcal{X} \to \mathcal{Y}$ è una funzione.

- **Compression Function e Notazione $(N, M)$-hash family:**
    - $\mathcal{X}$ può essere un insieme finito oppure infinito; $\mathcal{Y}$ è sempre un insieme finito.
    - Se $\mathcal{X}$ è un insieme finito, allora una hash function è spesso chiamata una **compression function** (funzione di compressione), e assumiamo sempre che $\vert\mathcal{X}\vert \ge \vert\mathcal{Y}\vert$; in effetti, nella maggior parte dei casi pratici si richiede almeno $\vert\mathcal{X}\vert \ge 2\vert\mathcal{Y}\vert$.
    - Se $\vert\mathcal{X}\vert = N$ e $\vert\mathcal{Y}\vert = M$, la _hash family_ è detta una **$(N, M)$-hash family**.
    - Una **unkeyed hash function** è semplicemente una _hash family_ in cui esiste una sola chiave possibile, ovvero **$\vert\mathcal{K}\vert = 1$** (scriveremo in tal caso semplicemente $h : \mathcal{X} \to \mathcal{Y}$).

### 5.1.2 Come Verificare la Data Integrity (MAC vs Unkeyed Hash Function)

Supponiamo che Alice trasmetta un messaggio $x \in \mathcal{X}$ a Bob su un canale non sicuro e voglia permettere a Bob di verificare che $x$ non sia stato modificato:

1. **Con una Keyed Hash Function (MAC):**
    - Alice e Bob condividono una chiave segreta $K \in \mathcal{K}$.
    - Quando Alice trasmette $x$, calcola l'**authentication tag** (o message digest) $y = h_K(x)$ e invia la coppia $(x, y)$ sul canale.
    - Quando Bob riceve una coppia $(x, y)$, può verificare la validità del tag controllando se $y = h_K(x)$.
    - Se questa condizione è soddisfatta, Bob accetta $(x, y)$ come **valid** (valida); altrimenti la rifiuta come **invalid** (invalida).
    - Se un avversario (Oscar) sostituisce $x$ con $x'$ o modifica $y$ in $y'$ senza conoscere la chiave $K$, non sarà in grado di produrre una coppia valida $(x', y')$ tale che $y' = h_K(x')$.
2. **Con una Unkeyed Hash Function ($h : \mathcal{X} \to \mathcal{Y}$):**
    - Se non c'è una chiave segreta, perché un avversario non può semplicemente sostituire $x$ con un nuovo messaggio $x'$ e calcolare lui stesso il corrispondente message digest $y' = h(x')$ (dato che $h$ è pubblica)?
    - Effettivamente, se sia $x$ che $y = h(x)$ venissero trasmessi su un canale non protetto senza chiave, chiunque potrebbe sostituire $(x, y)$ con $(x', h(x'))$.
    - Pertanto, una **unkeyed hash function** viene utilizzata in scenari in cui il _message digest_ $y = h(x)$ è protetto in altro modo:
        - Ad esempio all'interno di un **signature scheme** (schema di firma digitale): Alice calcola il _message digest_ $y = h(x)$ e firma digitalmente soltanto $y$ con la sua chiave privata.
        - Oppure quando l'utente calcola $y = h(x)$ di un file e memorizza $y$ in un'area sicura per verificare in seguito che il file $x$ non sia stato alterato.
        - Oppure combinandola con una chiave segreta per costruire un MAC (come in **HMAC**, Sezione 5.5.1).

## 5.2 Security of Hash Functions (Sicurezza delle Funzioni di Hash)

Consideriamo una **unkeyed hash function** $h : \mathcal{X} \to \mathcal{Y}$. Tipicamente il dominio è $\mathcal{X} = \{0, 1\}^*$ (stringhe binarie di lunghezza arbitraria) e il codominio è $\mathcal{Y} = \{0, 1\}^m$ per un certo intero positivo $m$ (quindi $\vert\mathcal{Y}\vert = M = 2^m$).

Poiché $\vert\mathcal{X}\vert > \vert\mathcal{Y}\vert$, la funzione $h$ non può essere iniettiva: devono necessariamente esistere coppie di input distinti $x \neq x'$ tali che $h(x) = h(x')$. Una tale coppia è chiamata una **collision** (collisione). Affinché una funzione di hash sia sicura per gli usi crittografici, chiediamo che i seguenti **tre problemi** siano difficili da risolvere:

### The Three Hash Function Problems

> [!abstract] Problem 5.1: Preimage
> - **Instance (Istanza):** Una hash function $h : \mathcal{X} \to \mathcal{Y}$ e un elemento $y \in \mathcal{Y}$.
> - **Find (Trovare):** Un elemento $x \in \mathcal{X}$ tale che $h(x) = y$.

- Dato un message digest $y$, un elemento $x$ tale che $h(x) = y$ è chiamato una **preimage** di $y$.
- Una funzione di hash per la quale il problema **Preimage** non può essere risolto efficientemente è spesso chiamata **one-way** (unidirezionale) oppure **preimage resistant**.

> [!abstract] Problem 5.2: Second Preimage
> - **Instance (Istanza):** Una hash function $h : \mathcal{X} \to \mathcal{Y}$ e un elemento $x \in \mathcal{X}$.
> - **Find (Trovare):** Un elemento $x' \in \mathcal{X}$ tale che $x' \neq x$ e $h(x') = h(x)$.

- Una funzione di hash per la quale il problema **Second Preimage** non può essere risolto efficientemente è spesso chiamata **second preimage resistant**.

> [!abstract] Problem 5.3: Collision
> - **Instance (Istanza):** Una hash function $h : \mathcal{X} \to \mathcal{Y}$.
> - **Find (Trovare):** Due elementi $x, x' \in \mathcal{X}$ tali che $x' \neq x$ e $h(x') = h(x)$.

- Una funzione di hash per la quale il problema **Collision** non può essere risolto efficientemente è spesso chiamata **collision resistant**.
- _(Nota applicativa sulle firme digitali):_ Se Alice firma un messaggio $x$ firmando digitalmente il message digest $h(x)$, e Oscar riesce a risolvere **Second Preimage** trovando $x' \neq x$ con $h(x') = h(x)$, allora Oscar può spacciare la firma di Alice su $h(x)$ come una firma valida sul messaggio falso $x'$ (**forgery**). Inoltre, se Oscar riesce a risolvere **Collision** trovando in anticipo due messaggi $x \neq x'$ con $h(x) = h(x')$, può convincere Alice a firmare il messaggio $x$ (scelto da Oscar) e poi trasferire quella firma sul messaggio $x'$.

### 5.2.1 The Random Oracle Model (Il Modello dell'Oracolo Casuale)

#### Nozione di Funzione di Hash "Ideale"

Prima di analizzare formalmente la difficoltà dei tre problemi, chiariamo cosa intendiamo per **funzione di hash ideale** (o ben progettata):

- Una funzione di hash $h$ è "ideale" se **l'unico modo efficiente per determinare il valore** $h(x)$ **per un dato input** $x$ **consiste nel valutare effettivamente la funzione** $h$ **su** $x$, e questo deve rimanere vero anche se sono già stati calcolati molti altri valori $h(x_1), h(x_2), \dots$ in precedenza.
- **Controesempio (Funzione di Hash Lineare):** Per capire quando questa proprietà _non_ vale, consideriamo una funzione di hash lineare $h : \mathbb{Z}_n \times \mathbb{Z}_n \to \mathbb{Z}_n$ definita come:
    $$h(x, y) = ax + by \bmod n$$
    dove $a, b \in \mathbb{Z}_n$ e $n \ge 2$. Supponiamo di conoscere il valore di $h$ in appena due punti: $h(x_1, y_1) = z_1$ e $h(x_2, y_2) = z_2$. Allora, per qualsiasi scelta di $r, s \in \mathbb{Z}_n$, vale:
    $$\begin{aligned}
    h(rx_1 + sx_2 \bmod n,\; ry_1 + sy_2 \bmod n) &= a(rx_1 + sx_2) + b(ry_1 + sy_2) \bmod n \\
    &= r(ax_1 + by_1) + s(ax_2 + by_2) \bmod n \\
    &= r\,h(x_1, y_1) + s\,h(x_2, y_2) \bmod n
    \end{aligned}$$
    In questo modo, conoscendo l'output in soli due punti, è possibile ricavare il valore di $h$ in moltissimi altri punti **senza mai valutare** $h$ (e senza neppure conoscere le costanti $a$ e $b$). Una funzione del genere è l'opposto di una funzione di hash ideale.

#### Formalizzazione tramite il Random Oracle Model (ROM)

Il **random oracle model** fornisce il **modello matematico** di una funzione di hash "ideale", e valuta la massima sicurezza teorica raggiungibile rispetto ai problemi **Preimage**, **Second Preimage** e **Collision**:

- Denotiamo con $\mathcal{F}^{\mathcal{X}, \mathcal{Y}}$ l'insieme di tutte le funzioni da $\mathcal{X}$ a $\mathcal{Y}$. Se $\vert\mathcal{X}\vert = N$ e $\vert\mathcal{Y}\vert = M$, allora $\vert\mathcal{F}^{\mathcal{X}, \mathcal{Y}}\vert = M^N$.
- Nel **random oracle model**, si assume che una hash function $h \in \mathcal{F}^{\mathcal{X}, \mathcal{Y}}$ sia scelta **uniformemente in modo aleatorio**, e che ci sia permesso accedere a $h$ **unicamente tramite un oracle** (oracolo):
    - Non ci viene data una formula o un algoritmo per calcolare i valori della funzione $h$.
    - Possiamo invece specificare un qualsiasi input $x \in \mathcal{X}$ e chiedere all'oracolo di fornirci il corrispondente output $y = h(x)$.
    - Sebbene un vero oracolo casuale non esista nella realtà, si spera che una funzione di hash reale ben progettata si "comporti" come un oracolo casuale (cioè non ammetta attacchi più efficienti di quelli possibili nel ROM).

> [!important] Theorem 5.1: Independence Theorem
> Supponiamo che una hash function $h \in \mathcal{F}^{\mathcal{X}, \mathcal{Y}}$ sia scelta uniformemente a caso, e sia $\mathcal{X}_0 \subseteq \mathcal{X}$. Supponiamo che i valori $h(x)$ siano stati determinati (interrogando l'oracolo per $h$) se e solo se $x \in \mathcal{X}_0$. Allora:
> $$\Pr[h(x) = y] = \frac{1}{M}$$
> per tutti gli $x \in \mathcal{X} \setminus \mathcal{X}_0$ e tutti gli $y \in \mathcal{Y}$. Inoltre, le probabilità $\Pr[h(x) = y]$ sono **indipendenti** per tutti gli $x \in \mathcal{X} \setminus \mathcal{X}_0$.

- **Definizione di $(\varepsilon, Q)$-algorithm:** Nel _random oracle model_, misuriamo la complessità di un algoritmo contando il numero di **oracle queries** $Q$ che esso effettua. Un algoritmo randomizzato (**randomized algorithm**, nello specifico di tipo _Las Vegas_) che effettua al massimo $Q$ query all'oracolo e risolve un dato problema con probabilità di successo nel caso medio (**success probability**) $\varepsilon$ viene chiamato un **$(\varepsilon, Q)$-algorithm**.

### 5.2.2 Analisi di `Find-Preimage`, `Find-Second-Preimage` e `Find-Collision` nel ROM

#### 1. Algoritmo per `Preimage` (Algorithm 5.1)

> [!abstract] Algorithm 5.1: `Find-Preimage`$(h, y, Q)$
> 1. Scegliere qualsiasi sottoinsieme $\mathcal{X}_0 \subseteq \mathcal{X}$ di cardinalità $\vert\mathcal{X}_0\vert = Q$.
> 2. **for each** $x \in \mathcal{X}_0$ **do** $\quad$ **if** $h(x) = y$ **then** $\quad \quad$ **return** ($x$)
> 3. **return** (_failure_)

> [!important] Theorem 5.2
> Per qualsiasi $\mathcal{X}_0 \subseteq \mathcal{X}$ con $\vert\mathcal{X}_0\vert = Q$, la probabilità di successo nel caso medio (_average-case success probability_) dell'Algorithm 5.1 (`Find-Preimage`) è:
> $$\varepsilon = 1 - \left(1 - \frac{1}{M}\right)^Q.$$

**Dimostrazione:** Sia $y \in \mathcal{Y}$ fissato. Poniamo $\mathcal{X}_0 = \{x_1, \dots, x_Q\}$. Per $1 \le i \le Q$, denotiamo con $E_i$ l'evento «$h(x_i) = y$». Dal Theorem 5.1 segue che gli eventi $E_i$ sono indipendenti (il calcolo di y non dipende dalle y precedenti), e che $\Pr[E_i] = 1/M$ per tutti gli $1 \le i \le Q$. Pertanto $\Pr[E_i^c] = 1 - 1/M$ per tutti gli $1 \le i \le Q$, dove $E_i^c$ denota il complemento dell'evento $E_i$ (cioè l'evento «$h(x_i) \neq y$»).

Dunque vale:

$$\begin{aligned}
\Pr[E_1 \lor E_2 \lor \dots \lor E_Q] &= 1 - \Pr[E_1^c \land E_2^c \land \dots \land E_Q^c] \\
&= 1 - \left(1 - \frac{1}{M}\right)^Q,
\end{aligned}$$

dove «$\lor$» denota l'«or» logico e «$\land$» denota l'«and» logico di eventi.

La probabilità di successo dell'Algorithm 5.1, per qualsiasi $y$ fissato, è costante. Pertanto, anche la probabilità di successo mediata su tutti gli $y \in \mathcal{Y}$ è identica. $\blacksquare$

#### 2. Algoritmo per `Second Preimage` (Algorithm 5.2)

> [!abstract] Algorithm 5.2: `Find-Second-Preimage`$(h, x, Q)$
> 1. Calcolare $y = h(x)$ _(1ª query all'oracolo)_.
> 2. Scegliere qualsiasi sottoinsieme $\mathcal{X}_0 \subseteq \mathcal{X} \setminus \{x\}$ di cardinalità $\vert\mathcal{X}_0\vert = Q - 1$.
> 3. **for each** $x_0 \in \mathcal{X}_0$ **do** $\quad$ **if** $h(x_0) = y$ **then** $\quad \quad$ **return** ($x_0$)
> 4. **return** (_failure_)

> [!important] Theorem 5.3
> Per qualsiasi $\mathcal{X}_0 \subseteq \mathcal{X} \setminus \{x\}$ con $\vert\mathcal{X}_0\vert = Q - 1$, la probabilità di successo dell'Algorithm 5.2 (`Find-Second-Preimage`) è:
> $$\varepsilon = 1 - \left(1 - \frac{1}{M}\right)^{Q - 1}.$$

_(Nota del libro: l'analisi è analoga a quella del Theorem 5.2; l'unica differenza è che si richiede una valutazione «extra» di $h$ per calcolare $y = h(x)$ per il valore di input $x$.)_

#### 3. Algoritmo per `Collision` (Algorithm 5.3) e Birthday Attack

> [!abstract] Algorithm 5.3: `Find-Collision`$(h, Q)$
> 1. Scegliere qualsiasi sottoinsieme $\mathcal{X}_0 \subseteq \mathcal{X}$ di cardinalità $|\mathcal{X}_0| = Q$.
> 2. **for each** $x \in \mathcal{X}_0$ **do** $\quad y_x \leftarrow h(x)$
> 3. **if** $y_x = y_{x'}$ per qualche coppia $x \neq x'$ **then** $\quad$ **return** $(x, x')$
> 4. **else** **return** (_failure_)

- **Analisi di `Find-Collision` e Birthday Paradox:**
    Denotiamo gli elementi di $\mathcal{X}_0$ con $x_1, \dots, x_Q$. Sia $E_i$ l'evento che $y_{x_i} \notin \{y_{x_1}, \dots, y_{x_{i-1}}\}$.
    - $\Pr[E_1] = 1$.
    - Condizionatamente a $E_1 \land \dots \land E_{i-1}$ (cioè al fatto che i primi $i-1$ valori siano tutti distinti), per il Theorem 5.1 si ha $\Pr[E_i \mid E_1 \land \dots \land E_{i-1}] = \frac{M - (i - 1)}{M} = 1 - \frac{i - 1}{M}$.
    - Pertanto, la probabilità di non trovare alcuna collisione è $\prod_{i=1}^{Q-1} \left(1 - \frac{i}{M}\right)$, e la probabilità di successo $\varepsilon$ di `Find-Collision` è:
        $$\varepsilon = 1 - \prod_{i=1}^{Q-1} \left(1 - \frac{i}{M}\right)$$
    - Usando l'approssimazione $1 - t \approx e^{-t}$ per piccoli valori di $t$ e la somma $\sum_{i=1}^{Q-1} i = \frac{Q(Q-1)}{2}$, si ottiene:
        $$1 - \varepsilon \approx \prod_{i=1}^{Q-1} e^{-i/M} = e^{-\frac{Q(Q-1)}{2M}} \quad \Longrightarrow \quad \varepsilon \approx 1 - e^{-\frac{Q(Q-1)}{2M}}$$
    - Risolvendo rispetto a $Q$ (ed effettuando l'approssimazione $Q^2 - Q \approx Q^2$), troviamo il numero di query $Q$ necessarie per ottenere una probabilità di successo $\varepsilon$:
        $$Q \approx \sqrt{2M \ln\left(\frac{1}{1 - \varepsilon}\right)}$$
    - Prendendo $\varepsilon = \frac{1}{2}$, questa formula fornisce:
        $$Q \approx \sqrt{2 \ln 2 \cdot M} \approx 1.17 \sqrt{M}$$

- **Il Birthday Paradox e il Birthday Attack:**
    - Se $M = 365$ (giorni dell'anno) e $\varepsilon = 1/2$, la formula dà $Q \approx 1.17 \sqrt{365} \approx 22.3$ (per $Q = 23$ persone, la probabilità esatta di avere almeno due persone con lo stesso compleanno è $\varepsilon \approx 0.507$). Questo fenomeno è noto come **birthday paradox**.
    - Nel contesto delle funzioni di hash, l'Algorithm 5.3 è chiamato **birthday attack**. Se una funzione di hash ha un _message digest_ di $m$ bit ($M = 2^m$), il _birthday attack_ trova una collisione con probabilità $1/2$ utilizzando appena $\approx 2^{m/2}$ query ($Q = \Theta(\sqrt{M})$), motivo per cui il numero di bit $m$ dell'output di una hash function deve essere almeno il doppio rispetto alla lunghezza della chiave di un block cipher per garantire lo stesso livello di sicurezza contro attacchi di ricerca esaustiva.

### 5.2.3 Comparison of Security Criteria (Confronto tra i Criteri di Sicurezza)

Nel _random oracle model_ abbiamo visto che risolvere **Collision** è più facile che risolvere **Preimage** o **Second Preimage**. È interessante studiare la difficoltà relativa di questi tre problemi utilizzando la tecnica standard delle **riduzioni**.

#### Cos'è una Riduzione

L'idea di base di una **riduzione** consiste nell'utilizzare un ipotetico algoritmo — detto **oracolo** (_oracle_) — che risolve un primo problema come _subroutine_ all'interno di un algoritmo per risolvere un secondo problema:

- In questa situazione si dice che abbiamo una riduzione **dal** secondo problema **al** primo problema. Se disponiamo di un algoritmo concreto che risolve il primo problema, possiamo usarlo al posto dell'oracolo per ottenere un algoritmo che risolve il secondo.
- Formalmente, per descrivere una riduzione da un problema $\Pi_2$ a un altro problema $\Pi_1$, assumiamo l'esistenza di un oracolo che risolve $\Pi_1$ e lo usiamo all'interno di un algoritmo (efficiente) per risolvere $\Pi_2$:
    - Informalmente, l'esistenza di tale riduzione mostra che **se siamo in grado di risolvere $\Pi_1$, allora siamo in grado di risolvere $\Pi_2$**; ciò stabilisce che risolvere $\Pi_2$ **non è più difficile** che risolvere $\Pi_1$.
    - **Contronominale (_contrapositive_):** equivalentemente, **se è infattibile risolvere $\Pi_2$, allora è infattibile risolvere $\Pi_1$**.

#### 1. Riduzione da `Collision` a `Second Preimage` (Algorithm 5.4)

Mostriamo innanzitutto una riduzione da **Collision** ($\Pi_2$) a **Second Preimage** ($\Pi_1$). Supponiamo di disporre di un oracolo **`Oracle-2nd-Preimage`** che risolve il problema **Second Preimage** per una fissata funzione di hash $h$:

> [!abstract] Algorithm 5.4: `Collision-To-Second-Preimage`$(h)$
> **External** `Oracle-2nd-Preimage`
>
> 1. Scegliere $x \in \mathcal{X}$ uniformemente a caso.
> 2. **if** $\text{Oracle-2nd-Preimage}(h, x)$ restituisce $x'$ **then** $\quad$ **return** $(x, x')$
> 3. **else** $\quad$ **return** (_failure_)

> [!important] Analisi dell'Algorithm 5.4 (Riduzione `Collision` $\to$ `Second Preimage`)
> Supponiamo che `Oracle-2nd-Preimage` sia un $(\varepsilon, Q)$-algorithm che risolve **Second Preimage** per una particolare funzione di hash fissata $h : \mathcal{X} \to \mathcal{Y}$. Allora `Collision-To-Second-Preimage` è un $(\varepsilon, Q)$-algorithm che risolve **Collision** per la stessa funzione di hash $h$.

- **Dimostrazione / Analisi:**
    - Se `Oracle-2nd-Preimage` restituisce un valore $x'$ sull'input $(h, x)$, allora deve necessariamente valere $x' \neq x$ (e $h(x') = h(x)$), poiché `Oracle-2nd-Preimage` è assunto essere un algoritmo di tipo **Las Vegas** (cioè non restituisce mai risposte errate).
    - Di conseguenza, la coppia $(x, x')$ restituita è sempre una collisione valida: se possiamo risolvere **Second Preimage** con probabilità $\varepsilon$ usando $Q$ query, allora possiamo risolvere **Collision** esattamente con la stessa probabilità $\varepsilon$ e le stesse $Q$ query.
    - Questa riduzione **non fa alcuna assunzione sulla funzione di hash $h$**.
    - **Conseguenza (per contronominale):** se $h$ è _collision resistant_ (è infattibile risolvere **Collision**), allora $h$ è necessariamente anche _second preimage resistant_ (è infattibile risolvere **Second Preimage**).

#### 2. Riduzione da `Collision` a `Preimage` (Algorithm 5.5 & Theorem 5.4)

Supponiamo ora di disporre di un oracolo **`Oracle-Preimage`** che risolve il problema **Preimage** per una funzione di hash $h : \mathcal{X} \to \mathcal{Y}$ con $|\mathcal{X}|$ finito e $|\mathcal{X}| \ge 2|\mathcal{Y}|$:

> [!abstract] Algorithm 5.5: `Collision-To-Preimage`$(h)$
> **External** `Oracle-Preimage`
>
> 1. Scegliere $x \in \mathcal{X}$ uniformemente a caso.
> 2. Calcolare $y = h(x)$.
> 3. **if** $\text{Oracle-Preimage}(h, y)$ restituisce $x'$ **and** $x' \neq x$ **then** $\quad$ **return** $(x, x')$
> 4. **else** $\quad$ **return** (_failure_)

> [!important] Theorem 5.4
> Supponiamo che $h : \mathcal{X} \to \mathcal{Y}$ sia una hash function in cui $|\mathcal{X}|$ e $|\mathcal{Y}|$ sono finiti e $|\mathcal{X}| \ge 2|\mathcal{Y}|$. Supponiamo che esista un $(1, Q)$-algorithm `Oracle-Preimage` che risolve il problema **Preimage** per $h$. Allora `Collision-To-Preimage` è un $(1/2, Q+1)$-algorithm che risolve il problema **Collision** per $h$.

- **Dimostrazione del Theorem 5.4:**
    1. Poniamo $|\mathcal{X}| = N$ e $|\mathcal{Y}| = M$, con $N \ge 2M$. Per ogni $y \in \mathcal{Y}$, definiamo $h^{-1}(y) = \{x \in \mathcal{X} : h(x) = y\}$ e poniamo $c_y = |h^{-1}(y)|$.
    2. Sia $\mathcal{Y}_0 = \{y \in \mathcal{Y} : c_y > 0\}$ l'insieme degli elementi di $\mathcal{Y}$ che hanno almeno una preimmagine (ovvero l'immagine di $h$). Chiaramente $|\mathcal{Y}_0| \le M$ e $\sum_{y \in \mathcal{Y}_0} c_y = N$.
    3. Quando $x \in \mathcal{X}$ viene scelto uniformemente a caso al passo 1 e si calcola $y = h(x)$, l'elemento $y$ appartiene a $\mathcal{Y}_0$, e poiché per ipotesi `Oracle-Preimage` è un $(1, Q)$-algorithm (ha probabilità di successo $1$ su ogni $y \in \mathcal{Y}_0$), `Oracle-Preimage`$(h, y)$ restituirà certamente un qualche elemento $x' \in h^{-1}(y)$.
    4. L'Algorithm 5.5 ha successo se e solo se $x' \neq x$. Anche se `Oracle-Preimage` è un algoritmo deterministico che per un dato $y$ restituisce sempre lo stesso identico elemento $x' \in h^{-1}(y)$, condizionatamente all'evento $h(x) = y$, l'elemento $x$ scelto al passo 1 può essere con uguale probabilità uno qualsiasi dei $c_y$ elementi in $h^{-1}(y)$. Pertanto:
        $$\Pr[x \neq x' \mid h(x) = y] = \frac{c_y - 1}{c_y}$$
    5. Poiché $\Pr[h(x) = y] = \frac{c_y}{N}$, calcoliamo la probabilità complessiva di successo sommando su tutti gli $y \in \mathcal{Y}_0$:
        $$\begin{aligned}
        \Pr[\text{success}] &= \sum_{y \in \mathcal{Y}_0} \Pr[h(x) = y] \cdot \Pr[x \neq x' \mid h(x) = y] \\
        &= \sum_{y \in \mathcal{Y}_0} \frac{c_y}{N} \left(\frac{c_y - 1}{c_y}\right) \\
        &= \frac{1}{N} \sum_{y \in \mathcal{Y}_0} (c_y - 1) \\
        &= \frac{N - |\mathcal{Y}_0|}{N} \ge \frac{N - M}{N} = 1 - \frac{M}{N} \ge \frac{1}{2}
        \end{aligned}$$
        poiché $N \ge 2M$. Il numero totale di valutazioni di $h$ è $Q + 1$ (le $Q$ query di `Oracle-Preimage` più $1$ query per calcolare $y = h(x)$ al passo 2). $\blacksquare$

## 5.3 Iterated Hash Functions (Funzioni di Hash Iterate)

Finora abbiamo considerato funzioni di hash con dominio finito (ovvero le **compression functions**). Vediamo ora una tecnica in cui una funzione di compressione, indicata con `compress`, può essere estesa per costruire una funzione di hash $h$ con **dominio infinito**. Una funzione di hash costruita con questo metodo è chiamata **iterated hash function**.

In questa costruzione restringiamo l'attenzione a funzioni i cui input e output sono **bitstrings** (stringhe composte da `0` e `1`):
- Denotiamo con $|x|$ la lunghezza in bit di una stringa $x$.
- Denotiamo con $x \parallel y$ la **concatenazione** delle due *bitstrings* $x$ e $y$.

### Costruzione Generica di una Iterated Hash Function

Supponiamo di avere una funzione di compressione:

$$\text{compress} : \{0, 1\}^{m+t} \to \{0, 1\}^m \quad (\text{con } t \ge 1)$$

A partire da `compress`, costruiamo una **iterated hash function** definita su tutte le stringhe binarie di lunghezza almeno $m + t + 1$:

$$h : \bigcup_{i = m + t + 1}^{\infty} \{0, 1\}^i \to \{0, 1\}^\ell$$

> [!abstract] I Tre Passi di Valutazione di una Iterated Hash Function
>
> 1. **Preprocessing step (Preprocessamento):**
>    Dato un messaggio di input $x$ con $|x| \ge m + t + 1$, si costruisce tramite un algoritmo pubblico una stringa $y$ la cui lunghezza sia un multiplo di $t$, ovvero $|y| \equiv 0 \pmod t$. Si suddivide poi $y$ in $r$ blocchi ciascuno di lunghezza $t$ bit:
>    $$y = y_1 \parallel y_2 \parallel \cdots \parallel y_r \quad \text{con } |y_i| = t \text{ per } 1 \le i \le r$$
>
> 2. **Processing step (Elaborazione iterativa):**
>    Sia **$IV \in \{0, 1\}^m$** un **initial value** (valore iniziale) pubblico di lunghezza $m$ bit. Si calcolano iterativamente gli stati intermedi $z_0, z_1, \dots, z_r \in \{0, 1\}^m$ applicando `compress` a ciascun blocco $y_i$ concatenato con lo stato precedente (illustrato nella **Figure 5.1** del libro):
>    $$\begin{aligned}
>    z_0 &\leftarrow IV \\
>    z_1 &\leftarrow \text{compress}(z_0 \parallel y_1) \\
>    z_2 &\leftarrow \text{compress}(z_1 \parallel y_2) \\
>    &\;\;\vdots \\
>    z_r &\leftarrow \text{compress}(z_{r-1} \parallel y_r)
>    \end{aligned}$$
>
> 3. **Output transformation (Trasformazione finale):**
>    Sia $g : \{0, 1\}^m \to \{0, 1\}^\ell$ una funzione pubblica. Il *message digest* finale è definito come:
>    $$h(x) = g(z_r)$$

- **Osservazione (*Remark*):** La **output transformation** è **opzionale**. Se non si desidera applicare alcuna trasformazione finale, si definisce semplicemente:
  $$h(x) = z_r$$
  (in questo caso la lunghezza dell'output coincide con $m$, ovvero $\ell = m$).

### Padding Function e Requisito di Iniettività

Un **preprocessing step** molto utilizzato costruisce la stringa $y$ nella forma:

$$y = x \parallel \text{pad}(x)$$

dove $\text{pad}(x)$ è generata a partire da $x$ tramite una **padding function**: tipicamente questa incorpora il valore della lunghezza $|x|$ e aggiunge bit extra (ad esempio zeri) in modo che la stringa risultante $y$ abbia una lunghezza multipla di $t$.

> [!important] Requisito di Iniettività del Preprocessing Step
> Il *preprocessing step* deve garantire che la mappa $x \mapsto y$ sia **iniettiva** (*one-to-one*).
> - **Perché è necessario:** se la mappa $x \mapsto y$ non fosse iniettiva, sarebbe possibile trovare due input distinti $x \neq x'$ che producono la stessa stringa preprocessata $y = y'$. Di conseguenza si avrebbe automaticamente $h(x) = h(x')$, e la funzione $h$ **non sarebbe collision resistant**.
> - Proprio a causa della proprietà di iniettività richiesta, vale necessariamente $|y| = rt \ge |x|$.

- **Nota pratica:** Molte funzioni di hash utilizzate nella pratica (come MD5, SHA-1 e la famiglia SHA-2) sono *iterated hash functions* ottenute come casi particolari di questa costruzione generica; in particolare, la **costruzione di Merkle-Damgård** (Sezione 5.3.1) specifica il *preprocessing* e il *processing* in modo da dimostrare formalmente che $h$ è *collision resistant* se lo è `compress`.

## 5.5 Message Authentication Codes (Codici di Autenticazione dei Messaggi)

Rivolgiamo ora la nostra attenzione ai **message authentication codes (MAC)**, che sono **keyed hash functions** che **soddisfano determinate proprietà di sicurezza**. Come vedremo, le proprietà di sicurezza richieste da un MAC sono piuttosto diverse da quelle richieste da una (**unkeyed**) **hash function**.

Queste funzioni con chiave si costruiscono incorporando una **secret key** in una **unkeyed hash function**, includendola come parte del messaggio da sottoporre a hash. Tuttavia, ciò deve essere fatto con attenzione per impedire che vengano eseguiti determinati attacchi. Illustriamo le possibili insidie con un paio di esempi.

---

### Costruzione da una Iterated Hash Function ($IV = K$) e il Length Extension Attack

#### 1. Caso senza Preprocessing Step né Output Transformation

Come primo tentativo di costruire un MAC, supponiamo di definire una *keyed hash function* $h_K$ a partire da una **unkeyed iterated hash function** $h$ (costruita estendendo una funzione di compressione a un dominio infinito), ponendo il valore iniziale uguale alla chiave segreta, ovvero **$IV = K$**, e mantenendo $K$ segreta.

- Per semplicità, supponiamo che $h$ non abbia un **preprocessing step** (nessun *padding*: il messaggio $x$ ha già lunghezza multipla di $t$) né una **output transformation** (non si applica alcuna funzione finale $g$ allo stato $z_r$).
- La funzione di compressione alla base di $h$ è:
  $$\text{compress} : \{0, 1\}^{m+t} \to \{0, 1\}^m$$
  dove $t$ è la lunghezza di ciascun blocco del messaggio e $K \in \{0, 1\}^m$ è la chiave segreta di $m$ bit.

**Come si calcola il tag $h_K(x)$ (Processing Step):**

Dato un messaggio $x$ di lunghezza multipla di $t$, lo si suddivide in $r$ blocchi da $t$ bit:
$$x = x_1 \parallel x_2 \parallel \cdots \parallel x_r \quad \text{con } |x_i| = t \text{ per } 1 \le i \le r$$

Il calcolo del tag avviene iterando la funzione pubblica `compress` a partire dallo stato iniziale $z_0 = K$:
$$\begin{aligned}
z_0 &\leftarrow K \\
z_1 &\leftarrow \text{compress}(z_0 \parallel x_1) \\
z_2 &\leftarrow \text{compress}(z_1 \parallel x_2) \\
&\;\;\vdots \\
z_r &\leftarrow \text{compress}(z_{r-1} \parallel x_r)
\end{aligned}$$

Poiché non c'è alcuna *output transformation*, il **tag** di $x$ coincide esattamente con l'ultimo stato calcolato:
$$h_K(x) = z_r$$

**Il Length Extension Attack:**

Mostriamo ora come un avversario possa costruire un **valid tag** per un nuovo messaggio senza conoscere la *secret key* $K$, disponendo soltanto di un messaggio $x$ e del suo corrispondente tag $h_K(x)$:

1. L'avversario sceglie una qualsiasi *bitstring* $x'$ di lunghezza $t$ e costruisce il messaggio esteso:
   $$x \parallel x' = x_1 \parallel x_2 \parallel \cdots \parallel x_r \parallel x'$$
2. Per calcolare il tag valido $h_K(x \parallel x')$, la funzione esegue prima gli stessi identici $r$ passi del calcolo su $x$ (ottenendo $z_r = h_K(x)$), e poi un singolo passo aggiuntivo sul blocco $x'$:
   $$z_{r+1} = \text{compress}(z_r \parallel x')$$
3. Sostituendo $z_r = h_K(x)$, si ottiene direttamente:
   $$h_K(x \parallel x') = z_{r+1} = \text{compress}(h_K(x) \parallel x')$$

Poiché $h_K(x)$ è noto (osservato sul canale), $x'$ è scelto dall'avversario e `compress` è una funzione pubblica, l'avversario può calcolare immediatamente il tag valido $h_K(x \parallel x')$ senza mai aver bisogno di conoscere $K$ (che serviva solo al passo $z_0$). Questo attacco è chiamato **length extension attack**.

#### 2. Caso con Messaggi Sottoposti a Padding ($\text{pad}$)

Anche se i messaggi vengono sottoposti a *padding* (*padded*) (uso di preprocessamento in cui si aggiungono bit extra alla fine di un messaggio $x$ per far sì che la sua lunghezza sia un multiplo di $t$), è possibile eseguire una modifica dell'attacco precedente:

1. Supponiamo ad esempio che nel **preprocessing step** si abbia:
   $$y = x \parallel \text{pad}(x)$$
   Si noti che $|y| = rt$ per un qualche intero $r$.
2. Sia $w$ una qualsiasi *bitstring* di lunghezza $t$, e definiamo il messaggio:
   $$x' = x \parallel \text{pad}(x) \parallel w$$
3. Nel **preprocessing step** applicato a $x'$, calcoleremmo:
   $$y' = x' \parallel \text{pad}(x') = x \parallel \text{pad}(x) \parallel w \parallel \text{pad}(x')$$
   dove $|y'| = r't$ per un qualche intero $r' > r$.
4. Consideriamo il calcolo di $h_K(x')$ (questo equivale a calcolare $h(x')$ quando $IV = K$). Nel **processing step**, è chiaro che $z_r = h_K(x)$. È pertanto possibile per un avversario calcolare quanto segue:
   $$\begin{aligned}
   z_{r+1} &\leftarrow \text{compress}(h_K(x) \parallel y_{r+1}) \\
   z_{r+2} &\leftarrow \text{compress}(z_{r+1} \parallel y_{r+2}) \\
   &\;\;\vdots \\
   z_{r'} &\leftarrow \text{compress}(z_{r'-1} \parallel y_{r'})
   \end{aligned}$$
   e quindi:
   $$h_K(x') = z_{r'}$$

Pertanto l'avversario può calcolare $h_K(x')$ anche se non conosce la *secret key* $K$ (e si noti che l'attacco non fa alcuna assunzione sulla lunghezza del *pad*).

---

### Modelli di Attacco e Definizioni di Sicurezza per un MAC

Tenendo a mente gli esempi precedenti, vediamo cosa significhi per un algoritmo MAC essere sicuro. L'obiettivo di un avversario (Oscar) è cercare di produrre una **message-tag pair** $(x, y)$ che sia **valid** sotto una chiave $K$ fissata ma ignota.

L'avversario potrebbe disporre di alcuni esempi precedenti di *message-tag pairs* valide per la chiave $K$, diciamo:
$$(x_1, y_1), (x_2, y_2), \dots, (x_Q, y_Q)$$

Si distinguono due scenari a seconda di come vengono ottenute queste $Q$ coppie:

1. **Known message attack:** Queste $Q$ *message-tag pairs* sono coppie che Oscar osserva mentre vengono inviate da Alice a Bob (o da Bob ad Alice). Questo scenario è chiamato **known message attack**, a indicare che i messaggi $x_1, \dots, x_Q$ sono noti a Oscar, ma sono stati Alice o Bob a decidere quali messaggi trasmettere.
2. **Chosen message attack:** Uno scenario alternativo si ha quando a Oscar è permesso scegliere personalmente i messaggi $x_1, \dots, x_Q$. A Oscar è quindi consentito chiedere ad Alice o Bob i corrispondenti *tags* $y_1, \dots, y_Q$. Questa variante è chiamata **chosen message attack**.

> [!abstract] Definizione di Forgery e di $(\varepsilon, Q)$-forger
> In entrambi gli scenari, l'avversario ottiene una lista di *message-tag pairs* (tutte valide sotto la medesima chiave ignota $K$):
> $$(x_1, y_1), (x_2, y_2), \dots, (x_Q, y_Q)$$
> Successivamente, quando l'avversario produce in output la *message-tag pair* $(x, y)$:
> - Si richiede che $x$ sia un messaggio **"nuovo"**, ovvero:
>   $$x \notin \{x_1, \dots, x_Q\}$$
> - Se, in aggiunta, $(x, y)$ è una **valid pair**, allora la coppia è detta una **forgery**.
> - Se la probabilità che l'avversario produca in output una *forgery* è almeno $\varepsilon$, allora l'avversario è detto un **$(\varepsilon, Q)$-forger** per il dato MAC.

- **Specifiche per un $(\varepsilon, Q)$-forger:**
  - Per un $(\varepsilon, Q)$-forger, dobbiamo specificare se si tratta di un **known message attack** o di un **chosen message attack**:
    - Nel caso di un **chosen message attack**, l'avversario può scegliere le sue **queries** (ovvero i messaggi) con l'obiettivo di massimizzare la probabilità di un attacco di successo.
    - Nel caso di un **known message attack**, i messaggi sono fuori dal controllo dell'avversario. Quando diciamo di avere un $(\varepsilon, Q)$-forger in questo contesto, significa che l'avversario deve avere successo con probabilità almeno $\varepsilon$ indipendentemente da quali messaggi osserva.
  - Infine, la probabilità $\varepsilon$ di una **successful forgery** può essere presa come una **average-case probability** su tutte le possibili chiavi, oppure come la **worst-case probability**. Per essere concreti, nelle sezioni seguenti prenderemo generalmente $\varepsilon$ come una **worst-case probability**: ciò significa che l'avversario può produrre una *forgery* con probabilità almeno $\varepsilon$, indipendentemente dalla *secret key* utilizzata.
  - Usando questa terminologia, i *length extension attacks* descritti sopra sono dei **known-message $(1, 1)$-forgers**.

---

### Key Guessing Attack e Tag Guessing Attack

Chiudiamo questa sezione menzionando due attacchi ovvi sui MAC:

1. **Key guessing attack:** L'avversario sceglie $K \in \mathcal{K}$ uniformemente a caso e produce in output il *tag* $h_K(x)$ per un messaggio arbitrario $x$. Questo attacco avrà successo con probabilità:
   $$\frac{1}{|\mathcal{K}|}$$
2. **Tag guessing attack:** L'avversario sceglie il *tag* $y \in \mathcal{Y}$ uniformemente a caso e produce in output $y$ come *tag* per un messaggio arbitrario $x$. Questo attacco avrà successo con probabilità:
   $$\frac{1}{|\mathcal{Y}|}$$

### 5.5.3 Authenticated Encryption (CCM e GCM)

In molte applicazioni si desidera garantire contemporaneamente la **confidentiality** (tramite encryption) e la **data integrity** (tramite un MAC). Un sistema che raggiunge entrambi gli obiettivi è chiamato **authenticated encryption**.

Stinson distingue due approcci generali per combinare cifratura e autenticazione:

1. **MAC-then-encrypt:** Si calcola prima un authentication tag (MAC) sul plaintext, e successivamente si cifrano insieme il plaintext e il tag. Un esempio di questo approccio è la modalità **CCM** (**Counter with Cipher Block Chaining-Message Authentication Code**), che combina la cifratura in **counter mode (CTR)** con l'autenticazione tramite **CBC-MAC**.
2. **Encrypt-then-MAC:** Si cifra prima il plaintext ottenendo il ciphertext, e successivamente si calcola un authentication tag (MAC) **sul ciphertext**. Un esempio fondamentale di questo approccio è la modalità **GCM** (**Galois Counter Mode**).

![[Pasted image 20261224100800.png]]

#### Galois Counter Mode (GCM)

Il **Galois Counter Mode (GCM)** utilizza un metodo di tipo **encrypt-then-MAC**: il plaintext viene prima cifrato usando **AES in counter mode**, e poi viene calcolato un **MAC** sul ciphertext risultante. Inoltre, GCM consente di autenticare anche ulteriori **authenticated data**.

Il calcolo del MAC in GCM si basa su moltiplicazioni per un elemento fisso $H$ all'interno del campo finito **$\mathbb{F}_{2^{128}}$**, definito tramite il polinomio irriducibile:

$$p(\alpha) = \alpha^{128} + \alpha^7 + \alpha^2 + \alpha + 1 \in \mathbb{Z}_2[\alpha]$$

Ecco la descrizione esatta dei passaggi di GCM (illustrati nella **Figure 5.3** del libro per un singolo blocco di _authenticated data_ `Auth data 1` e due blocchi di plaintext `Plaintext 1` e `Plaintext 2`):

1. **Inizializzazione di `Counter 0` e incremento dei contatori (`incr`):**
    - Si sceglie un **96-bit initialization vector (IV)**, il quale viene concatenato con **32 bit uguali a `0`** per formare un contatore iniziale di 128 bit chiamato **`Counter 0`**.
    - Il contatore viene poi incrementato di $1$ ad ogni passo (tramite la funzione **`incr`**, tutte le addizioni sono ridotte modulo $2^{32}$ sui 32 bit meno significativi, o come contatore binario) producendo **`Counter 1`**, **`Counter 2`**, ecc.
    - L'$IV$ deve essere cambiato ogni volta che viene eseguita una nuova cifratura.
2. **Cifratura dei blocchi di Plaintext in Counter Mode:**
    - I blocchi di plaintext da 128 bit (`Plaintext 1`, `Plaintext 2`, $\dots$) vengono cifrati in **counter mode** usando **AES** (con la chiave segreta $K$) applicato a `Counter 1`, `Counter 2`, $\dots$:
        $$\begin{aligned}
        \text{Ciphertext } 1 &= \text{Plaintext } 1 \oplus e_K(\text{Counter } 1) \\
        \text{Ciphertext } 2 &= \text{Plaintext } 2 \oplus e_K(\text{Counter } 2)
        \end{aligned}$$
3. **Determinazione dell'elemento $H \in \mathbb{F}_{2^{128}}$:**
    - Il calcolo dell'**authentication tag** (`Auth tag`) richiede di effettuare moltiplicazioni nel campo finito $\mathbb{F}_{2^{128}} = \mathbb{Z}_2[\alpha]/(\alpha^{128} + \alpha^7 + \alpha^2 + \alpha + 1)$ per un particolare elemento fisso $H \in \mathbb{F}_{2^{128}}$ (operazione indicata nella Figure 5.3 con **`mult_H`**).
    - Come indicato nel libro, il valore di $H$ viene determinato cifrando `Counter 0` con AES.
4. **Catena di XOR ($\oplus$) e moltiplicazioni per $H$ (`mult_H`) per calcolare `Auth tag`:**
    - L'**authentication tag** (di lunghezza 128 bit) viene costruito processando in sequenza il blocco di dati autenticati (`Auth data 1`), i blocchi di testo cifrato (`Ciphertext 1`, `Ciphertext 2`) e il blocco delle lunghezze (`len(A) || len(C)`), alternando l'operazione di **exclusive-or ($\oplus$)** e la moltiplicazione per $H$ (**`mult_H`**) in $\mathbb{F}_{2^{128}}$:
        1. Si moltiplica `Auth data 1` per $H$ tramite `mult_H`;
        2. Si fa l'_exclusive-or_ ($\oplus$) del risultato con `Ciphertext 1` e si applica `mult_H`;
        3. Si fa l'_exclusive-or_ ($\oplus$) del risultato con `Ciphertext 2` e si applica `mult_H`;
        4. Si fa l'_exclusive-or_ ($\oplus$) del risultato con la stringa di 128 bit **`len(A) || len(C)`** (che rappresenta la concatenazione della lunghezza in bit degli _authenticated data_ $A$, su 64 bit, e della lunghezza in bit del _ciphertext_ $C$, su 64 bit) e si applica ancora `mult_H`;
        5. Infine, si effettua un ultimo **exclusive-or ($\oplus$)** con il blocco di 128 bit ottenuto cifrando **`Counter 0`** con AES ($e_K(\text{Counter } 0)$), ottenendo in output l'**`Auth tag`** finale.
5. **Decifratura e Verifica in GCM:**
    - Chi riceve il messaggio ricalcola l'**authentication tag** a partire da $IV$, dagli _authenticated data_ e dai blocchi di _ciphertext_ ricevuti (eseguendo esattamente la stessa catena di operazioni `mult_H` e $\oplus$), e verifica che coincida con l'`Auth tag` ricevuto prima di accettare i blocchi di plaintext decifrati tramite il _counter mode_.