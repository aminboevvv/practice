''' OBJECTS
(1) What is object
(2) Iterable objects & RANGE
(3) DICTIONARY
(4) Error handling system
'''

import array  # package/module
import math  # package/module.   agar birga yaxlit kerak bo'lsa math ish-di.
from math import ceil, asin  # agar bizga aniq son kreak bo'lsa "from" bn ishlatiladi
print("======= What is object ======")
# An object has its own state and properties. (nationality, age, name vs studies, drives, runs)
# Everything is am object in Python


print(type("Hello World"))
print(type(100))
print(type(True))
print(type(array))
print(type(math))


# Paradigm (uslubiyat) -> Functional Programming & OOP
# OOP 4 CONCEPTS = Abstraction | Encapsulation | Polymorphism


result1 = math.ceil(97.7)  # CALL
print("result1:", result1)


result2 = ceil(98.7)
print("result2:", result2)


print("===== Error handling system =====")
car_dict = dict(nmae="Toyota", year=2026, electric=True)

try:
    print("passed here")
    a = car_dict.speed
    result = car_dict["origin"]
    print("result:", result)

except KeyError as err:
    print("No origin state property found:", err)
except AttributeError as err:
    print("No speed property found:", err)
else:
    print("Execuetd successfully without errors")
finally:
    print("Final closing logic")
