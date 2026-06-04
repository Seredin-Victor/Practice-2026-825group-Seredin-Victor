#!/usr/bin/env python3
import math
import sys
import matplotlib.pyplot as plt

def agm(a, b, eps=1e-15):
    while abs(a - b) > eps:
        a, b = (a + b) * 0.5, math.sqrt(a * b)
    return a

def K(k):
    if k < 0 or k > 1:
        raise ValueError("k должно быть в диапазоне [0, 1]")
    if k == 1.0:
        return float('inf')
    if k > 0.999999:
        kp = math.sqrt(1.0 - k * k)
        if kp < 1e-12:
            return float('inf')
        L = math.log(4.0 / kp)
        return L + (L - 1.0) * (kp * kp) * 0.25
    a0 = 1.0
    b0 = math.sqrt(1.0 - k * k)
    a = agm(a0, b0)
    return math.pi / (2.0 * a)

def T(phi0, L):
    g = 9.8
    # Приводим угол к диапазону [0, π] (физически осмысленный)
    phi = phi0 % (2 * math.pi)
    if phi > math.pi:
        phi = 2 * math.pi - phi
    k = math.sin(phi * 0.5)   # теперь 0 <= k <= 1
    Kk = K(k)
    if math.isinf(Kk):
        return 1e100
    return 4.0 * math.sqrt(L / g) * Kk

def main():
    if len(sys.argv) == 1:
        print("Введите a b N (через пробел):")
        a, b, N = map(float, input().split())
        N = int(N)
    elif len(sys.argv) == 4:
        a = float(sys.argv[1])
        b = float(sys.argv[2])
        N = int(sys.argv[3])
    else:
        print("Использование: ./calc a b N")
        sys.exit(1)

    if a >= b:
        print("a должно быть меньше b")
        sys.exit(1)

    # Предупреждение, если углы выходят за физический диапазон
    if a < 0 or b > math.pi:
        print("Внимание: физически осмысленный диапазон углов [0, π]. Углы > π будут приведены симметрично.")

    h = (b - a) / 1000.0
    x_vals = [a + i * h for i in range(1001)]

    print(f"Введите {N} значений длины нити ℓ (в метрах):")
    z_vals = []
    while len(z_vals) < N:
        line = input().strip()
        if not line:
            continue
        parts = line.split()
        for part in parts:
            if len(z_vals) >= N:
                break
            try:
                val = float(part)
                if val <= 0:
                    print("Длина должна быть положительной. Повторите ввод.")
                    z_vals.clear()
                    break
                z_vals.append(val)
            except ValueError:
                print("Ошибка ввода числа. Повторите.")
                z_vals.clear()
                break
        if 0 < len(z_vals) < N:
            print(f"Осталось ввести {N - len(z_vals)} значений:")

    m = float('inf')
    M = -float('inf')
    all_data = []

    for idx, L in enumerate(z_vals, start=1):
        y_vals = []
        for x in x_vals:
            y = T(x, L)
            y_vals.append(y)
            if y < m:
                m = y
            if y > M:
                M = y

        filename = f"{idx}.txt"
        with open(filename, 'w') as f:
            f.write(f"#z = {L}\n")
            for x, y in zip(x_vals, y_vals):
                f.write(f"{x:.12f} {y:.12f}\n")
        print(f"Файл {filename} сохранён.")
        all_data.append((x_vals, y_vals, L))

    print(f"m = {m}")
    print(f"M = {M}")

    # Построение графиков
    plt.figure(figsize=(10, 6))
    for x, y, L in all_data:
        plt.plot(x, y, label=f"ℓ = {L} м")
    plt.xlabel("Начальный угол φ₀ (рад)")
    plt.ylabel("Период T (с)")
    plt.title("Зависимость периода колебаний математического маятника от начального угла")
    plt.legend()
    plt.grid(True)
    plt.savefig("period_graph.png", dpi=150)
    print("График сохранён в period_graph.png")
    plt.show()

if __name__ == "__main__":
    main()