# Write a program to demonstrate method overriding and polymorphism.

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")


# Method Overriding
print("Method Overriding:")
d = Dog()
d.sound()

# Polymorphism
print("\nPolymorphism:")
animals = [Dog(), Cat(), Animal()]

for a in animals:
    a.sound()
