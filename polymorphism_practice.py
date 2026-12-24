#Write a Python program demonstrating polymorphism. Create two classes, Rectangle and Circle, with the same method name area(). Take dimensions from the user and calculate the areas.
class Rectangle:
    def area(self, length, breadth):
        return length * breadth


class Circle:
    def area(self, radius):
        return 3.14 * radius * radius


length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))
radius = float(input("Enter radius: "))

r = Rectangle()
c = Circle()

print("Rectangle Area:", r.area(length, breadth))
print("Circle Area:", c.area(radius))