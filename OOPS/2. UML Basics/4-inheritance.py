class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")

class Dog(Animal):
    def bark(self):
        print(f"{self.name} is barking.")

dog = Dog("Buddy")
dog.eat()    # Output: Buddy is eating. 
dog.sleep()  # Output: Buddy is sleeping.
dog.bark()   # Output: Buddy is barking.