a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))
c = int(input("Enter value of c: "))
d = int(input("Enter value of d: "))

print("Before Swapping")
print(f"a={a}, b={b}, c={c}, d={d}")

#swapping
a, b, c, d = d, c, b, a

print("After Swapping")
print(f"a={a}, b={b}, c={c}, d={d}")