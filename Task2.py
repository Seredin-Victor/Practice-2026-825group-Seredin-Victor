import numpy as np

def input_matrix(name: str) -> np.ndarray:
    """Ввод матрицы с клавиатуры."""
    print(f"\nВвод матрицы {name}:")
    while True:
        try:
            m = int(input("  Количество строк M: "))
            n = int(input("  Количество столбцов N: "))
            if m <= 0 or n <= 0:
                print("  Размеры должны быть положительными. Повторите ввод.")
                continue
            print(f"  Введите {m} строк по {n} вещественных неотрицательных чисел:")
            rows = []
            for i in range(m):
                while True:
                    row_str = input(f"    Строка {i+1}: ").strip().split()
                    if len(row_str) != n:
                        print(f"    Ошибка: Нужно {n} чисел. Повторите строку.")
                        continue
                    try:
                        row = [float(x) for x in row_str]
                        if any(x < 0 for x in row):
                            print("    Ошибка: числа должны быть >= 0. Повторите строку.")
                            continue
                        rows.append(row)
                        break
                    except ValueError:
                        print("    Ошибка: введите вещественные числа. Повторите строку.")
            return np.array(rows, dtype=float)
        except ValueError:
            print("  Ошибка: M и N должны быть целыми числами. Повторите ввод.")

def print_matrix(mat: np.ndarray, name: str = "Матрица") -> None:
    """Вывод матрицы."""
    print(f"{name}:")
    print(mat)

def main():
    # Ввод двух матриц
    A = input_matrix("A")
    B = input_matrix("B")

    print("\n" + "="*50)
    print("ИСХОДНЫЕ МАТРИЦЫ:")
    print_matrix(A, "A")
    print_matrix(B, "B")

    # 1. Ранги матриц
    rank_A = np.linalg.matrix_rank(A)
    rank_B = np.linalg.matrix_rank(B)
    print(f"\n1. Ранги матриц:\n   rank(A) = {rank_A}\n   rank(B) = {rank_B}")

    # 2. Транспонирование
    A_T = A.T
    B_T = B.T
    print("\n2. Транспонированные матрицы:")
    print_matrix(A_T, "A^T")
    print_matrix(B_T, "B^T")

    # 3. Квадратные матрицы: определитель, след, обратная
    print("\n3. Свойства квадратных матриц:")
    for name, mat in [("A", A), ("B", B)]:
        if mat.shape[0] == mat.shape[1]:
            print(f"\n   Матрица {name} квадратная (размер {mat.shape[0]}x{mat.shape[0]})")
            det = np.linalg.det(mat)
            trace = np.trace(mat)
            print(f"   Определитель: {det:.6f}")
            print(f"   След: {trace:.6f}")
            if abs(det) > 1e-12:
                inv = np.linalg.inv(mat)
                print("   Обратная матрица:")
                print(inv)
            else:
                print("   Определитель равен нулю → обратная матрица не существует.")
        else:
            print(f"\n   Матрица {name} не квадратная (размер {mat.shape[0]}x{mat.shape[1]}) → определитель, след и обратная матрица не вычисляются.")

    # 4. Проверка возможности операций и их выполнение
    print("\n4. Операции над матрицами:")

    # Равенство
    if A.shape == B.shape and np.allclose(A, B):
        print("   A == B: Да, матрицы равны (с точностью до 1e-9)")
    else:
        print("   A == B: Нет, матрицы не равны (размеры или элементы отличаются)")

    # Сложение
    if A.shape == B.shape:
        C_sum = A + B
        print(f"   Сложение возможно (размеры одинаковы). Результат A+B:")
        print_matrix(C_sum, "A+B")
    else:
        print(f"   Сложение невозможно: размеры A {A.shape} и B {B.shape} не совпадают.")

    # Произведение
    if A.shape[1] == B.shape[0]:
        C_prod = A @ B
        print(f"   Произведение возможно (число столбцов A = числу строк B). Результат A*B:")
        print_matrix(C_prod, "A·B")
    else:
        print(f"   Произведение A*B невозможно: число столбцов A ({A.shape[1]}) не равно числу строк B ({B.shape[0]}).")
    if B.shape[1] == A.shape[0]:
        C_prod2 = B @ A
        print(f"   Произведение B*A возможно. Результат B*A:")
        print_matrix(C_prod2, "B·A")
    else:
        print(f"   Произведение B*A невозможно: число столбцов B ({B.shape[1]}) не равно числу строк A ({A.shape[0]}).")

if __name__ == "__main__":
    main()