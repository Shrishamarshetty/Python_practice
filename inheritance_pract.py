#Write a Python program demonstrating single inheritance. Create a parent class Person that stores name and age. Create a child class Student that stores roll number and marks. Take all details from the user and display them.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):
    def __init__(self, name, age, roll, marks):
        super().__init__(name, age)
        self.roll = roll
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Roll:", self.roll)
        print("Marks:", self.marks)


name = input("Enter name: ")
age = int(input("Enter age: "))
roll = int(input("Enter roll number: "))
marks = int(input("Enter marks: "))

obj = Student(name, age, roll, marks)
obj.display()