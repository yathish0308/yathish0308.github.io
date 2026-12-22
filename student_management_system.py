# Parent Class
class Person:
    school = "ANITS"       # Class variable

    def __init__(self, name, age):
        self.name = name   # Public
        self._age = age    # Protected
        self.__id = 101    # Private

    def get_id(self):
        return self.__id

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value > 0:
            self._age = value
        else:
            print("Invalid Age")

    def role(self):
        return "Person"

    def __str__(self):
        return self.name


# Child Class
class Student(Person):
    total = 0

    def __init__(self, name, age, marks):
        super().__init__(name, age)
        self.marks = marks
        Student.total += 1

    # Method Overriding
    def role(self):
        return "Student"

    # Class Method
    @classmethod
    def count(cls):
        return cls.total

    # Static Method
    @staticmethod
    def college():
        return "Engineering College"

    # Dunder Method
    def __str__(self):
        return f"{self.name} - {self.marks}"


# Multilevel Inheritance
class GraduateStudent(Student):
    def role(self):
        return "Graduate Student"


# Creating Objects
s1 = Student("Ravi", 20, 90)
s2 = GraduateStudent("Priya", 21, 95)

# Class and Instance Variables
print("School:", s1.school)
print("Name:", s1.name)

# Public, Protected and Private
print("Age:", s1._age)
print("ID:", s1.get_id())

# Getter and Setter
s1.age = 22
print("Updated Age:", s1.age)

# Class Method
print("Total Students:", Student.count())

# Static Method
print("College:", Student.college())

# __str__ Method
print("Student:", s1)

# Polymorphism
for obj in [s1, s2]:
    print("Role:", obj.role())

# isinstance and issubclass
print(isinstance(s1, Person))
print(issubclass(Student, Person))
