print("===== Iterable objects & RANGE =====")
# Iterable objects = string, dict, tuple, lisdt, map, filter, ranage


# Iterable - "takrorlanish xususiyatiga ega"


range_obj = range(3)
print("range_obj:", range_obj)  # [0, 3]


for letter in "MIT":
    print(f"the letter: {letter}")
for ele in range_obj:
    print(f"the element: {ele}")


print("====== DICTIONARY =====")
# Dictionary is also called as JSON object!
person = {"name": "Justin", "age": 25, "sinlge": True}

# bu usul ko'p qo'llaniladigan usul
person_obj = dict(name="Justin", age=25, single=True)
print(f"the person: {person}")
print(f"the person_obj: {person_obj}")

#  method: get()
# name = person_obj["name"]
name = person_obj.get("name")
hobby = person_obj.get("hobby")
balance = person_obj.get("balance", 0)

print(f"the name: {name}, hobby: {hobby} and balance: {balance}")


del person_obj["single"]
for key in person_obj:
    print(f"the key: {key} => value {person_obj.get(key)}")
