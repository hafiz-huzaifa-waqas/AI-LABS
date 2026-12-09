# print(dir(dict))
# help(dict.update)

student = {
    "Name": "Ali",
    "Age": 20,
    "City": "Karachi"
}

print("\nOriginal Dictionary:", student)

student.update({"Age": 21})
print("\nAfter update():", student)

print("\nKeys:", student.keys())

print("\nValues:", student.values())

print("\nItems:", student.items())

print("\nName:", student.get("Name"))

student.pop("City")
print("\nAfter popping out city:", student)

student.clear()
print("\nAfter clear:", student)