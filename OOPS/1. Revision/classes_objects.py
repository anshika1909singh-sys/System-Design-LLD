# Class
class Student:
    # Attributes
    # name = "" 
    # age = 0
    # gender = ""      If self is not used then these attributes will be class attributes and will be shared by all the objects of the class. If self is used then these attributes will be instance attributes and will be unique to each object of the class.

    # Methods

    def __init__(self, name: str, age: int, gender: str):  # Constructor
        self.name = name
        self.age = age
        self.gender = gender

    def display(self) -> None:
        print(f"self: {self}")
        print(f"My name is {self.name}, age is {self.age} and gender is {self.gender}")

    # def set_info(self, name: str, age: int, gender: str):  # str and int are type hints or annotations
    #     self.name = name
    #     self.age = age
    #     self.gender = gender
        # If class has no attributes then self_info variables will be created and assigned to the object.

# Objects
s1 = Student("Anshika", 20, "Female")
# s1.set_info("Anshika", 20, "Female")

# s1.name = "Anshika"
# s1.age=20
# s1.gender="Female"


# print (s1)
# print("Name:", s1.name)
# print("Age:", s1.age)
# print("Gender:", s1.gender)
s1.display()

# s2 = Student()
# s2.name = "Rohit"   
# s2.age=22
# s2.gender="Male"
# print (s2.name)

# s2.set_info("Rohit", 22, "Male")
# s2.display()