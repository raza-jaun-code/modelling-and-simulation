def convert_to_rate(value, mode, unit):
    """
    mode = "rate"  → user enters λ or μ directly
    mode = "mean"  → user enters mean time (1/λ or 1/μ)

    unit = "min", "hour", "day"
    """
    # Unit conversion factor
    if unit == "Min":
        factor = 1
    elif unit == "Hour":
        factor = 1/60       # per hour → per minute
    elif unit == "Day":
        factor = 1/1440     # per day → per minute
    else:
        raise ValueError("Invalid time unit")

    if mode == "Rate":
        return value * factor   # λ or μ directly converted to per minute

    elif mode == "Mean":
        return 1 / (value * factor)   # mean time → rate

    else:
        raise ValueError("Invalid mode (must be 'rate' or 'mean')")
