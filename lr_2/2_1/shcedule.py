import numpy as np
import matplotlib.pyplot as plt


def y1(x):
    return 2 ** x


def y2(x):
    return 2 - x ** 2


x = np.linspace(0, 1.2, 10000)
plt.plot(x, y1(x), label="y = 2^x")
plt.plot(x, y2(x), label="y = 2 - x^2")

plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)

plt.xlabel("x")
plt.ylabel("y")
plt.title("Графическое решение уравнения")
plt.grid(True)
plt.legend()
plt.show()
