import os


class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"


class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group
        self.grades = []

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
            return True
        return False

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"


class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        if self.find_student(student.name):
            return False
        self.students.append(student)
        return True

    def remove_student(self, name):
        student = self.find_student(name)
        if student is None:
            return False
        self.students.remove(student)
        return True

    def find_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                return student
        return None

    def show_students(self):
        print(f"Курс: {self.title}")
        print(self.teacher.info())
        print("Студенти:")
        if len(self.students) == 0:
            print("Список порожній.")
            return
        for number, student in enumerate(self.students, start=1):
            print(f"{number}. {student.info()}")

    def add_grade_to_student(self, name, grade):
        student = self.find_student(name)
        if student is None:
            return False, "Учня не знайдено."
        if not student.add_grade(grade):
            return False, "Оцінка повинна бути від 1 до 12."
        return True, "Оцінку додано."

    def show_rating(self):
        if len(self.students) == 0:
            print("Рейтинг порожній.")
            return
        rating = sorted(self.students, key=lambda student: student.average(), reverse=True)
        print("Рейтинг:")
        for number, student in enumerate(rating, start=1):
            print(f"{number}. {student.name} — {student.average():.2f}")


# Завдання 1
def task1():
    first = Student("Anna Ivanenko", "IT-10")
    second = Student("Ivan Petrenko", "IT-11")
    print(first.info())
    print(second.info())


# Завдання 2
def task2():
    people = [
        Person("Ivan Komarov"),
        Student("Anna Ivanenko", "IT-10"),
        Student("Maksym Bondar", "IT-11"),
        Teacher("Olena Kovalenko", "Python"),
    ]
    for person in people:
        print(person.info())


# Завдання 3
def task3():
    teacher = Teacher("Olena Kovalenko", "Python")
    course = Course("Python", teacher)
    course.add_student(Student("Anna Ivanenko", "IT-10"))
    course.add_student(Student("Ivan Petrenko", "IT-10"))
    course.add_student(Student("Olha Shevchenko", "IT-11"))
    course.add_student(Student("Maksym Bondar", "IT-11"))
    course.add_student(Student("Anna Ivanenko", "IT-10"))
    course.remove_student("Maksym Bondar")
    course.show_students()


FILE_NAME = os.path.join(os.path.dirname(__file__), "course_data.txt")


def save_course(course):
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            for student in course.students:
                grades = ",".join(str(grade) for grade in student.grades)
                print(f"{student.name};{student.group};{grades}", file=file)
        print("Дані збережено.")
    except OSError as error:
        print(f"Помилка збереження: {error}")


def load_course(course):
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for number, line in enumerate(file, start=1):
                try:
                    name, group, grades_text = line.strip().split(";")
                    student = Student(name, group)
                    if grades_text:
                        for grade in grades_text.split(","):
                            value = int(grade)
                            if not student.add_grade(value):
                                raise ValueError("оцінка поза діапазоном")
                    course.add_student(student)
                except ValueError as error:
                    print(f"Помилка у рядку {number}: {error}")
    except FileNotFoundError:
        return
    except OSError as error:
        print(f"Помилка читання файла: {error}")


# Завдання 4
def menu():
    teacher = Teacher("Olena Kovalenko", "Python")
    course = Course("Python", teacher)
    load_course(course)

    while True:
        print("\n1 - Показати курс")
        print("2 - Додати студента")
        print("3 - Видалити студента")
        print("4 - Знайти студента")
        print("5 - Виставити оцінку")
        print("6 - Показати рейтинг")
        print("7 - Зберегти дані")
        print("0 - Вихід")
        choice = input("Ваш вибір: ")

        if choice == "1":
            course.show_students()
        elif choice == "2":
            name = input("ПІБ: ").strip()
            group = input("Група: ").strip()
            if not name or not group:
                print("ПІБ і група не можуть бути порожніми.")
            elif course.add_student(Student(name, group)):
                print("Студента додано.")
            else:
                print("Такий студент уже є.")
        elif choice == "3":
            name = input("ПІБ: ").strip()
            if course.remove_student(name):
                print("Студента видалено.")
            else:
                print("Учня не знайдено.")
        elif choice == "4":
            name = input("ПІБ: ").strip()
            student = course.find_student(name)
            if student:
                print(student.info())
                print(f"Оцінки: {student.grades}")
                print(f"Середній бал: {student.average():.2f}")
            else:
                print("Учня не знайдено.")
        elif choice == "5":
            name = input("ПІБ: ").strip()
            try:
                grade = int(input("Оцінка: "))
                result, message = course.add_grade_to_student(name, grade)
                print(message)
            except ValueError:
                print("Оцінка повинна бути цілим числом.")
        elif choice == "6":
            course.show_rating()
        elif choice == "7":
            save_course(course)
        elif choice == "0":
            break
        else:
            print("Невідомий пункт меню.")


if __name__ == "__main__":
    print("--- Завдання 1 ---")
    task1()
    print("\n--- Завдання 2 ---")
    task2()
    print("\n--- Завдання 3 ---")
    task3()
    print("\n--- Завдання 4 ---")
    menu()
