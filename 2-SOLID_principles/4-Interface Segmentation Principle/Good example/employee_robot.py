from abc import ABC, abstractmethod

# Divise the interface in smaller parts for better efficiency
class Workable(ABC):
    @abstractmethod
    def work(self):
        pass

class Eatable(ABC):
    @abstractmethod
    def eat(self):
        pass

class Employee(Workable, Eatable):

    def work(self):
        print("Employee is working")

    def eat(self):
        print("Employee is eating")

class Robot(Workable):
    def work(self):
        print("Robot is working")


e = Employee()
e.work()
e.eat()

# No need for raising exception, here robot have only working interface
r = Robot()
r.work()

    
