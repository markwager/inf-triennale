import math
import random


# ==========================================
# 1. VERIFICA NUMERI PRIMI
# ==========================================

def is_prime(p):

    if p < 2:
        return False

    for i in range(2, math.isqrt(p) + 1):
        if p % i == 0:
            return False

    return True


# ==========================================
# 2. GENERAZIONE NUMERO PRIMO CASUALE
# ==========================================

def random_prime(min_value, max_value):

    candidates = [
        n for n in range(min_value, max_value + 1)
        if is_prime(n)
    ]

    if not candidates:
        raise ValueError("Nessun numero primo nell'intervallo.")

    return random.choice(candidates)


# ==========================================
# 3. COSTRUZIONE CAMPO FINITO Fp
# ==========================================

class FiniteField:

    def __init__(self, p):

        if not is_prime(p):
            raise ValueError("p deve essere un numero primo.")

        self.p = p
        self.elements = tuple(range(p))

        print(f"\nCampo finito F_{p} costruito.")
        print(f"Ordine del campo: {p}")


# ==========================================
# 4. ESTRAZIONE GRUPPO MOLTIPLICATIVO
# ==========================================

class MultiplicativeGroup:

    def __init__(self, field):

        self.p = field.p

        self.elements = tuple(range(1, self.p))

        self.order = len(self.elements)

        print(f"\nGruppo moltiplicativo F_{self.p}* estratto.")

        print(f"Ordine del gruppo: {self.order}")

        if self.order <= 50:
            print("Elementi:", self.elements)
        else:
            print("Primi 50 elementi:", self.elements[:50])
            print("Visualizzazione limitata per evitare stampe eccessive.")


# ==========================================
# 5. FATTORIZZAZIONE
# ==========================================

def factorize(n):

    factors = {}

    d = 2

    while d * d <= n:

        while n % d == 0:

            factors[d] = factors.get(d, 0) + 1

            n //= d

        d += 1

    if n > 1:
        factors[n] = factors.get(n, 0) + 1

    return factors


# ==========================================
# 6. ORDINE MOLTIPLICATIVO DI ALPHA
# ==========================================

