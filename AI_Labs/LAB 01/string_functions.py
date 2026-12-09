s = "This is lab 01"

#print(dir(s))
#help(s.find)

# Trying different string methods
print("Original String:", s)

print("Upper:", s.upper())
print("Lower:", s.lower())
print("Title:", s.title())
print("Capitalize:", s.capitalize())

print("Find 'lab':", s.find("lab"))
print("Replace 'lab' with 'task':", s.replace("lab", "task"))

print("Split:", s.split())
print("Starts with 'Hello':", s.startswith("This"))
print("Ends with 'World':", s.endswith("python"))

print("Count of 'l':", s.count("l"))
print("Is Alphabetic:", s.isalpha())
print("Is Alphanumeric:", s.isalnum())

# Remove spaces
s2 = "   Python   "
print("Before strip:", repr(s2))
print("After strip:", repr(s2.strip()))

# Join example
words = ["I", "love", "Python"]
print("Joined:", "-".join(words))

# Center and swapcase
print("Centered:", s.center(20, "*"))
print("Swapcase:", s.swapcase())