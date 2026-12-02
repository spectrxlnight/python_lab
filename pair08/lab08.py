def task1():
    print("--- Завдання 1 ---")
    try:
        first = float(input("A: "))
        second = float(input("B: "))
        operation = input("Операція: ").strip()

        if operation == "+":
            result = first + second
        elif operation == "-":
            result = first - second
        elif operation == "*":
            result = first * second
        elif operation == "/":
            result = first / second
        else:
            raise ValueError("невідома операція.")

        print("Результат:", result)
    except ZeroDivisionError:
        print("Помилка: на нуль ділити не можна.")
    except ValueError as error:
        if str(error) == "невідома операція.":
            print("Помилка:", error)
        else:
            print("Помилка: потрібно ввести числа.")
    print()


def input_grade():
    while True:
        try:
            grade = int(input("Оцінка: "))
            if grade < 1 or grade > 12:
                raise ValueError("оцінка повинна бути від 1 до 12.")
            return grade
        except ValueError as error:
            if str(error) == "оцінка повинна бути від 1 до 12.":
                print("Помилка:", error)
            else:
                print("Помилка: потрібно ввести ціле число.")


def task2():
    print("--- Завдання 2 ---")
    grade = input_grade()
    print("Прийнято:", grade)
    print()


def task3():
    print("--- Завдання 3 ---")
    students = ["Анна", "Іван", "Олена", "Максим", "Софія"]
    grades = {
        "математика": 11,
        "українська мова": 10,
        "англійська мова": 12,
        "інформатика": 11,
    }

    try:
        choice = int(input("1 - учень, 2 - предмет: "))
        if choice == 1:
            index = int(input("Індекс: "))
            if index < 0 or index >= len(students):
                raise IndexError
            print("Учень:", students[index])
        elif choice == 2:
            subject = input("Предмет: ").strip().lower()
            print("Оцінка:", grades[subject])
        else:
            print("Помилка: невідомий пункт меню.")
    except ValueError:
        print("Помилка: потрібно ввести ціле число.")
    except IndexError:
        print("Помилка: учня з таким індексом немає.")
    except KeyError:
        print("Помилка: предмета з такою назвою немає.")
    print()


def read_students(filename):
    records = []
    skipped = 0

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for number, line in enumerate(file, start=1):
                original = line.rstrip("\n")
                try:
                    fields = original.split(";")
                    if len(fields) != 3:
                        raise ValueError("неправильна кількість полів")

                    surname, name, score_text = [field.strip() for field in fields]
                    if not surname or not name or not score_text:
                        raise ValueError("не всі поля заповнені")

                    try:
                        score = int(score_text)
                    except ValueError:
                        raise ValueError("бал не є цілим числом")

                    if score < 0 or score > 100:
                        raise ValueError("бал поза діапазоном")

                    records.append((surname, name, score))
                except ValueError as error:
                    skipped += 1
                    print(f"Рядок {number} пропущено: {error}.")
    except FileNotFoundError:
        print(f"Помилка: файл {filename} не знайдено.")
        return None, 0

    return records, skipped


def write_report(filename, records):
    records.sort(key=lambda student: student[2], reverse=True)
    with open(filename, "w", encoding="utf-8") as file:
        for surname, name, score in records:
            file.write(f"{surname};{name};{score}\n")


def task4():
    print("--- Завдання 4 ---")
    records, skipped = read_students("students.txt")
    if records is None:
        print()
        return

    write_report("report.txt", records)
    print("Правильних записів:", len(records))
    print("Пропущено:", skipped)
    print("Створено report.txt")
    print()


if __name__ == "__main__":
    task1()
    task2()
    task3()
    task4()
