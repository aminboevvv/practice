'''CLASS 
(1) What is class
(2) Ordinary vs static properties
(3) Special methods
'''

print("===== What is class =====")
# class - blueprint -object aysash uchun ishlatiladigan template
# structure -> state, constructor, method


class Person():
    # state
    message = "class state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method
    def introduce(self):
        print(f"{self.name} says: How do you do?")

    def say_age(self):
        print(f"{self.name} says I am {self.age} years old!")

    @classmethod  # decorator
    def explain(cls):
        print("static method property executed")


# new object
person1 = Person("Justin", 25)
person2 = Person("Martin", 35)
person3 = Person("Henry", 23)


# ordinary state (property)
name = person1.name
print("person1.name:", person1.name)


# ordinary method (property)
person1.introduce()
person2.say_age()

# ordinary(oddiy) properties - state va methodlar object bn birga yashaydi


print("======= ordinary vs static =======")
# static properties to'gridan to'gri class bn birga keladigan state va methodlar dir


# static state
new_message = Person.message
print("new_message:", new_message)


# static method
Person.explain()


print("==== Special methods =====")
# Python's most common used special methods are below:
# __init__ __new__ __str__ __cal__ __getitem__ __eq__ __len__ ...


class Car():
    # state
    description = "This class makes cars"

    # constructor
    def __new__(cls, *args):
        print("*__new__*")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    # method
    def start_engine(self):
        print(f"the {self.name} started engine!")

    def stop_engine(self):
        print(f"the {self.name} stopped the engine!")

    def __str__(self):
        return f"{self.name} was manufactured in {self.year} year!"

    def __call__(self):
        print("Object is called as a function")
        return True


my_car = Car("Ferrari", 2025)
my_car.start_engine()
my_car.stop_engine()


print("------------")
your_car = Car("Toyota", 2026)

print(your_car)
response = your_car()  # make it look like function -> #CALL
print("response:", response)
