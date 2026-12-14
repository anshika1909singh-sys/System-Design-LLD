class Department:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def get_students(self):
        return self.students

class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

    def get_name(self):
        return self.name

    def get_roll_no(self):
        return self.roll_no

# Example usage
dept = Department("Computer Science")   
student1 = Student("Alice", 101)
student2 = Student("Bob", 102)
dept.add_student(student1)

dept.add_student(student2)
print(f"Department: {dept.name}")
print("Students in the department:")
for student in dept.get_students():
    print(f" - {student.get_name()} (Roll No: {student.get_roll_no()})")

del Department

print(f"Students in the department after deleting the Department object: {student1.get_name()} (Roll No: {student1.get_roll_no()}) ")