import matplotlib.pyplot as plt
import numpy as np

def plot_growth(initial_capital, target, max_years, returns):
    colors = ['g', 'b', 'orange']
    plt.figure(figsize=(8, 5))

    for r, c in zip(returns, colors):
        years = np.arange(0, max_years + 1)
        values = initial_capital * (1 + r) ** years
        years_needed = np.log(target / initial_capital) / np.log(1 + r)
        plt.plot(years, values / 1e6, color=c, linewidth=2, label=f'Interest {int(r*100)}%')
        plt.text(min(years_needed, max_years-1), 20, f"{r*100:.0f}% → {years_needed:.1f} years", color=c, fontsize=10, ha='left', va='bottom')

    plt.axhline(y=10, color='r', linestyle='--', label='Target: 10M')
    plt.title('Asset Growth Over Time', fontsize=14)
    plt.xlabel('Years', fontsize=12)
    plt.ylabel('Asset Size (10K)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.show()