
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name} and I am {self.age} years old.")

class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def introduce(self):
        print(f"I am {self.name}, a {self.age}-year-old student. My student ID is {self.student_id}.")

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        print(f"I am {self.name}, a {self.age}-year-old teacher. I teach {self.subject}.")

people = [
    Student("Dan", 22, "2022-001"),
    Teacher("Mr. Santos", 35, "Programming")
]

for person in people:
    person.introduce()

# Explanation:
# Inheritance is demonstrated because Student and Teacher inherit the common
# attributes and methods from the Person parent class. Both child classes use
# super().__init__() to initialize the name and age attributes. Polymorphism
# is demonstrated because both child classes override the introduce() method
# and produce different outputs when called from the same list.