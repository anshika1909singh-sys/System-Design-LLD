class Teacher:
    def __init__(self, name: str) -> None:
        self.name = name

    def get_name(self) -> str:
        return self.name

    def teach(self, student: "Student") -> str:
        return f"{self.name} is teaching {student.get_name()}."

class Student:
    def __init__(self, name: str) -> None:
        self.name = name

    def get_name(self) -> str:
        return self.name

    def learn(self, teacher: Teacher) -> str:
        return f"{self.name} is learning from {teacher.get_name()}."


teacher = Teacher("Mr. Smith")
student = Student("Alice")

print(teacher.teach(student))  # Output: Mr. Smith is teaching Alice.
print(student.learn(teacher))  # Output: Alice is learning from Mr. Smith.