''' FUNCTIONS
(1) DEFINE VS CALL
(2) PARAMETER VS ARGUMENT
(3) KEYWORD & DEFAULT ARGUMENTS
(4) SCOPE
'''


print("========== DEFINE (parametr) vs CALL (argument)===========")
# builtin fuunction -> print(), type()
# Function - reusable block of code!
# Instead of block {} in JAVA, Python uses indentation!


# DEFINE - build - parametr
def greet(a):
    print(f"How do you do, {a}?")  # void function


def greeting(b):
    print("greeting is executed")
    return f"Hi {b}!"  # return function


# CALL - execute - argument
result1 = greet('Henry')
print("result1:", result1)


result2 = greeting("Justin")
print("result2:", result2)


print("========== Keyword & Default arguments ===========")

# DEFINE


def give_greet(name, age=22):
    print("give_greet is executed")
    return f"Hi {name}, are you {age} years old?"


# CALL
result3 = give_greet(name="Justin", age=28)
print("result3:", result3)

# agar call qismida age berilmasa va define qismida age kiritilgan bo'lsa, define qismidan oladi
result4 = give_greet("John")
print("result4:", result4)


print("====== Scope =====")
b = 100  # 3


# DEFINE
def calculate(a):  # 2
    c = a * b  # 1
    print(f"the c value is: {c}")


# CALL
calculate(5)
