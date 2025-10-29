from tkinter import Tk, Label, Entry, Button, StringVar, messagebox, Frame
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from growth import calculate_years_needed

# Globals for embedded plot
canvas_widget = None

def _compute_horizon(initial_capital, target, returns):
    ys = []
    for r in returns:
        try:
            y = calculate_years_needed(initial_capital, target, r)
        except Exception:
            y = np.inf
        if np.isfinite(y):
            ys.append(y)
    return int(np.ceil(max(ys))) + 5 if ys else 50

def plot_growth_embedded(parent, initial_capital, target, returns):
    global canvas_widget

    if canvas_widget is not None:
        try:
            canvas_widget.destroy()
        except Exception:
            pass
        canvas_widget = None

    horizon = _compute_horizon(initial_capital, target, returns)

    fig = Figure(figsize=(7.0, 4.2), dpi=100)
    ax = fig.add_subplot(111)

    colors = matplotlib.cm.Set2(np.linspace(0, 1, max(3, len(returns))))
    years = np.arange(0, horizon + 1)
    for r, c in zip(returns, colors):
        values = initial_capital * (1 + r) ** years
        ax.plot(years, values / 1e6, color=c, linewidth=2, label=f'Interest {r*100:.1f}%')

    ax.axhline(y=target / 1e6, color='r', linestyle='--', label=f'Target: {target/1e6:.2f}M')
    ax.set_title('Asset Growth Over Time', fontsize=13)
    ax.set_xlabel('Years', fontsize=11)
    ax.set_ylabel('Asset Size (Millions)', fontsize=11)
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.legend(loc='best', fontsize=9)

    canvas = FigureCanvasTkAgg(fig, master=parent)
    canvas.draw()
    canvas_widget = canvas.get_tk_widget()
    canvas_widget.pack(fill="both", expand=True)

def on_calculate():
    try:
        # interpret inputs as multiples of 10,000 dollars
        init_10k = float(initial_capital_var.get())
        tgt_10k = float(target_var.get())

        initial_capital = init_10k * 10_000.0
        target = tgt_10k * 10_000.0

        parts = [p.strip() for p in returns_var.get().split(',')]
        returns = [float(p) for p in parts if p != ""]
        if not returns:
            raise ValueError("Empty returns list")
        if init_10k <= 0 or tgt_10k <= 0:
            raise ValueError("Values must be positive")
        if any(r <= -1.0 for r in returns):
            raise ValueError("Returns must be > -1 (e.g., 0.07 for 7%)")

        lines = []
        for r in returns:
            years_needed = calculate_years_needed(initial_capital, target, r)
            if np.isinf(years_needed):
                lines.append(f"{r*100:.1f}%: Target not reachable without growth.")
            else:
                lines.append(f"{r*100:.1f}%: ~{years_needed:.1f} years to reach target.")
        result_var.set("\n".join(lines))

        plot_growth_embedded(plot_frame, initial_capital, target, returns)

    except ValueError as e:
        messagebox.showerror("Input Error", f"Please enter valid values.\n{e}")

app = Tk()
app.title("Asset Growth Prediction")

# Inputs
initial_capital_var = StringVar()
target_var = StringVar()
returns_var = StringVar()
result_var = StringVar(value="")

# Defaults in units of 10k dollars (e.g., 100 = $1,000,000)
initial_capital_var.set("100")
target_var.set("500")
returns_var.set("0.05,0.07,0.10")

Label(app, text="Initial Capital (×10k $):").grid(row=0, column=0, sticky="w")
Entry(app, textvariable=initial_capital_var).grid(row=0, column=1, sticky="ew")

Label(app, text="Target Amount (×10k $):").grid(row=1, column=0, sticky="w")
Entry(app, textvariable=target_var).grid(row=1, column=1, sticky="ew")

Label(app, text="Returns (decimals, comma-separated):").grid(row=2, column=0, sticky="w")
Entry(app, textvariable=returns_var).grid(row=2, column=1, sticky="ew")

Label(
    app,
    text="Note: Enter amounts in units of 10,000 dollars (e.g., 100 = $1,000,000). "
         "Returns are decimal rates separated by commas (e.g., 0.05, 0.07, 0.10).",
    fg="gray",
    wraplength=420,
    justify="left"
).grid(row=3, column=0, columnspan=2, pady=(6, 0), sticky="w")

Label(app, text="Results:").grid(row=4, column=0, sticky="nw", pady=(6, 0))
Label(app, textvariable=result_var, justify="left").grid(row=4, column=1, sticky="w", pady=(6, 0))

# Plot area
plot_frame = Frame(app, width=600, height=350)
plot_frame.grid(row=5, column=0, columnspan=2, sticky="nsew", pady=(6, 0))

# Calculate button
Button(app, text="Calculate", command=on_calculate).grid(row=6, column=0, columnspan=2, pady=8)

# Layout stretch
app.columnconfigure(1, weight=1)
app.rowconfigure(5, weight=1)

app.mainloop()