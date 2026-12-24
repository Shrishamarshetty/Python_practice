#Write a Python program using abstraction to calculate employee salaries. 
#Create an abstract class Employee with a method calculate_salary(). 
#Implement the method in FullTimeEmployee and PartTimeEmployee.
#Take salary details from the user.

from abc import ABC, abstractmethod
class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass
class FullTimeEmployee(Employee):
    def __init__(self, salary):
        self.salary = salary
    def calculate_salary(self):
        return self.salary
class PartTimeEmployee(Employee):
    def __init__(self, hours, rate):
        self.hours = hours
        self.rate = rate
    def calculate_salary(self):
        return self.hours * self.rate
emp_type = input("Enter employee type (full/part): ").lower()
if emp_type == "full":
    salary = float(input("Enter salary: "))
    obj = FullTimeEmployee(salary)
elif emp_type == "part":
    hours = float(input("Enter working hours: "))
    rate = float(input("Enter hourly rate: "))
    obj = PartTimeEmployee(hours, rate)
else:
    obj = None
    print("Invalid employee type")
if obj:
    print("Salary:", obj.calculate_salary())
