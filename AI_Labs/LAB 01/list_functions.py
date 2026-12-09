lst = ['a', 'b', 'c']

# print(dir(lst))

# print(dir(lst))
print("\n******************** List Functions *********************\n")
print("Original List:", lst)

# Checking some list functions
lst.append('d')
print("After append:", lst)

lst.insert(1, 'x')
print("After insert:", lst)

lst.remove('b')
print("After remove:", lst)

lst.pop()
print("After pop:", lst)

lst.extend(['e', 'f'])
print("After extend:", lst)

print("Count of 'a':", lst.count('a'))

print("Index of 'c':", lst.index('c'))

lst.reverse()
print("After reverse:", lst)

numbers = [5, 2, 8, 1, 4]
numbers.sort()
print("Sorted numbers:", numbers)