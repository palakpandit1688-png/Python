#Write a program to demonstrate constructor and destructor usage.

class Student:

    def __init__(self, name):
        self.name = name
        print("Constructor called")
        print("Student created:", self.name)

    def __del__(self):
        print("Destructor called")
        print("Student destroyed:", self.name)


s1 = Student("Palak")

print("Program is running............")

del s1

print("Program ended...")

