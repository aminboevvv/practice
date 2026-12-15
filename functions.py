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