def multiplicative_order(alpha, group):

    n = group.order
    p = group.p

    factors = factorize(n)

    for q in factors:

        while n % q == 0 and pow(alpha, n // q, p) == 1:

            n //= q

    return n


# ==========================================
# 7. RICERCA DELLA CIFRA
# ==========================================

def find_digit(p, q, gamma, delta):

    curr = 1

    for i in range(q):

        if curr == delta:
            return i

        curr = (curr * gamma) % p

    raise ValueError("Cifra non trovata.")


# ==========================================
# 8. POHLIG-HELLMAN PER POTENZE PRIME
# ==========================================

def pohlig_hellman_prime_power(
    group, n, alpha, beta, q, c
):

    p = group.p

    gamma = pow(alpha, n // q, p)

    alpha_inv = pow(alpha, -1, p)

    beta_j = beta % p

    digits = []

    for j in range(c):

        delta = pow(
            beta_j,
            n // (q ** (j + 1)),
            p
        )

        a_j = find_digit(p, q, gamma, delta)

        digits.append(a_j)

        beta_j = (
            beta_j *
            pow(alpha_inv, a_j * (q ** j), p)
        ) % p

    return digits


# ==========================================
# 9. TEOREMA CINESE DEL RESTO
# ==========================================

def chinese_remainder_theorem(remainders, moduli):

    M = math.prod(moduli)

    a = 0

    for a_i, m_i in zip(remainders, moduli):

        M_i = M // m_i

        y_i = pow(M_i, -1, m_i)

        a = (a + a_i * M_i * y_i) % M

    return a


# ==========================================
# 10. ALGORITMO COMPLETO POHLIG-HELLMAN
# ==========================================

def pohlig_hellman(group, alpha, beta):

    p = group.p

    if alpha not in group.elements:
        raise ValueError("Alpha non appartiene al gruppo.")

    if beta not in group.elements:
        raise ValueError("Beta non appartiene al gruppo.")

    n = multiplicative_order(alpha, group)

    print("\n========== POHLIG-HELLMAN ==========")

    print(f"Alpha = {alpha}")
    print(f"Beta = {beta}")
    print(f"Ordine di alpha = {n}")

    if pow(beta, n, p) != 1:

        raise ValueError(
            "Beta non appartiene al sottogruppo generato da alpha."
        )

    if n == 1:

        if beta == 1:
            print("Logaritmo discreto: x = 0")
            return 0

        raise ValueError("Nessuna soluzione.")

    factors = factorize(n)

    print("\nFattorizzazione dell'ordine:")

    for q, c in factors.items():
        print(f"{q}^{c}")

    remainders = []
    moduli = []

    for q, c in factors.items():

        digits = pohlig_hellman_prime_power(
            group, n, alpha, beta, q, c
        )

        x = sum(
            a_j * (q ** j)
            for j, a_j in enumerate(digits)
        )

        remainders.append(x)
        moduli.append(q ** c)

        print(f"x = {x} mod {q ** c}")

    result = chinese_remainder_theorem(
        remainders, moduli
    )

    print("\n========== RISULTATO ==========")

    print(f"Logaritmo discreto: x = {result}")

    print("Verifica:", pow(alpha, result, p) == beta)

    return result


# ==========================================
# 11. GENERAZIONE PARAMETRI CASUALI
# ==========================================

def generate_random_parameters(group):

    p = group.p

    # Generazione alpha con ordine maggiore di 1
    alpha = random.choice(range(2, p))

    n = multiplicative_order(alpha, group)

    # Generazione esponente casuale
    x = random.randrange(n)

    # Calcolo beta
    beta = pow(alpha, x, p)

    print("\n========== PARAMETRI CASUALI ==========")

    print(f"Alpha generato: {alpha}")
    print(f"Ordine di alpha: {n}")
    print(f"Esponente segreto x: {x}")
    print(f"Beta generato: {beta}")

    return alpha, beta


# ==========================================
# 12. PROGRAMMA PRINCIPALE
# ==========================================

if __name__ == "__main__":

    print("====================================")
    print(" CAMPI FINITI E POHLIG-HELLMAN")
    print("====================================")

    # Numero di campi
    while True:

        try:

            num_fields = int(
                input("\nQuanti campi finiti vuoi costruire? ")
            )

            if num_fields > 0:
                break

            print("Inserire un numero positivo.")

        except ValueError:

            print("Inserire un numero valido.")

    # Elaborazione campi
    for i in range(num_fields):

        print("\n====================================")
        print(f"CAMPO FINITO NUMERO {i + 1}")
        print("====================================")

        # Scelta modalità
        while True:

            mode = input(
                "\nVuoi inserire i parametri manualmente "
                "o generarli casualmente? (M/R): "
            ).strip().upper()

            if mode in ("M", "R"):
                break

            print("Scelta non valida.")

        # ==================================
        # INSERIMENTO MANUALE
        # ==================================

        if mode == "M":

            while True:

                try:

                    p = int(input("Inserisci il primo p: "))

                    field = FiniteField(p)

                    break

                except ValueError as e:

                    print(e)

        # ==================================
        # GENERAZIONE CASUALE
        # ==================================

        else:

            while True:

                try:

                    minimum = int(
                        input("Inserisci il limite minimo per p: ")
                    )

                    maximum = int(
                        input("Inserisci il limite massimo per p: ")
                    )

                    if minimum > maximum:
                        raise ValueError("Intervallo non valido.")

                    if maximum < 3:
                        raise ValueError("Il limite massimo deve essere almeno 3.")

                    p = random_prime(
                        max(3, minimum),
                        maximum
                    )

                    print(f"\nNumero primo generato: {p}")

                    field = FiniteField(p)

                    break

                except ValueError as e:

                    print(e)

        # ==================================
        # ESTRAZIONE GRUPPO MOLTIPLICATIVO
        # ==================================

        group = MultiplicativeGroup(field)

        # ==================================
        # SCELTA ALPHA E BETA
        # ==================================

        if mode == "M":

            alpha = int(input("\nInserisci alpha: "))

            beta = int(input("Inserisci beta: "))

        else:

            alpha, beta = generate_random_parameters(group)

        # ==================================
        # ESECUZIONE POHLIG-HELLMAN
        # ==================================

        try:

            pohlig_hellman(group, alpha, beta)

        except ValueError as e:

            print(f"\nErrore: {e}")

        print("\nFine elaborazione campo.")

    print("\n====================================")
    print("ELABORAZIONE COMPLETATA")
    print("====================================")      