#Write a program to demonstrate instance methods class methods and static methods.


class Student:
    school = "ABC School"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Instance Method
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

    # Class Method
    @classmethod
    def show_school(cls):
        cls.school = input("Enter school name: ")
        print("School:", cls.school)

    # Static Method
    @staticmethod
    def message():
        msg = input("Enter a message: ")
        print("Message:", msg)


# Dynamic input
name = input("Enter student name: ")
marks = int(input("Enter marks: "))

s1 = Student(name, marks)

print("\nInstance Method:")
s1.display()

print("\nClass Method:")
Student.show_school()

print("\nStatic Method:")
Student.message()
