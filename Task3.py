import sys

def count_lines_and_chars(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден.")
        return
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return

    total_chars = len(content)
    newline_count = content.count('\n')

    # Определяем количество строк
    if total_chars == 0:
        lines = 0
    elif content[-1] == '\n':
        lines = newline_count
    else:
        lines = newline_count + 1

    print(f"Строк: {lines}")
    print(f"Символов: {total_chars}")

def main():
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        filename = input("Введите имя файла: ").strip()
        if not filename:
            print("Имя файла не может быть пустым.")
            return

    count_lines_and_chars(filename)

if __name__ == "__main__":
    main()