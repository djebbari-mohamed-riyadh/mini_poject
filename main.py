import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ---------------- Solver & helpers ----------------
def euler_maruyama(mu, sigma, X0, T, N):
    dt = T / N
    t = np.linspace(0, T, N + 1)
    X = np.zeros(N + 1)
    X[0] = X0
    for i in range(N):
        dW = np.random.randn() * np.sqrt(dt)
        X[i + 1] = X[i] + mu * X[i] * dt + sigma * X[i] * dW
    return t, X

def deterministic_solution(mu, X0, t):
    return X0 * np.exp(mu * t)

# ---------------- UI / plotting ----------------
def run_simulation():
    # Disable button after click
    run_button.config(state="disabled")

    mu = float(mu_var.get())
    sigma = float(sigma_var.get())
    X0 = float(x0_var.get())
    T = float(T_var.get())
    N = int(N_var.get())
    paths = int(paths_var.get())

    fig.clear()
    ax = fig.add_subplot(111)

    t = np.linspace(0, T, N + 1)
    ax.plot(t, deterministic_solution(mu, X0, t), "--", linewidth=2, label="Deterministic")
    for _ in range(paths):
        t, X = euler_maruyama(mu, sigma, X0, T, N)
        ax.plot(t, X, alpha=0.8)

    ax.set_title("Stochastic Differential Equation")
    ax.set_xlabel("Time (t)")
    ax.set_ylabel("X(t)")
    ax.grid(True)
    ax.legend()

    fig.tight_layout()
    canvas.draw()

# Reactivate button if any input changes
def reactivate_button(*args):
    run_button.config(state="normal")

# ---------------- Main window ----------------
window = tk.Tk()
window.title("SDE Simulator — Centered Parameters Grid")
window.geometry("700x700")
window.configure(bg="#858585")
window.grid_columnconfigure(0, weight=1)  # center content

# ---------- Centered Input Frame ----------
input_frame = ttk.LabelFrame(window, text="Parameters", padding=18)
input_frame.grid(row=0, column=0, pady=18, sticky="n")
input_frame.grid_columnconfigure(0, weight=1)
input_frame.grid_columnconfigure(1, weight=1)

# ---------- Variables ----------
mu_var = tk.StringVar(value="0.1")
sigma_var = tk.StringVar(value="0.3")
x0_var = tk.StringVar(value="1.0")
T_var = tk.StringVar(value="1")
N_var = tk.StringVar(value="1000")
paths_var = tk.StringVar(value="5")

params = [
    ("μ (drift):", mu_var),
    ("σ (diffusion):", sigma_var),
    ("X₀ (initial):", x0_var),
    ("T (time horizon):", T_var),
    ("N (steps):", N_var),
    ("Paths:", paths_var),
]

for i, (label_text, var) in enumerate(params):
    lbl = ttk.Label(input_frame, text=label_text, anchor="center", justify="center")
    lbl.grid(row=i, column=0, padx=12, pady=8, sticky="e")
    ent = ttk.Entry(input_frame, textvariable=var, width=12, justify="center")
    ent.grid(row=i, column=1, padx=12, pady=8, sticky="w")

# Attach traces to reactivate button
for var in [mu_var, sigma_var, x0_var, T_var, N_var, paths_var]:
    var.trace_add("write", reactivate_button)

# ---------- Controls ----------
controls_frame = ttk.Frame(window)
controls_frame.grid(row=1, column=0, pady=10)
run_button = ttk.Button(controls_frame, text="Run Simulation", command=run_simulation)
run_button.pack()

# ---------- Figure area ----------
fig = plt.Figure(figsize=(5, 3), dpi=100)
canvas = FigureCanvasTkAgg(fig, master=window)
canvas.get_tk_widget().grid(row=2, column=0, padx=10, pady=10)

window.mainloop()
