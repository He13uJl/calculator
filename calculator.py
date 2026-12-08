def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def show_menu():
    print("1) Сложение")
    print("2) Вычитание")
    print("3) Умножение")
    print("4) Деление")
    print("0) Выход")

def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Ошибка: введите число.")

HISTORY = []

def add_to_history(expr):
    HISTORY.append(expr)

def show_history():
    if not HISTORY:
        print("История пуста")
        return
    for i, item in enumerate(HISTORY, 1):
        print(f"{i}. {item}")

def main():
    print("Calculator 1.0.0")
    while True:
        show_menu()
        choice = input("Выберите операцию: ")

        if choice == "0":
            print("До свидания!")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Неизвестная операция.")
            continue

        a = read_number("a = ")
        b = read_number("b = ")

        if choice == "1":
            result = add(a, b)
        elif choice == "2":
            result = subtract(a, b)
        elif choice == "3":
            result = multiply(a, b)
        else:
            result = divide(a, b)

        print("Результат:", result)

if __name__ == "__main__":
    main()
