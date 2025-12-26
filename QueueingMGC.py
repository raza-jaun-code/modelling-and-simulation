import math

def MGC_Queueing(arrival_rate, service_rate, c, ServiceVariance):
    lambd = arrival_rate
    mu = service_rate
    rho = lambd / (c * mu)

    if rho >= 1:
        raise ValueError("System unstable")

    Cs2 = ServiceVariance / ((1/mu)**2)

    # -------- Single server M/G/1 --------
    if c == 1:
        Lq = ((lambd**2) * ServiceVariance + rho**2) / (2 * (1 - rho))
        Wq = Lq / lambd
        Ws = Wq + 1/mu
        Ls = lambd * Ws
        idle = 1 - rho
        return Lq, Wq, Ws, Ls, idle

    # -------- Multi-server: first compute MMC Wq --------
    cp = c * rho
    sum_terms = sum((cp**m) / math.factorial(m) for m in range(c))
    P0 = 1 / (sum_terms + (cp**c) / (math.factorial(c) * (1 - rho)))

    Wq_MMC = (P0 * (cp**c) * rho) / (math.factorial(c) * lambd * (1 - rho)**2)

    # M/G/c correction
    Wq = Wq_MMC * ((1 + Cs2) / 2)

    Lq = lambd * Wq
    Ws = Wq + 1/mu
    Ls = lambd * Ws
    idle = P0
    return Lq, Wq, Ws, Ls, idle