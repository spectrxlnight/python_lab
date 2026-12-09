class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def info(self):
        print(
            f"{self.width} x {self.height}: площа = {self.area()}, "
            f"периметр = {self.perimeter()}"
        )


class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
        else:
            print(f"Оцінка {grade} не додається.")

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name}: {self.grades}, середній = {self.average():.2f}"


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print(f"Помилка: сума поповнення {amount} некоректна")
            return
        self.balance += amount
        print(f"{self.owner}: поповнення на {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            print(f"Помилка: сума списання {amount} некоректна")
            return
        if amount > self.balance:
            print(f"Помилка: недостатньо коштів для -{amount}")
            return
        self.balance -= amount
        print(f"{self.owner}: списання {amount}")

    def info(self):
        print(f"{self.owner}: баланс {self.balance}")


def task1():
    print("--- Завдання 1 ---")
    first = Rectangle(5, 3)
    second = Rectangle(10, 4)
    first.info()
    second.info()
    print()


def task2():
    print("--- Завдання 2 ---")
    student = Student("Ivan Petrenko")
    student.add_grade(10)
    student.add_grade(12)
    student.add_grade(15)
    student.add_grade(9)
    print(student)
    print()


def task3():
    print("--- Завдання 3 ---")
    students = [
        Student("Anna"),
        Student("Ivan"),
        Student("Olha"),
        Student("Maksym"),
        Student("Sofia"),
    ]
    grades = [
        [10, 11, 11],
        [9, 10, 9, 10],
        [11, 12, 11],
        [8, 10, 9],
        [11, 12, 11],
    ]

    for student, student_grades in zip(students, grades):
        for grade in student_grades:
            student.add_grade(grade)

    for student in students:
        print(f"{student.name} - {student.average():.2f}")

    best_average = max(student.average() for student in students)
    best_students = [
        student for student in students if student.average() == best_average
    ]

    print("Найкращий результат:")
    for student in best_students:
        print(f"{student.name} - {student.average():.2f}")
    print()


def task4():
    print("--- Завдання 4 ---")
    first = BankAccount("Ivan", 1000)
    second = BankAccount("Olha", 700)

    first.deposit(500)
    first.withdraw(300)
    first.withdraw(2000)
    first.deposit(0)

    second.withdraw(200)
    second.deposit(100)
    second.withdraw(-50)

    first.info()
    second.info()


if __name__ == "__main__":
    task1()
    task2()
    task3()
    task4()
