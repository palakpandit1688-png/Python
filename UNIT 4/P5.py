#Write a program to implement single multilevel and multiple inheritance.

# Single Inheritance
class Parent:
    def show(self):
        print("This is Parent class")

class Child(Parent):
    def display(self):
        print("This is Child class")


print("Single Inheritance:")
obj = Child()
obj.show()
obj.display()


# Multilevel Inheritance
class A:
    def methodA(self):
        print("This is Class A")

class B(A):
    def methodB(self):
        print("This is Class B")

class C(B):
    def methodC(self):
        print("This is Class C")


print("\nMultilevel Inheritance:")
obj = C()
obj.methodA()
obj.methodB()
obj.methodC()


# Multiple Inheritance
class Father:
    def father(self):
        print("This is Father class")

class Mother:
    def mother(self):
        print("This is Mother class")

class Son(Father, Mother):
    def son(self):
        print("This is Son class")


print("\nMultiple Inheritance:")
obj = Son()
obj.father()
obj.mother()
obj.son()
