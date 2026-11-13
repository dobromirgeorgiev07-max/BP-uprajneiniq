import math
class Person:
    def __init__(self, name, family, age, nationality):
        self.name = name
        self.family = family
        self.age = age
        self.nationality = nationality

    def print_person(self):
        print("zad1","Име:", self.name,"Фамилия:", self.family,"Националност:", self.nationality)


class Student(Person):
    def __init__(self, name, family, age, nationality, university, yearofstudy):
        super().__init__(name, family, age, nationality)
        self.university = university
        self.yearofstudy = yearofstudy

    def print_student(self):
        super().print_person()
        print("zad2","Университет:", self.university,"Година на обучение:", self.yearofstudy)


class Lecturer(Person):
    def __init__(self, name, family, age, nationality, university, experience):
        super().__init__(name, family, age, nationality)
        self.university = university
        self.experience = experience

    def print_lecturer(self):
        super().print_person()
        print("zad3","Университет:", self.university,"Преподавателски стаж:", self.experience, "години")

class Employee:
    def __init__(self, name, position, salary ):
        self.name = name
        self.position = position
        self.salary = salary

    def print_empleyee(self):
        print("zad4","Име:", self.name,"pozicia:", self.position,"zapralata:", self.salary)
class Manager(Employee):
    def __init__(self, name, position, salary,department):
        super().__init__(name, position, salary)
        self.department = department

    def print_manager(self):
        super().print_empleyee()
        print("zad5",self.department)

class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def print_vehicle(self):
        print("zad6","brand:", self.brand,"model:", self.model,"year:", self.year)


class Car(Vehicle):
    def __init__(self, brand, model, year,doors):
        super().__init__(self, brand, model, year)
        self.doors = doors

    def print_car(self):
        super().print_vehicle()
        print("zad7","brand:", self.brand,"model:", self.model,"year:", self.year,"vrati",self.doors)


class Motorcycle(Car):
    def __init__(self, brand, model, year, doors,engine_capacity):
        super().__init__(self, brand, model, year)
        self.engine_capacity = engine_capacity


    def print_motorcycle(self):
        super().print_car()
        print("zad8","brand:", self.brand,"model:", self.model,"year:", self.year,"vrati",self.doors,self.engine_capacity)

class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sound(self):
        print("zad9","Животното издава звук.")


class Dog(Animal):
    def sound(self):
        print(self.name, "казва: Бау-бау!")


class Cat(Animal):
    def sound(self):
        print(self.name, "казва: Мяу-мяу!")

class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.model = author
        self.year = year

    def print_book(self):
        print("zad10","title:", self.title,"author:", self.author,"year:", self.year)


class EBook(Book):
    def __init__(self, title, author, year,format,size):
        super().__init__(self, title, author, year)
        self.format = format
        self.size = size

    def print_ebook(self):
        super().print_book()
        print("zad11", "title:", self.title, "author:", self.author, "year:", self.year,"format",self.format,"size",self.size)
class Shape:
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Успешно внесена сума:", amount)
        else:
            print("Невалидна сума!")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print("Успешно изтеглена сума:", amount)
        else:
            print("Недостатъчна наличност или невалидна сума!")

    def print_account(self):
        print("Собственик:", self.owner)
        print("Баланс:", self.balance, "лв.")
        print("--------------------")
class SavingsAccount(Account):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.balance += interest
        print("Начислена лихва:", round(interest, 2), "лв.")

    def print_account(self):
        super().print_account()
        print("Годишна лихва:", self.interest_rate, "%")
        print("--------------------")
class Person:
    def __init__(self, name, family, age, nationality):
        self.name = name
        self.family = family
        self.age = age
        self.nationality = nationality

    def print_person(self):
        print("Име:", self.name)
        print("Фамилия:", self.family)
        print("Възраст:", self.age)
        print("Националност:", self.nationality)


class Student(Person):
    def __init__(self, name, family, age, nationality,
                 university, yearofstudy):
        super().__init__(name, family, age, nationality)
        self.university = university
        self.yearofstudy = yearofstudy

    def print_person(self):
        super().print_person()
        print("Университет:", self.university)
        print("Година на обучение:", self.yearofstudy)


class Lecturer(Person):
    def __init__(self, name, family, age, nationality,
                 university, experience):
        super().__init__(name, family, age, nationality)
        self.university = university
        self.experience = experience

    def print_person(self):
        super().print_person()
        print("Университет:", self.university)
        print("Преподавателски стаж:", self.experience, "години")


# ZAD1
person1 = Person("Иван", "Иванов", 20, "Българин")
person1.print_person()


# ZAD2
student1 = Student("Мария", "Петрова", 21, "Българка", "СУ", 2)
student1.print_student()


# ZAD3
lecturer1 = Lecturer("Петър", "Георгиев", 45, "Българин", "ТУ", 20)
lecturer1.print_lecturer()


# ZAD4
employee1 = Employee("Пешо", "Работник", 1000)
employee1.print_employee()


# ZAD5
manager1 = Manager("Иван", "Мениджър", 2000, "Продажби")
manager1.print_manager()


# ZAD6
vehicle1 = Vehicle("BMW", "X5", 2020)
vehicle1.print_vehicle()


# ZAD7
car1 = Car("Audi", "A4", 2022, 4)
car1.print_car()


# ZAD8
motorcycle1 = Motorcycle("Yamaha", "R1", 2023, 1000)
motorcycle1.print_motorcycle()


# ZAD9
dog1 = Dog("Рекс", 3)
cat1 = Cat("Мая", 2)

dog1.sound()
cat1.sound()


# ZAD10
book1 = Book("Под игото", "Иван Вазов", 1894)
book1.print_book()


# ZAD11
ebook1 = EBook("Python", "Иван Иванов", 2024, "PDF", "5 MB")
ebook1.print_ebook()


# ZAD12
rectangle1 = Rectangle(5, 4)
rectangle2 = Rectangle(6, 3)

circle1 = Circle(3)
circle2 = Circle(5)

print("Лице на правоъгълник 1:", rectangle1.area())
print("Лице на правоъгълник 2:", rectangle2.area())
print("Лице на кръг 1:", round(circle1.area(), 2))
print("Лице на кръг 2:", round(circle2.area(), 2))


# ZAD13
account1 = Account("Иван Иванов", 1000)
account2 = Account("Мария Петрова", 2000)

account1.print_account()
account1.deposit(500)
account1.withdraw(200)
account1.print_account()

account2.print_account()
account2.deposit(300)
account2.withdraw(500)
account2.print_account()


# ZAD14
savings1 = SavingsAccount("Иван Иванов", 1000, 5)
savings2 = SavingsAccount("Мария Петрова", 2000, 3)

savings1.print_account()
savings1.add_interest()
savings1.print_account()

savings2.print_account()
savings2.add_interest()
savings2.print_account()


# ZAD15
person1 = Person("Иван", "Иванов", 40, "Българин")

student1 = Student("Мария", "Петрова", 20, "Българка", "СУ", 2)

lecturer1 = Lecturer("Петър", "Георгиев", 50, "Българин", "ТУ", 25)

people = [person1, student1, lecturer1]

for person in people:
    person.print_person()
    print("--------------------")