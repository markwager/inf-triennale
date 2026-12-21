import itertools
import math
import random


# ==============================================================================
# 1. PRIMALITÀ, FATTORIZZAZIONE E ORDINI IN Z_p^*
# ==============================================================================

def is_prime(n: int) -> bool:
    """Test di primalità deterministico per divisioni successive fino a sqrt(n)."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    # Controlla solo i divisori dispari fino a sqrt(n)
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2

    return True


def random_prime_in_range(lower: int, upper: int) -> int:
    """Estrae in modo aleatorio (uniforme) un numero primo in [lower, upper]."""
    if lower > upper:
        raise ValueError("Il lower bound non può essere maggiore dell'upper bound.")
    effective_lower = max(2, lower)
    if effective_lower > upper:
        raise ValueError("Nessun numero primo possibile: i numeri primi sono >= 2.")

    if upper - effective_lower <= 50_000:
        primes = [n for n in range(effective_lower, upper + 1) if is_prime(n)]
        if not primes:
            raise ValueError(f"Nessun numero primo trovato nell'intervallo [{lower}, {upper}].")
        return random.choice(primes)

    max_attempts = 100_000
    for _ in range(max_attempts):
        candidate = random.randint(effective_lower, upper)
        if candidate > 2 and candidate % 2 == 0:
            continue
        if is_prime(candidate):
            return candidate

    raise ValueError(
        f"Nessun numero primo trovato in [{lower}, {upper}] dopo {max_attempts} tentativi."
    )

    #per intervalli piccoli, si esegue algoritmo Miller-Rabin
    #per intervalli grandi, c'è una scrematura iniziale dei numeri pari per non sovraccaricare Miller-Rabin


def factorize(n: int) -> dict[int, int]:
    """Scompone l'ordine n = prod(p_i^{c_i}) nei suoi fattori primi. metto pi in k e c_i in valore"""
    factors: dict[int, int] = {}
    while n % 2 == 0:
        factors[2] = factors.get(2, 0) + 1
        n //= 2
    d = 3
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def element_order(alpha: int, p: int, p_minus_1_factors: dict[int, int] | None = None) -> int:
    """Calcola l'ordine esatto di alpha in Z_p^* (p primo)."""
    if alpha % p == 0:
        raise ValueError("0 non appartiene al gruppo moltiplicativo Z_p^*.")
    n = p - 1
    factors = p_minus_1_factors if p_minus_1_factors is not None else factorize(n)
    for q in factors:
        while n % q == 0 and pow(alpha, n // q, p) == 1:
            n //= q #divide n per q primo finchè non ne trova uno che minimizza n
    return n


def is_primitive_element( #controlla per ogni q fattore primo di p-1
    alpha: int, p: int, p_minus_1_factors: dict[int, int] | None = None
) -> bool:
    if alpha % p == 0:
        return False
    n = p - 1
    factors = p_minus_1_factors if p_minus_1_factors is not None else factorize(n)
    return all(pow(alpha, n // q, p) != 1 for q in factors)


def find_primitive_element(p: int, randomize: bool = False) -> int:
    """Trova un elemento primitivo modulo p."""
    if p == 2:
        return 1
    factors = factorize(p - 1)
    if randomize:
        while True:
            cand = random.randint(2, p - 1)
            if is_primitive_element(cand, p, factors):
                return cand
    for cand in range(2, p):
        if is_primitive_element(cand, p, factors):
            return cand
    raise RuntimeError(f"Impossibile trovare un elemento primitivo modulo {p}.")


# ==============================================================================
# 2. ARITMETICA POLINOMIALE IN Z_p[x] E COSTRUZIONE DI F = Z_p[x] / (f(x))
# ==============================================================================

def poly_strip(poly: list[int], p: int) -> list[int]: #normalizza un polinomio riducendo i coefficienti mod p
    res = [c % p for c in poly]
    while res and res[-1] == 0:
        res.pop()
    return res


def poly_sub(a: list[int], b: list[int], p: int) -> list[int]: #calcola la differenza
    m = max(len(a), len(b))
    res = [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(m)]
    return poly_strip(res, p)


def poly_mul(a: list[int], b: list[int], p: int) -> list[int]: #calcola moltiplicazione tra due polinomi
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == 0:
            continue
        for j, cb in enumerate(b):
            res[i + j] = (res[i + j] + ca * cb) % p
    return poly_strip(res, p)


def poly_divmod(a: list[int], b: list[int], p: int) -> tuple[list[int], list[int]]:
    """Divisione euclidea a(x) = q(x)b(x) + r(x) in Z_p[x] (Teorema 1.48)."""
    a = poly_strip(a, p)
    b = poly_strip(b, p)
    if not b:
        raise ZeroDivisionError("Divisione per il polinomio nullo.")
    deg_b = len(b) - 1
    inv_lead_b = pow(b[-1], -1, p)
    q = [0] * max(0, len(a) - len(b) + 1)
    while len(a) - 1 >= deg_b and a:
        coeff = (a[-1] * inv_lead_b) % p
        shift = len(a) - 1 - deg_b
        q[shift] = coeff
        for i, cb in enumerate(b):
            a[shift + i] = (a[shift + i] - coeff * cb) % p
        a = poly_strip(a, p)
    return poly_strip(q, p), a


def poly_mod(a: list[int], b: list[int], p: int) -> list[int]: #restituisce il resto
    return poly_divmod(a, b, p)[1]


def poly_gcd(a: list[int], b: list[int], p: int) -> list[int]:
    a = poly_strip(a, p)
    b = poly_strip(b, p)
    while b:
        a, b = b, poly_mod(a, b, p)
    if not a:
        return []
    inv_lead = pow(a[-1], -1, p)
    return [(c * inv_lead) % p for c in a]


def poly_inv(a: list[int], mod_poly: list[int], p: int) -> list[int]:
    """Inverso moltiplicativo [a(x)]^(-1) in Z_p[x]/(f(x)) tramite Euclideo Esteso."""
    old_r, r = poly_strip(mod_poly, p), poly_mod(a, mod_poly, p)
    old_t, t = [], [1]
    while r:
        q, rem = poly_divmod(old_r, r, p)
        old_r, r = r, rem
        old_t, t = t, poly_sub(old_t, poly_mul(q, t, p), p)
    if len(old_r) != 1:
        raise ValueError("Il polinomio non è invertibile modulo f(x).")
    inv_c = pow(old_r[0], -1, p)
    return poly_mod([(c * inv_c) % p for c in old_t], mod_poly, p)


def poly_powmod(base: list[int], exp: int, mod_poly: list[int], p: int) -> list[int]:
    """Esponenziazione modulare base(x)^exp mod mod_poly(x) in Z_p[x] (Algorithm 6.5)."""
    x = poly_mod(base, mod_poly, p)
    c = exp
    l = max(1, c.bit_length())  # lunghezza in bin di c

    z = [1]  # 1. z <- 1
    for i in range(l - 1, -1, -1):  # 2. for i <- l - 1 down to 0
        z = poly_mod(poly_mul(z, z, p), mod_poly, p)  # z <- z^2 mod mod_poly(x), fase square
        c_i = (c >> i) & 1
        if c_i == 1:  # if c_i = 1 then z <- (z * x) mod mod_poly(x), fase multiply
            z = poly_mod(poly_mul(z, x, p), mod_poly, p)

    return z  # 3. return (z)


def is_irreducible(f: list[int], p: int) -> bool:
    """Test di irriducibilità per divisioni successive in Z_p[x] (Def. 7.2 Stinson / Teo. 1.69 L&N)."""
    f = poly_strip(f, p)
    k = len(f) - 1
    if k < 1:
        return False
    if k == 1:
        return True

    # 1. Cerca divisori di grado 1: controlla se f(x) ha radici in Z_p
    if f[0] == 0:
        return False
    for a in range(1, p):
        # Valuta f(a) mod p con lo schema di Horner
        val = 0
        for c in reversed(f):
            val = (val * a + c) % p
        if val == 0:
            return False

    # Per gradi 2 e 3 l'assenza di radici in Z_p basta e avanza (Teorema 1.69 L&N)
    if k <= 3:
        return True

    # 2. Per gradi k >= 4: prova a dividere f(x) per tutti i polinomi monici di grado 2 <= d <= k // 2
    for d in range(2, k // 2 + 1):
        for c0 in range(1, p):  # termine noto != 0 (0 non è radice di f)
            for mid in itertools.product(range(p), repeat=d - 1):
                g = [c0] + list(mid) + [1]  # polinomio monico di grado d
                if poly_mod(f, g, p) == []:  # resto zero => g(x) divide f(x)
                    return False

    return True


def find_irreducible_poly(p: int, k: int) -> list[int]:
    """Trova un polinomio monico irriducibile f(x) di grado k in Z_p[x] senza test di Rabin."""
    if k < 1:
        raise ValueError("Il grado k deve essere >= 1.")
    if k == 1:
        return [0, 1]  # f(x) = x

    while True:
        # Genera un polinomio monico casuale di grado k con termine noto != 0
        f = [random.randint(1, p - 1)] + [random.randint(0, p - 1) for _ in range(k - 1)] + [1]
        if is_irreducible(f, p):
            return f


def poly_to_str(poly: list[int]) -> str:
    terms: list[str] = []
    for deg in range(len(poly) - 1, -1, -1):
        c = poly[deg]
        if c == 0:
            continue
        if deg == 0:
            terms.append(str(c))
        elif deg == 1:
            terms.append("x" if c == 1 else f"{c}x")
        else:
            terms.append(f"x^{deg}" if c == 1 else f"{c}x^{deg}")
    return " + ".join(terms) if terms else "0"


class FiniteFieldExtension:
    """Campo finito F = Z_p[x] / (f(x)) di ordine q = p^k (Teorema A.4.11 / 1.61 L&N)."""

    def __init__(self, p: int, k: int, f: list[int] | None = None) -> None:
        if not is_prime(p):
            raise ValueError("p deve essere un numero primo.")
        if k < 1:
            raise ValueError("Il grado k deve essere >= 1.")

        if f is None:
            f = find_irreducible_poly(p, k)
        else:
            f = poly_strip(f, p)
            if len(f) - 1 != k:
                raise ValueError(f"Il polinomio f(x) deve avere grado {k}.")
            if not is_irreducible(f, p):
                raise ValueError(f"Il polinomio f(x) = {poly_to_str(f)} NON è irriducibile in Z_{p}[x].")

        self.p = p
        self.k = k
        self.f = f
        self.order = p ** k
        self._print_construction()

    def iter_elements(self, exclude_zero: bool = False):
        for coeffs in itertools.product(range(self.p), repeat=self.k):
            poly = poly_strip(list(coeffs), self.p)
            if exclude_zero and not poly:
                continue
            yield poly

    def _print_construction(self) -> None:
        f_str = poly_to_str(self.f)
        print(f"\n--- Costruzione del campo finito F = Z_{self.p}[x] / ({f_str}) ---")
        print(f"  Caratteristica (primo)           : p = {self.p}")
        print(f"  Grado del polinomio irriducibile : k = {self.k}")
        print(f"  Polinomio irriducibile           : f(x) = {f_str}")
        print(f"  Ordine del campo                 : |F| = p^k = {self.p}^{self.k} = {self.order}")

        limit = 50
        sample = [f"[{poly_to_str(el)}]" for el in itertools.islice(self.iter_elements(), limit)]
        if self.order <= limit:
            print(f"  Elementi di F ({self.order}):")
            print("   ", ", ".join(sample))
        else:
            print(f"  Primi {limit} elementi di F (su {self.order} totali):")
            print("   ", ", ".join(sample), ", ...")


class ExtensionMultiplicativeGroup:
    """Gruppo moltiplicativo F^* = F \\ {[0]} di ordine q - 1 = p^k - 1 (ciclico per Teorema 2.8)."""

    def __init__(self, field: FiniteFieldExtension) -> None:
        self.field = field
        self.order = field.order - 1
        self.order_factors = factorize(self.order) if self.order > 1 else {}
        self._print_extraction()

    def _print_extraction(self) -> None:
        f_str = poly_to_str(self.field.f)
        print(f"\n--- Estrazione del gruppo moltiplicativo F^* = (Z_{self.field.p}[x]/({f_str})) \\ {{[0]}} ---")
        print(f"  Ordine del gruppo : |F^*| = p^k - 1 = {self.field.order} - 1 = {self.order}")
        if self.order > 1:
            fatt_str = " * ".join(
                f"{q}^{c}" if c > 1 else f"{q}" for q, c in self.order_factors.items()
            )
            print(f"  Fattorizzazione   : {self.order} = {fatt_str}")

        limit = 50
        sample = [
            f"[{poly_to_str(el)}]"
            for el in itertools.islice(self.field.iter_elements(exclude_zero=True), limit)
        ]
        if self.order <= limit:
            print(f"  Elementi di F^* ({self.order}):")
            print("   ", ", ".join(sample))
        else:
            print(f"  Primi {limit} elementi di F^* (su {self.order} totali):")
            print("   ", ", ".join(sample), ", ...")

    def poly_order(self, alpha: list[int]) -> int:
        alpha = poly_mod(alpha, self.field.f, self.field.p)
        if not alpha:
            raise ValueError("[0] non appartiene al gruppo moltiplicativo F^*.")
        n = self.order
        for q in self.order_factors:
            while n % q == 0 and poly_powmod(alpha, n // q, self.field.f, self.field.p) == [1]:
                n //= q
        return n

    def find_primitive_poly(self) -> list[int]:
        if self.order == 1:
            return [1]
        # Prova prima [x], spesso primitivo
        if self.field.k >= 2 and self.poly_order([0, 1]) == self.order:
            return [0, 1]
        while True:
            cand = poly_strip([random.randint(0, self.field.p - 1) for _ in range(self.field.k)], self.field.p)
            if cand and self.poly_order(cand) == self.order:
                return cand


# ==============================================================================
# 3. ALGORITMO DI POHLIG-HELLMAN (Z_p^* E CAMPI DI ESTENSIONE F^*)
# ==============================================================================

def chinese_remainder_theorem(
    remainders: list[int], moduli: list[int], verbose: bool = False
) -> int:
    """Ricompone a mod M a partire dalle congruenze a == a_i (mod m_i) (Theorem A.3.20)."""
    M = math.prod(moduli)
    a = 0

    if verbose:
        print("\nSistema di congruenze (resti parziali):")
        for a_i, m_i in zip(remainders, moduli):
            print(f"  a == {a_i} (mod {m_i})")
        print(f"\nRisoluzione CRT (modulo totale M = {M}):")

    terms: list[str] = []
    for idx, (a_i, m_i) in enumerate(zip(remainders, moduli), start=1):
        M_i = M // m_i
        y_i = pow(M_i, -1, m_i)
        term = a_i * M_i * y_i
        a = (a + term) % M
        if verbose:
            print(f"  i={idx}: a_{idx} = {a_i}, m_{idx} = {m_i} -> M_{idx} = {M_i}, y_{idx} = {y_i} (mod {m_i})")
            terms.append(f"{a_i}*{M_i}*{y_i}")

    if verbose:
        print(f"  a = ({' + '.join(terms)}) mod {M} = {a}")
    return a


def find_digit(p: int, q: int, gamma: int, delta: int) -> int: #risolve i sottoproblemi gamma
    curr = 1
    for i in range(q):
        if curr == delta:
            return i
        curr = (curr * gamma) % p
    raise ValueError(
        "Nessuna cifra i trovata in {0, ..., q - 1}: verifica che beta appartenga a <alpha>."
    )


def pohlig_hellman_prime_power( #calcola i resti residui
    p: int, n: int, alpha: int, beta: int, q: int, c: int
) -> list[int]:
    gamma = pow(alpha, n // q, p)
    alpha_inv = pow(alpha, -1, p)
    beta_j = beta % p
    digits: list[int] = []

    for j in range(c):
        delta = pow(beta_j, n // (q ** (j + 1)), p)
        a_j = find_digit(p, q, gamma, delta)
        digits.append(a_j)
        beta_j = (beta_j * pow(alpha_inv, a_j * (q ** j), p)) % p

    return digits


def pohlig_hellman( 
    p: int, alpha: int, beta: int, n: int | None = None, verbose: bool = False
) -> int:
    """Algoritmo completo di Pohlig-Hellman in Z_p^* (p primo) con ricerca diretta O(cq)."""
    if not is_prime(p):
        raise ValueError(f"{p} non è un numero primo.")
    alpha %= p
    beta %= p
    if alpha == 0 or beta == 0:
        raise ValueError("alpha e beta devono appartenere a Z_p^* (non multipli di p).")

    if n is None:
        n = element_order(alpha, p)

    if pow(beta, n, p) != 1:
        raise ValueError(
            f"beta = {beta} non appartiene al sottogruppo <{alpha}> di ordine n = {n} in Z_{p}^*."
        )

    if n == 1:
        return 0

    factors = factorize(n)
    remainders: list[int] = []
    moduli: list[int] = []

    if verbose:
        fatt_str = " * ".join(f"{q}^{c}" if c > 1 else f"{q}" for q, c in factors.items())
        print(f"\nOrdine del sottogruppo <{alpha}>: n = {n} = {fatt_str}")
        print("Calcolo dei resti parziali a mod q^c:")

    for q, c in factors.items():
        digits = pohlig_hellman_prime_power(p, n, alpha, beta, q, c)
        x = sum(a_j * (q ** j) for j, a_j in enumerate(digits))
        remainders.append(x)
        moduli.append(q ** c)
        if verbose:
            expansion = " + ".join(
                f"{a_j}*{q}^{j}" if j > 0 else f"{a_j}" for j, a_j in enumerate(digits)
            )
            print(
                f"  - Fattore q = {q}, c = {c} (q^c = {q ** c}): "
                f"cifre base {q} = {digits} -> x = {expansion} = {x} -> a == {x} (mod {q ** c})"
            )

    a = chinese_remainder_theorem(remainders, moduli, verbose=verbose)
    if verbose:
        print(f"Ricomposizione CRT: a = {a} (mod {n})")
    return a


def find_digit_poly(field: FiniteFieldExtension, q: int, gamma: list[int], delta: list[int]) -> int:
    curr = [1]
    for i in range(q):
        if curr == delta:
            return i
        curr = poly_mod(poly_mul(curr, gamma, field.p), field.f, field.p)
    raise ValueError(
        "Nessuna cifra i trovata in {0, ..., q - 1}: verifica che beta appartenga a <alpha>."
    )


def pohlig_hellman_poly(
    group: ExtensionMultiplicativeGroup,
    alpha: list[int],
    beta: list[int],
    n: int | None = None,
    verbose: bool = False,
) -> int:
    """Algoritmo completo di Pohlig-Hellman nel gruppo moltiplicativo F^* di Z_p[x]/(f(x))."""
    field = group.field
    alpha = poly_mod(alpha, field.f, field.p)
    beta = poly_mod(beta, field.f, field.p)
    if not alpha or not beta:
        raise ValueError("alpha e beta devono appartenere a F^* (non [0]).")

    if n is None:
        n = group.poly_order(alpha)

    if poly_powmod(beta, n, field.f, field.p) != [1]:
        raise ValueError(
            f"[{poly_to_str(beta)}] non appartiene al sottogruppo <[{poly_to_str(alpha)}]> di ordine n = {n}."
        )

    if n == 1:
        return 0

    factors = factorize(n)
    remainders: list[int] = []
    moduli: list[int] = []
    alpha_inv = poly_inv(alpha, field.f, field.p)

    if verbose:
        fatt_str = " * ".join(f"{q}^{c}" if c > 1 else f"{q}" for q, c in factors.items())
        print(f"\nOrdine del sottogruppo <[{poly_to_str(alpha)}]>: n = {n} = {fatt_str}")
        print("Calcolo dei resti parziali a mod q^c:")

    for q, c in factors.items():
        gamma = poly_powmod(alpha, n // q, field.f, field.p)
        beta_j = beta[:]
        digits: list[int] = []

        for j in range(c):
            delta = poly_powmod(beta_j, n // (q ** (j + 1)), field.f, field.p)
            a_j = find_digit_poly(field, q, gamma, delta)
            digits.append(a_j)
            factor_inv = poly_powmod(alpha_inv, a_j * (q ** j), field.f, field.p)
            beta_j = poly_mod(poly_mul(beta_j, factor_inv, field.p), field.f, field.p)

        x = sum(a_j * (q ** j) for j, a_j in enumerate(digits))
        remainders.append(x)
        moduli.append(q ** c)
        if verbose:
            expansion = " + ".join(
                f"{a_j}*{q}^{j}" if j > 0 else f"{a_j}" for j, a_j in enumerate(digits)
            )
            print(
                f"  - Fattore q = {q}, c = {c} (q^c = {q ** c}): "
                f"cifre base {q} = {digits} -> x = {expansion} = {x} -> a == {x} (mod {q ** c})"
            )

    a = chinese_remainder_theorem(remainders, moduli, verbose=verbose)
    if verbose:
        print(f"Ricomposizione CRT: a = {a} (mod {n})")
    return a


# ==============================================================================
# 4. INTERFACCIA INTERATTIVA DA TERMINALE
# ==============================================================================

def ask_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Input non valido: inserisci un numero intero.")


def choose_prime_interactive() -> int:
    while True:
        print("\nCome vuoi scegliere il numero primo p?")
        print("  1) Inserisci manualmente un numero primo p")
        print("  2) Genera in modo aleatorio un numero primo tra [lower bound, upper bound]")
        choice = input("Scelta (1/2): ").strip()

        if choice == "1":
            p = ask_int("Inserisci un numero primo p: ")
            if is_prime(p):
                print(f"OK: p = {p} è primo.")
                return p
            print(f"Errore: {p} NON è primo. Riprova.")

        elif choice == "2":
            lower = ask_int("Inserisci lower bound: ")
            upper = ask_int("Inserisci upper bound: ")
            try:
                p = random_prime_in_range(lower, upper)
                print(f"Primo generato casualmente in [{lower}, {upper}]: p = {p}")
                return p
            except ValueError as err:
                print(f"Errore: {err} Riprova.")
        else:
            print("Scelta non valida: digita 1 oppure 2.")


def choose_alpha_interactive(p: int) -> tuple[int, int]:
    p_minus_1_factors = factorize(p - 1)
    while True:
        raw = input(
            f"\nInserisci la base alpha in Z_{p}^* (premi Invio per un elemento primitivo automatico): "
        ).strip()
        if raw == "":
            alpha = find_primitive_element(p, randomize=True)
            print(f"Elemento primitivo scelto automaticamente: alpha = {alpha} (ordine n = {p - 1}).")
            return alpha, p - 1

        try:
            alpha = int(raw) % p
        except ValueError:
            print("Input non valido: inserisci un intero oppure premi Invio.")
            continue

        if alpha == 0:
            print("Errore: alpha non può essere 0 (o multiplo di p).")
            continue

        n = element_order(alpha, p, p_minus_1_factors)
        if n == p - 1:
            print(f"alpha = {alpha} è un elemento primitivo modulo {p} (ordine n = {n}).")
        else:
            print(
                f"Nota: alpha = {alpha} NON è primitivo modulo {p}; "
                f"genera un sottogruppo ciclico <{alpha}> di ordine n = {n} (divisore di {p - 1})."
            )
        return alpha, n


def choose_beta_interactive(p: int, alpha: int, n: int) -> int:
    while True:
        raw = input(
            f"\nInserisci beta in <{alpha}> (premi Invio per generare un beta casuale): "
        ).strip()
        if raw == "":
            secret_a = random.randint(0, n - 1)
            beta = pow(alpha, secret_a, p)
            print(f"Generato beta = {beta} (calcolato con esponente segreto {secret_a} per test).")
            return beta

        try:
            beta = int(raw) % p
        except ValueError:
            print("Input non valido: inserisci un intero oppure premi Invio.")
            continue

        if beta == 0:
            print("Errore: beta deve appartenere a Z_p^* (non multiplo di p).")
            continue

        if pow(beta, n, p) != 1:
            print(
                f"Errore: beta = {beta} non appartiene al sottogruppo <{alpha}> "
                f"(beta^{n} mod {p} = {pow(beta, n, p)} != 1). Riprova."
            )
            continue

        return beta


def choose_poly_alpha_interactive(group: ExtensionMultiplicativeGroup) -> tuple[list[int], int]:
    field = group.field
    while True:
        raw = input(
            "\nInserisci la base alpha(x) come coefficienti dal termine noto (es. '0 1' per [x])\n"
            "  (premi Invio per un elemento primitivo automatico): "
        ).strip()
        if raw == "":
            alpha = group.find_primitive_poly()
            print(
                f"Elemento primitivo scelto automaticamente: alpha = [{poly_to_str(alpha)}] "
                f"(ordine n = {group.order})."
            )
            return alpha, group.order

        try:
            alpha = poly_mod([int(tok) for tok in raw.split()], field.f, field.p)
        except ValueError:
            print("Input non valido: inserisci coefficienti interi separati da spazio.")
            continue

        if not alpha:
            print("Errore: alpha non può essere [0].")
            continue

        n = group.poly_order(alpha)
        print(f"Base scelta: alpha = [{poly_to_str(alpha)}] (ordine n = {n}).")
        return alpha, n


def choose_poly_beta_interactive(
    group: ExtensionMultiplicativeGroup, alpha: list[int], n: int
) -> list[int]:
    field = group.field
    while True:
        raw = input(
            f"\nInserisci beta(x) in <[{poly_to_str(alpha)}]> come coefficienti dal termine noto\n"
            "  (premi Invio per generare un beta casuale): "
        ).strip()
        if raw == "":
            secret_a = random.randint(0, n - 1)
            beta = poly_powmod(alpha, secret_a, field.f, field.p)
            print(
                f"Generato beta = [{poly_to_str(beta)}] "
                f"(calcolato con esponente segreto {secret_a} per test)."
            )
            return beta

        try:
            beta = poly_mod([int(tok) for tok in raw.split()], field.f, field.p)
        except ValueError:
            print("Input non valido: inserisci coefficienti interi separati da spazio.")
            continue

        if not beta:
            print("Errore: beta non può essere [0].")
            continue

        if poly_powmod(beta, n, field.f, field.p) != [1]:
            print(f"Errore: [{poly_to_str(beta)}] non appartiene al sottogruppo generato da alpha.")
            continue

        return beta


def build_fields_and_run_pohlig_hellman() -> None:
    """
    Flusso unificato: chiede quanti campi F = Z_p[x]/(f(x)) costruire, mostra la costruzione
    di ciascun campo, estrae il gruppo moltiplicativo F^* ed esegue Pohlig-Hellman su F^*.
    """
    while True:
        num_fields = ask_int("\nQuanti campi finiti F = Z_p[x]/(f(x)) vuoi costruire? ")
        if num_fields > 0:
            break
        print("Inserisci un numero positivo.")

    for idx in range(1, num_fields + 1):
        print("\n========================================================")
        print(f" CAMPO FINITO #{idx} di {num_fields}")
        print("========================================================")

        p = choose_prime_interactive()

        while True:
            k = ask_int("Inserisci il grado k>=1 del polinomio irriducibile f(x): ")
            if k >= 1:
                break
            print("Il grado k deve essere almeno 1.")

        if k == 1:
            field = FiniteFieldExtension(p, 1)
        else:
            raw_f = input(
                f"Inserisci i coefficienti di f(x) dal termine noto a x^{k} separati da spazio\n"
                f"  (es. per x^3 + x + 1 digita '1 1 0 1'; premi Invio per generarlo automaticamente): "
            ).strip()

            if raw_f == "":
                field = FiniteFieldExtension(p, k)
            else:
                while True:
                    try:
                        coeffs = [int(tok) for tok in raw_f.split()]
                        field = FiniteFieldExtension(p, k, f=coeffs)
                        break
                    except ValueError as err:
                        print(f"Errore: {err}")
                        raw_f = input(
                            "Riprova con coefficienti validi (oppure premi Invio per generarlo automaticamente): "
                        ).strip()
                        if raw_f == "":
                            field = FiniteFieldExtension(p, k)
                            break

        # Estrazione del gruppo moltiplicativo F^*
        group = ExtensionMultiplicativeGroup(field)

        # Esecuzione di Pohlig-Hellman sul gruppo F^* appena estratto
        print("\n--- Pohlig-Hellman sul gruppo moltiplicativo F^* ---")
        if k == 1:
            alpha, n = choose_alpha_interactive(p)
            beta = choose_beta_interactive(p, alpha, n)
            a = pohlig_hellman(p, alpha, beta, n=n, verbose=True)
            verifica = pow(alpha, a, p) == beta
            print(f"\nRisultato: log_{alpha}({beta}) = {a} in Z_{p}^* (Verifica: {verifica})")
        else:
            alpha_poly, n = choose_poly_alpha_interactive(group)
            beta_poly = choose_poly_beta_interactive(group, alpha_poly, n)
            a = pohlig_hellman_poly(group, alpha_poly, beta_poly, n=n, verbose=True)
            verifica = poly_powmod(alpha_poly, a, field.f, field.p) == beta_poly
            print(
                f"\nRisultato: log_[{poly_to_str(alpha_poly)}]([{poly_to_str(beta_poly)}]) = {a} "
                f"in F^* (Verifica: {verifica})"
            )


def run_book_examples() -> None:
    """Esegue gli esempi del Capitolo 7 (Esercizio 7.5)."""
    print("\n--- Esempi dagli appunti (Cap. 7) ---")
    tests = [
        ("Esercizio 7.5(1)", 28703, 5, 8563),
        ("Esercizio 7.5(2)", 31153, 10, 12611),
    ]
    for label, p, alpha, beta in tests:
        a = pohlig_hellman(p, alpha, beta, verbose=True)
        ok = pow(alpha, a, p) == beta
        print(f"[{label}] log_{alpha}({beta}) in Z_{p}^* = {a} (Verifica: {ok})")


def main() -> None:
    print("=== Campi Finiti Z_p[x]/(f(x)) & Algoritmo di Pohlig-Hellman ===")
    while True:
        print("\nMenu principale:")
        print("  1) Costruisci campi finiti F = Z_p[x]/(f(x)), estrai F^* e applica Pohlig-Hellman")
        print("  2) Esegui gli esempi del Capitolo 7 (Es. 7.5)")
        print("  0) Esci")
        op = input("Scelta: ").strip()

        if op == "1":
            build_fields_and_run_pohlig_hellman()
        elif op == "2":
            run_book_examples()
        elif op == "0":
            break
        else:
            print("Scelta non valida.")


if __name__ == "__main__":
    main()
    