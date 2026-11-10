import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def f(x):
    return np.sin(x)


def lagrange(x, nodes):
    result = 0
    for i in range(4):
        term = f(nodes[i])
        for j in range(4):
            if i != j:
                term *= (x - nodes[j]) / (nodes[i] - nodes[j])
        result += term
    return result


def newton(x, nodes):
    y = f(np.array(nodes, dtype=float))
    n = len(nodes)

    for j in range(1, n):
        y[j:] = (y[j:] - y[j - 1:-1]) / (
            np.array(nodes[j:]) - np.array(nodes[:-j])
        )

    result = np.zeros_like(x, dtype=float) + y[0]
    term = np.ones_like(x, dtype=float)

    for i in range(1, n):
        term *= x - nodes[i - 1]
        result += y[i] * term

    return result


nodes = [0.1 * np.pi, 0.2 * np.pi, 0.3 * np.pi, 0.4 * np.pi]
x_star = np.pi / 4

x = np.linspace(0.05 * np.pi, 0.45 * np.pi, 1000)

plt.plot(x, f(x), label="Исходная функция f(x)")
plt.plot(x, lagrange(x, nodes), label="Многочлен Лагранжа")
plt.plot(x, newton(x, nodes), "--", label="Многочлен Ньютона")

plt.scatter(nodes, f(np.array(nodes)), color="red",
            label="Узлы интерполяции", zorder=3)

plt.axvline(x_star, color="gray", linestyle=":",
            label="x* = π/4")

plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)

plt.xlabel("x")
plt.ylabel("y")
plt.title("Интерполяция функции sin(x), вариант а")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("schedule_a.png", dpi=150)
plt.close()
