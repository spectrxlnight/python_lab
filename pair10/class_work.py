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
        self.students.append(student)

    def remove_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                return True
        return False

    def find_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                return student
        return None

    def show_students(self):
        for student in self.students:
            print(student.info())

    def average_rating(self):
        if len(self.students) == 0:
            return 0
        total = 0
        for student in self.students:
            total += student.average()
        return total / len(self.students)


def example1():
    person = Person("Ivan")
    print(person.name)


def example2():
    student = Student("Anna", "IT-10")
    teacher = Teacher("Olena", "Python")
    print(student.info())
    print(teacher.info())


def example3():
    student = Student("Anna", "IT-10")
    print(student.name, student.group)


def example4():
    person = Person("Ivan")
    print(person.info())


def example5():
    student = Student("Anna", "IT-10")
    teacher = Teacher("Olena", "Python")
    print(student.info())
    print(teacher.info())


def example6():
    people = [
        Person("Ivan"),
        Student("Anna", "IT-10"),
        Teacher("Olena", "Python"),
    ]
    for person in people:
        print(person.info())


def example7():
    teacher = Teacher("Olena", "Python")
    course = Course("Основи Python", teacher)
    print(course.title)
    print(course.teacher.info())


def example8():
    teacher = Teacher("Olena", "Python")
    course = Course("Основи Python", teacher)
    course.add_student(Student("Anna", "IT-10"))
    course.add_student(Student("Ivan", "IT-10"))
    course.show_students()


def example9():
    teacher = Teacher("Olena", "Python")
    course = Course("Основи Python", teacher)
    course.add_student(Student("Anna", "IT-10"))
    course.add_student(Student("Ivan", "IT-10"))
    course.remove_student("Ivan")
    course.show_students()


def example10():
    teacher = Teacher("Olena", "Python")
    course = Course("Основи Python", teacher)
    course.add_student(Student("Anna", "IT-10"))
    student = course.find_student("Anna")
    if student:
        print(student.info())
    else:
        print("Учня не знайдено.")


def example11():
    teacher = Teacher("Olena", "Python")
    course = Course("Основи Python", teacher)
    anna = Student("Anna", "IT-10")
    ivan = Student("Ivan", "IT-10")
    anna.add_grade(10)
    anna.add_grade(12)
    ivan.add_grade(9)
    ivan.add_grade(10)
    course.add_student(anna)
    course.add_student(ivan)
    print(f"Середній бал курсу: {course.average_rating():.2f}")


def example12():
    teacher = Teacher("Olena", "Python")
    course = Course("Основи Python", teacher)

    while True:
        print("\n1 - Додати студента")
        print("2 - Показати студентів")
        print("3 - Знайти студента")
        print("0 - Вихід")
        choice = input("Ваш вибір: ")

        if choice == "1":
            name = input("ПІБ: ")
            group = input("Група: ")
            course.add_student(Student(name, group))
        elif choice == "2":
            course.show_students()
        elif choice == "3":
            name = input("ПІБ для пошуку: ")
            student = course.find_student(name)
            if student:
                print(student.info())
            else:
                print("Учня не знайдено.")
        elif choice == "0":
            break
        else:
            print("Невідомий пункт меню.")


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
    ]

    for number, example in enumerate(examples, start=1):
        print(f"--- Приклад {number} ---")
        example()
        print()

    print("--- Приклад 12 ---")
    example12()
