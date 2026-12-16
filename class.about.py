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

# ordinary(oddiy) state va methodlar object bn birga yashaydi


print("======= ordinary vs static =======")
# static properties to'gridan to'gri class bn birga keladigan state va methodlar dir


# static state
new_message = Person.message
print("new_message:", new_message)


# static method
Person.explain()
