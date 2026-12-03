import math


def factorize(n: int) -> dict[int, int]:
    """Scompone l'ordine n = prod(p_i^{c_i}) nei suoi fattori primi."""
    factors: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def find_digit(p: int, q: int, gamma: int, delta: int) -> int:
    """
    Approccio diretto O(q): calcola le potenze gamma^0, gamma^1, ..., gamma^{q-1} (mod p)
    finché non trova l'esponente i tale che gamma^i == delta (mod p).
    """
    curr = 1  # gamma^0
    for i in range(q):
        if curr == delta:
            return i
        curr = (curr * gamma) % p
    raise ValueError("Nessuna cifra i trovata in {0, ..., q - 1}.")


def pohlig_hellman_prime_power(
    p: int, n: int, alpha: int, beta: int, q: int, c: int
) -> list[int]:
    """
    Algorithm 7.3: POHLIG-HELLMAN(G, n, alpha, beta, q, c).
    Restituisce le cifre (a_0, ..., a_{c-1}) in base q di x = log_alpha(beta) mod q^c.
    """
    gamma = pow(alpha, n // q, p)      # base gamma = alpha^(n/q) mod p
    alpha_inv = pow(alpha, -1, p)      # alpha^(-1) mod p
    beta_j = beta % p
    digits: list[int] = []

    for j in range(c):
        # delta <- beta_j^(n / q^(j+1)) mod p   [Equazione (7.2)]
        delta = pow(beta_j, n // (q ** (j + 1)), p)

        # Trova i in {0, ..., q - 1} tale che delta == gamma^i (mod p)
        a_j = find_digit(p, q, gamma, delta)
        digits.append(a_j)

        # beta_{j+1} <- beta_j * alpha^(-a_j * q^j) mod p   [Equazione (7.3)]
        beta_j = (beta_j * pow(alpha_inv, a_j * (q ** j), p)) % p

    return digits


def chinese_remainder_theorem(remainders: list[int], moduli: list[int]) -> int:
    """Ricompone a mod M a partire dalle congruenze a == a_i (mod m_i)."""
    M = math.prod(moduli)
    a = 0
    for a_i, m_i in zip(remainders, moduli):
        M_i = M // m_i
        y_i = pow(M_i, -1, m_i)
        a = (a + a_i * M_i * y_i) % M
    return a


def pohlig_hellman(p: int, alpha: int, beta: int, n: int | None = None) -> int:
    """
    Algoritmo completo di Pohlig-Hellman in Z_p^* (default n = p - 1 per p primo):
    1. Fattorizza n = prod(q_i^{c_i})
    2. Calcola a mod q_i^{c_i} = sum(a_j * q_i^j) tramite Algorithm 7.3
    3. Ricompone a mod n con il Teorema Cinese del Resto.
    """
    if n is None:
        n = p - 1

    remainders: list[int] = []
    moduli: list[int] = []

    for q, c in factorize(n).items():
        digits = pohlig_hellman_prime_power(p, n, alpha, beta, q, c)
        x = sum(a_j * (q ** j) for j, a_j in enumerate(digits))  # x = a mod q^c
        remainders.append(x)
        moduli.append(q ** c)

    return chinese_remainder_theorem(remainders, moduli)


if __name__ == "__main__":

    # Esercizio 7.5 - Istanza 1: log_5(8563) in Z_28703 = 3909
    a1 = pohlig_hellman(28703, 5, 8563)
    print(f"[7.5(1)] log_5(8563) in Z_28703 = {a1} (Verifica: {pow(5, a1, 28703) == 8563})")

    # Esercizio 7.5 - Istanza 2: log_10(12611) in Z_31153 = 17102
    a2 = pohlig_hellman(31153, 10, 12611)
    print(f"[7.5(2)] log_10(12611) in Z_31153 = {a2} (Verifica: {pow(10, a2, 31153) == 12611})")