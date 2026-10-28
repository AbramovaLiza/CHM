import math


def f1(x1, x2):
    return (x1 ** 2 + 4) * x2 - 8


def f2(x1, x2):
    return (x1 - 2) ** 2 + (x2 - 2) ** 2 - 4


def det(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


with open("input.txt") as file_input:
    x1_n = float(file_input.readline())
    x2_n = float(file_input.readline())
    x1_iter = x1_n
    x2_iter = x2_n
    eps = float(file_input.readline())


# ньютон
k_n = 0

while True:

    F1 = f1(x1_n, x2_n)
    F2 = f2(x1_n, x2_n)

    J = [
        [2 * x1_n * x2_n, x1_n ** 2 + 4],
        [2 * (x1_n - 2), 2 * (x2_n - 2)]
    ]

    A1 = [
        [F1, x1_n ** 2 + 4],
        [F2, 2 * (x2_n - 2)]
    ]

    A2 = [
        [2 * x1_n * x2_n, F1],
        [2 * (x1_n - 2), F2]
    ]

    det_J = det(J)

    if abs(det_J) < 1e-12:
        raise ValueError("Определитель матрицы Якоби равен нулю. Метод Ньютона не может продолжить вычисления.")

    new_x1_n = x1_n - det(A1) / det_J
    new_x2_n = x2_n - det(A2) / det_J

    delta_n = max(abs(new_x1_n - x1_n), abs(new_x2_n - x2_n))

    k_n += 1

    x1_n = new_x1_n
    x2_n = new_x2_n

    if delta_n <= eps:
        break


# метод простой итерации
# x1 = 2 + sqrt(4 - (x2 - 2)^2),  x2 = 8 / (x1^2 + 4)
k_iter = 0
q = abs((0.6 - 2) / math.sqrt(4 - (0.6 - 2) ** 2))

while True:

    new_x1_iter = 2 + math.sqrt(4 - (x2_iter - 2) ** 2)
    new_x2_iter = 8 / (x1_iter ** 2 + 4)

    delta_iter = max(
        abs(new_x1_iter - x1_iter),
        abs(new_x2_iter - x2_iter)
    )

    k_iter += 1

    x1_iter = new_x1_iter
    x2_iter = new_x2_iter

    if q / (1 - q) * delta_iter <= eps:
        break


with open("output.txt", "w", encoding="utf-8") as file_output:
    file_output.write(f"Корень x1 (метод Ньютона): {x1_n:.6f}\n")
    file_output.write(f"Корень x2 (метод Ньютона): {x2_n:.6f}\n")
    file_output.write(f"Количество итераций (метод Ньютона): {k_n}\n")

    file_output.write(f"Корень x1 (метод простой итерации): {x1_iter:.6f}\n")
    file_output.write(f"Корень x2 (метод простой итерации): {x2_iter:.6f}\n")
    file_output.write(f"Количество итераций (метод простой итерации): {k_iter}\n")
