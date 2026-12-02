# Full Name: Harold Canilang
# Section: IV-BSIT-A
# Activity Code: p8_inheritance
# Date: November 22, 2026

# Parent class na may common information
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Ipakita ung information ng tao
    def introduce(self):
        print(f"My name is {self.name}, {self.age} years old.")


# Student inherits from Person
class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    # Sariling introduction ng student
    def introduce(self):
        print(f"I am {self.name}, {self.age} years old, taking {self.course}.")


# Teacher inherits from Person
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Sariling introduction ng teacher
    def introduce(self):
        print(f"I am Teacher {self.name}, {self.age} years old. I teach {self.subject}.")


# Gumawa ng objects at nilagay sa isang list
people = [
    Student("Harold", 21, "BSIT"),
    Teacher("Sir Carl", 24, "Python"),
    Student("Cha", 21, "BSIT")
]

# Tawagin ung introduce() ng bawat object
for person in people:
    person.introduce()

# Student and Teacher inherit from the Person class.
# They use super() to get the name and age.
# Polymorphism is shown because each class has its own introduce() method.
# The loop calls the same method but shows different outputs.
