import math

def GGC_Queueing(arrival_rate, service_rate, c, ArrivalVariance, ServiceVariance):
    lambd = arrival_rate
    mu = service_rate
    rho = lambd / (c * mu)

    if rho >= 1:
        raise ValueError("System unstable")

    Ca2 = ArrivalVariance / ((1/lambd)**2)
    Cs2 = ServiceVariance / ((1/mu)**2)

    # -------- Single server --------
    if c == 1:
        numerator = rho**2 * (1 + Cs2) * (Ca2 + rho**2 * Cs2)
        denominator = 2 * (1 - rho) * (1 + rho**2 * Cs2)
        Lq = numerator / denominator
        Wq = Lq / lambd
        Ws = Wq + 1/mu
        Ls = lambd * Ws
        idle = 1 - rho
        return Lq, Wq, Ws, Ls, idle

    # -------- Multi-server (MMc first) --------
    cp = c * rho
    sum_terms = sum((cp**m)/math.factorial(m) for m in range(c))
    P0 = 1/(sum_terms + (cp**c)/(math.factorial(c)*(1-rho)))

    Wq_MMC = (P0*(cp**c)*rho)/(math.factorial(c)*lambd*(1-rho)**2)

    # G/G/c correction
    Wq = Wq_MMC * ((Ca2 + Cs2) / 2)

    Lq = lambd * Wq
    Ws = Wq + 1/mu
    Ls = lambd * Ws
    idle = P0
    return Lq, Wq, Ws, Ls, idle
