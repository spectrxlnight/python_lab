def example1():
    try:
        number = int(input("Число: "))
        print("Ви ввели:", number)
    except ValueError:
        print("Помилка: введіть ціле число.")


def example2():
    try:
        first = float(input("A: "))
        second = float(input("B: "))
        print("Результат:", first / second)
    except ValueError:
        print("Потрібно ввести числа.")
    except ZeroDivisionError:
        print("На нуль ділити не можна.")


def example3():
    numbers = [10, 20, 30]
    try:
        index = int(input("Індекс: "))
        print(numbers[index])
    except ValueError:
        print("Індекс повинен бути цілим числом.")
    except IndexError:
        print("Такого індексу немає.")


def example4():
    prices = {"apple": 35, "banana": 52}
    product = input("Товар: ")
    try:
        print("Ціна:", prices[product])
    except KeyError:
        print("Товар не знайдено.")
    print("Через get():", prices.get(product, "немає даних"))


def example5():
    try:
        with open("data.txt", "r", encoding="utf-8") as file:
            print(file.read())
    except FileNotFoundError:
        print("Файл data.txt не знайдено.")


def example6():
    try:
        first = int(input("A: "))
        second = int(input("B: "))
        result = first / second
    except ValueError:
        print("A і B повинні бути цілими числами.")
    except ZeroDivisionError:
        print("B не може дорівнювати нулю.")
    else:
        print("Результат:", result)


def example7():
    try:
        age = int(input("Вік: "))
    except ValueError:
        print("Некоректне число.")
    else:
        print("Дані прийнято.")
        print("Через 5 років:", age + 5)


def example8():
    file = None
    try:
        file = open("data.txt", "r", encoding="utf-8")
        print(file.read())
    except FileNotFoundError:
        print("Файл не знайдено.")
    finally:
        if file is not None:
            file.close()
        print("Спробу роботи з файлом завершено.")


def safe_int_input(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Введіть ціле число.")


def example9():
    count = safe_int_input("Кількість: ")
    print("Кількість:", count)


def check_age(age):
    if age < 0 or age > 120:
        raise ValueError("Некоректний вік.")
    return age


def example10():
    try:
        age = int(input("Вік: "))
        check_age(age)
        print("Вік прийнято.")
    except ValueError as error:
        print("Помилка:", error)


def input_grade():
    while True:
        try:
            grade = int(input("Оцінка 1..12: "))
            if grade < 1 or grade > 12:
                raise ValueError("Оцінка поза діапазоном.")
            return grade
        except ValueError as error:
            print("Помилка:", error)


def example11():
    grade = input_grade()
    print("Прийнято:", grade)


def show_menu():
    print("1 - Додати")
    print("2 - Переглянути")
    print("0 - Вихід")


def example12():
    while True:
        show_menu()
        try:
            choice = int(input("Ваш вибір: "))
            if choice not in [0, 1, 2]:
                raise ValueError("Невідомий пункт меню.")
        except ValueError as error:
            print("Помилка:", error)
            continue

        if choice == 0:
            print("Завершення програми.")
            break
        if choice == 1:
            print("Додавання даних...")
        if choice == 2:
            print("Перегляд даних...")


if __name__ == "__main__":
    examples = [
        example1,
        example2,
        example3,
        example4,
        example5,
        example6,
        example7,
        example8,
        example9,
        example10,
        example11,
        example12,
    ]

    for number, example in enumerate(examples, start=1):
        print(f"--- Приклад {number} ---")
        example()
        print()
