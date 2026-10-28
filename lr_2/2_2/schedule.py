import numpy as np
import matplotlib.pyplot as plt


def y2_from_x1(x1):
    return 8 / (x1 ** 2 + 4)


t = np.linspace(0, 2 * np.pi, 10000)
x1_circle = 2 + 2 * np.cos(t)
x2_circle = 2 + 2 * np.sin(t)

x1 = np.linspace(0, 4.5, 10000)

plt.plot(x1_circle, x2_circle, label="(x1 - 2)^2 + (x2 - 2)^2 = 4")
plt.plot(x1, y2_from_x1(x1), label="x2 = 8 / (x1^2 + 4)")

plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)

plt.xlabel("x1")
plt.ylabel("x2")
plt.title("Графическое решение системы нелинейных уравнений")

plt.grid(True)
plt.legend()
plt.axis("equal")
plt.show()
