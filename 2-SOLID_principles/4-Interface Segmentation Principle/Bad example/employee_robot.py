from abc import ABC, abstractmethod

class Employee(ABC):

    @abstractmethod
    def eat(self):
        pass

    @abstractmethod
    def work(self):
        pass

class Worker(Employee):
    def eat(self):
        print("Worker is eating")

    def work(self):
        print("Worker is working")

class Robot(Employee):
    def work(self):
        print("Robot is Working")

    def eat(self):
        raise Exception("Robot can't eat")
    # Here robot cannot eat which violates the ISP principle.

r = Robot()
r.eat() # this will raise an exception

