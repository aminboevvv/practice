print("============")

# in JAVA, variable is a name storage location!
# In Python, variable is a naming of references!


count = 100
count_type = type(count)
print("count:", count, count_type)
print(f"the count: {count} and type: {count_type}")


result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)


print("======= string =========")
# METHODS: upper(), lower(), title(), find(), replace()

course = "AI Python Fullstack"
result3 = type(course)
print(f"the result(1): {result3}")


result = course.title()  # title() faqat bosh harflarni kattada yozadi
print(f"the result(2): {result}")


result = course.upper()
print(f"the result(3): {result}")  # upper() hamma harfni kattada yozadi

# fullstack ni o'rniga masterclass qo'yildi
result = course.replace("Fullstack", "Masterclass")
print(f"the result(4): {result}")


print("======= boolean =========")

# funcitoms: type() input() bool() int() str()
y = input("Give your value for y:")
print("y:", y)


result = y.isnumeric()
print(f"the input is numeric: {result}")


# TRUTHY vs FALSY value
# TRUTHY - True, 100, -100, "MIT"
# FALSY - False, 0, "", None


test_falsy = "" or False or None or 0 or 100
print("The FALSY:", bool(test_falsy))


test_truthy = "MIT"
print("The truthy:", bool(test_truthy))
