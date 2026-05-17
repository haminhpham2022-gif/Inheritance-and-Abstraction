from abc import ABC, abstractmethod
class Person(ABC):
    def __init__(self, name, id_number):
        self.name = name
        self.id_number = id_number

    @abstractmethod 
    def register(self):
        """to be implemented by all classes"""
        pass

class Student(Person):
    def __init__(self, name, id_number, grade_level):
        super().__init__(name, id_number)
        self.grade_level = grade_level

    def register(self):
        print(f"Student {self.name} (ID: {self.id_number}) registered for grade {self.grade_level}")

class Teacher(Person):
    def __init__(self, name, id_number, salary):
        super().__init__(name, id_number)
        self.salary = salary

    def register(self):
        print(f"Teacher {self.name} (ID: {self.id_number}) registered. \nSalary: {self.salary}")

student1 = Student("Penguin", "111", "6")
teacher1 = Teacher("Panda", "123", "30.000")

student1.register()
teacher1.register()