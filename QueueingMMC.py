import math

def MMC_Queueing(arrival_rate, service_rate, c):
    lambd = arrival_rate
    mu = service_rate
    rho = lambd / (c * mu)

    if rho >= 1:
        raise ValueError("System unstable (rho >= 1)")

    cp = c * rho  # same as a = λ/μ

    # Compute P0
    sum_terms = sum((cp**m) / math.factorial(m) for m in range(c))
    P0 = 1 / (sum_terms + (cp**c) / (math.factorial(c) * (1 - rho)))

    # Lq formula from PDF
    Lq = (P0 * (cp**c) * rho) / (math.factorial(c) * (1 - rho)**2)

    Wq = Lq / lambd
    Ws = Wq + 1 / mu
    Ls = lambd * Ws
    idle = P0

    return Lq, Wq, Ws, Ls, idle