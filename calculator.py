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


def main():
    print("Calculator")
    while True:
        show_menu()
        choice = input("Выберите операцию: ")
        if choice == "0":
            break
if __name__ == "__main__":
    main()
