#public attribute (name) and a public method (display_name) can be accessed from outside the class using an object
class Employee:
    def __init__(self, name):
        self.name = name
    def display_name(self):
        print(self.name)
emp = Employee("John")
emp.display_name()
print(emp.name)