import math

def input_positive_int(prompt):
    """Ввод целого положительного числа с контролем."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Ошибка: число должно быть положительным.")
                continue
            return value
        except ValueError:
            print("Ошибка: введите целое число.")

def input_nonnegative_int(prompt):
    """Ввод целого неотрицательного числа с контролем."""
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Ошибка: число должно быть неотрицательным.")
                continue
            return value
        except ValueError:
            print("Ошибка: введите целое число.")

def input_array(n):
    """Формирование массива из n целых неотрицательных чисел."""
    arr = []
    print(f"Введите {n} целых неотрицательных чисел:")
    for i in range(n):
        arr.append(input_nonnegative_int(f"Элемент [{i + 1}]: "))
    return arr

def max_min_with_indices(arr):
    """Возвращает (max_val, max_indices, min_val, min_indices)."""
    if not arr:
        return None, [], None, []
    max_val = max(arr)
    min_val = min(arr)
    max_indices = [i for i, x in enumerate(arr) if x == max_val]
    min_indices = [i for i, x in enumerate(arr) if x == min_val]
    return max_val, max_indices, min_val, min_indices

def sum_and_product(arr):
    """Возвращает сумму и произведение всех элементов."""
    total_sum = sum(arr)
    product = 1
    for x in arr:
        product *= x
    return total_sum, product

def arithmetic_mean(arr):
    """Среднее арифметическое."""
    if not arr:
        return 0
    return sum(arr) / len(arr)

def geometric_mean(arr):
    """Среднее геометрическое (0, если есть хотя бы один ноль)."""
    if not arr:
        return 0
    if 0 in arr:
        return 0.0
    product = math.prod(arr)  # Доступно с Python 3.8+
    return product ** (1 / len(arr))

def count_even_odd(arr):
    """Возвращает количество чётных и нечётных элементов."""
    even = sum(1 for x in arr if x % 2 == 0)
    odd = len(arr) - even
    return even, odd

def search_value(arr, value):
    """Возвращает (count, indices) для заданного значения."""
    indices = [i for i, x in enumerate(arr) if x == value]
    return len(indices), indices

def insertion_sort_asc(arr):
    """Сортировка вставками по возрастанию (возвращает новый список)."""
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def insertion_sort_desc(arr):
    """Сортировка вставками по убыванию (возвращает новый список)."""
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] < key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def main():
    print("Программа обработки одномерного массива целых неотрицательных чисел.")
    n = input_positive_int("Введите размер массива N: ")
    arr = input_array(n)

    print("\nИсходный массив:", arr)

    # 1. Максимум/минимум и индексы
    max_val, max_idx, min_val, min_idx = max_min_with_indices(arr)
    print("\n--- Задача 1 ---")
    print(f"Максимальный элемент: {max_val}, индексы: {max_idx}")
    print(f"Минимальный элемент: {min_val}, индексы: {min_idx}")

    # 2. Сумма и произведение
    total_sum, total_product = sum_and_product(arr)
    print("\n--- Задача 2 ---")
    print(f"Сумма элементов: {total_sum}")
    print(f"Произведение элементов: {total_product}")

    # 3. Средние значения
    print("\n--- Задача 3 ---")
    print(f"Среднее арифметическое: {arithmetic_mean(arr):.4f}")
    geom = geometric_mean(arr)
    print(f"Среднее геометрическое: {geom:.4f}" if geom != 0 else "Среднее геометрическое: 0.0 (присутствует ноль)")

    # 4. Чётные/нечётные
    even_cnt, odd_cnt = count_even_odd(arr)
    print("\n--- Задача 4 ---")
    print(f"Количество чётных элементов: {even_cnt}")
    print(f"Количество нечётных элементов: {odd_cnt}")

    # 5. Поиск значения
    print("\n--- Задача 5 ---")
    search_val = input_nonnegative_int("Введите значение для поиска: ")
    count, indices = search_value(arr, search_val)
    if count == 0:
        print(f"Элемент {search_val} не найден в массиве.")
    else:
        print(f"Элемент {search_val} встречается {count} раз(а).")
        print(f"Индексы: {indices}")

    # 6. Сортировка
    print("\n--- Задача 6 ---")
    sorted_asc = insertion_sort_asc(arr)
    sorted_desc = insertion_sort_desc(arr)
    print(f"Массив, отсортированный по возрастанию: {sorted_asc}")
    print(f"Массив, отсортированный по убыванию:    {sorted_desc}")

if __name__ == "__main__":
    main()