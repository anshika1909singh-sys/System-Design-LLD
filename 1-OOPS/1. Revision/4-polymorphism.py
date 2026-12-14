class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print("I am eating.")

    def sleep(self):
        print("I am sleeping.")
    def move(self):
        print("I am moving.")

class Dog(Animal):
    def __init__(self, name:str, age:int, breed:str ):
        super().__init__(name, age)
        self.breed = breed
    def bark(self):
        print("I am barking.")

    def display(self):
        print(f"My name is {self.name} and I am {self.age} years old. I am a {self.breed}.")

    def move(self):
        print("I am running on 4 legs.")

dog = Dog("Buddy", 3, "Golden Retriever")
dog.move()  # Method defined in Dog class (Overridden method)