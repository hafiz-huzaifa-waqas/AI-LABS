# Assignment Operators
a = 10
a += 5
print("Assignment (+=):", a)

# Arithmetic Operators
x = 10
y = 3

print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Modulus:", x % y)
print("Exponent:", x ** y)
print("Floor Division:", x // y)

# Bitwise Operators
a = 5       # 101
b = 3       # 011

print("Bitwise AND:", a & b)
print("Bitwise OR:", a | b)
print("Bitwise XOR:", a ^ b)
print("Bitwise NOT:", ~a)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)

# Logical Operators
p = True
q = False

print("Logical AND:", p and q)
print("Logical OR:", p or q)
print("Logical NOT:", not p)

# Identity Operators
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print("a is b:", a is b)
print("a is c:", a is c)
print("a is not c:", a is not c)

# Membership Operators
numbers = [1, 2, 3, 4, 5]

print("3 in numbers:", 3 in numbers)
print("10 in numbers:", 10 in numbers)
print("10 not in numbers:", 10 not in numbers)