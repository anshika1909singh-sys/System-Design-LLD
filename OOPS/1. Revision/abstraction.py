from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


# s = Shape()  # This will raise an error because we cannot instantiate an abstract class

# Concrete classes that inherit from Shape must implement the abstract methods area and perimeter.
class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)

class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return 3.14 * self.radius ** 2

    def perimeter(self) -> float:
        return 2 * 3.14 * self.radius

class Square(Shape):
    def __init__(self, side: float):
        self.side = side

    def area(self) -> float:
        return self.side ** 2

    def perimeter(self) -> float:
        return 4 * self.side


r = Rectangle(5, 10)
print(f"Rectangle Area: {r.area()}")

c = Circle(7)
print(f"Circle Area: {c.area()}")

s = Square(4)
print(f"Square Area: {s.area()}")