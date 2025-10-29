import numpy as np
import math

def calculate_years_to_target(initial_capital, target, returns):
    years_needed = {}
    for r in returns:
        years_needed[r] = calculate_years_needed(initial_capital, target, r)
    return years_needed

def calculate_growth(initial_capital, returns, max_years):
    growth_data = {}
    for r in returns:
        years = np.arange(0, max_years + 1)
        values = initial_capital * (1 + r) ** years
        growth_data[r] = values
    return growth_data

def calculate_years_needed(initial_capital: float, target: float, rate: float) -> float:
    """
    Years to reach `target` from `initial_capital` with compound growth at `rate` per year.
    - rate expressed as decimal (e.g., 0.07 for 7%).
    """
    if initial_capital <= 0 or target <= 0:
        raise ValueError("initial_capital and target must be > 0")
    if target <= initial_capital:
        return 0.0
    if rate <= -1.0:
        raise ValueError("rate must be > -100%")
    if rate == 0.0:
        return math.inf  # never reaches higher target without growth
    return math.log(target / initial_capital) / math.log(1.0 + rate)