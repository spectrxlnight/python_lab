def example1():
    class Student:
        pass

    student = Student()
    print(student)


def example2():
    class Student:
        def __init__(self, name):
            self.name = name
            self.grades = []

    student = Student("Anna")
    print(student.name)
    print(student.grades)


def example3():
    class Rectangle:
        def __init__(self, width, height):
            self.width = width
            self.height = height

    first = Rectangle(5, 3)
    second = Rectangle(10, 2)
    print(first.width, first.height)
    print(second.width, second.height)


def example4():
    class Rectangle:
        def __init__(self, width, height):
            self.width = width
            self.height = height

        def area(self):
            return self.width * self.height

    rectangle = Rectangle(5, 4)
    print(rectangle.area())


def example5():
    class Student:
        def __init__(self, name):
            self.name = name
            self.grades = []

        def add_grade(self, grade):
            if 1 <= grade <= 12:
                self.grades.append(grade)
            else:
                print("Некоректна оцінка.")

    student = Student("Anna")
    student.add_grade(11)
    student.add_grade(15)
    print(student.grades)


def example6():
    class Student:
        def __init__(self, name, grades):
            self.name = name
            self.grades = grades

        def average(self):
            if len(self.grades) == 0:
                return 0
            return sum(self.grades) / len(self.grades)

    student = Student("Ivan", [9, 10, 11])
    print(student.average())


def example7():
    class Student:
        def __init__(self, name, grades):
            self.name = name
            self.grades = grades

        def __str__(self):
            return f"{self.name}: {self.grades}"

    student = Student("Olha", [10, 11, 12])
    print(student)


def example8():
    class Car:
        def __init__(self, model, speed):
            self.model = model
            self.speed = speed

        def accelerate(self, value):
            self.speed += value

    first = Car("Ford", 60)
    second = Car("Toyota", 70)
    first.accelerate(10)
    print(first.model, first.speed)
    print(second.model, second.speed)


def example9():
    class Book:
        def __init__(self, title, pages):
            self.title = title
            self.pages = pages

        def __str__(self):
            return f"{self.title}, {self.pages} сторінок"

    books = [Book("Кобзар", 240), Book("Тигролови", 320)]
    for book in books:
        print(book)


def example10():
    class Product:
        def __init__(self, name, price, quantity):
            self.name = name
            self.price = price
            self.quantity = quantity

    product = Product("Keyboard", 1200, 3)
    print(product.name)
    print(product.price)
    print(product.quantity)


def example11():
    class Product:
        def __init__(self, name, price, quantity):
            self.name = name
            self.price = price
            self.quantity = quantity

        def total_cost(self):
            return self.price * self.quantity

    product = Product("Mouse", 650, 4)
    print("Загальна вартість:", product.total_cost())


def example12():
    product_data = {"name": "Monitor", "price": 7000, "quantity": 2}
    dict_total = product_data["price"] * product_data["quantity"]

    class Product:
        def __init__(self, name, price, quantity):
            self.name = name
            self.price = price
            self.quantity = quantity

        def total_cost(self):
            return self.price * self.quantity

    product = Product("Monitor", 7000, 2)
    print("Словник:", dict_total)
    print("Об'єкт:", product.total_cost())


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
