# ****************************** EXERCISE 1 *******************************

''' a Python program to square and cube every number in a given list of integers using Lambda. ''' 

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ]

# squares = list(map(lambda x : x ** 2, numbers))
# cubes = list(map(lambda x : x ** 3, numbers))
# print("Normal list: ", numbers)
# print("Squares: ", squares)
# print("Cubes: ", cubes)

''' a Python program to find if a given string starts with a given character using Lambda. ''' 

# check_char = lambda str, char: "True" if str[0] == char else "False"
# string = input("Enter a string: ")
# char = input("Enter a character: ")

# print(check_char(string, char))


''' a Python program to extract year, month, date and time using Lambda '''

# from datetime import datetime
# dt = datetime.now()

# year = lambda x : x.year
# month = lambda x : x.month
# day = lambda x : x.day
# time = lambda x : x.time()

# print("Year: ", year(dt))
# print("Month: ", month(dt))
# print("Day: ", day(dt))
# print("Time: ", time(dt))


# ********************************** EXERCISE 2 **************************************

''' You have collected information about cities in your province. You decide to store each
 city’s name, population, and mayor in a file. Write a python program to accept the data
 for a number of cities from the keyboard and store the data in a file in the order in which
 they’re entered. '''

# number_of_cities = int(input("Enter number of cities: "))
# f = open("City data", "a")

# for i in range(number_of_cities):
#     city = input("Enter city name: ")
#     f.write("City: " + city + "\n")
#     population = input("Enter population: ")
#     f.write("Population " + population + "\n")
#     mayor = input("Enter Mayor's name: ")
#     f.write("Mayor: " + mayor + "\n\n")


''' Write a python program to create a data file student.txt and append the message “Now we are
AI students”s '''

f = open("Student.txt", "a")
f.write("Now we are AI Students")


# ********************************** EXERCISE 3 **************************************

'''1. In previous exercise sets we used specific modules, for example, random to generate random
numbers, math to access mathematical functions and sys for system variables. To access the contents of a
module we use the import keyword. For example:
>>> import math
Modules in the standard library have a top-level help page to give you an overview of the
contents of the module (remember, press ’q’ to exit the help pages):
>>> help(math)
Or you can access the help page of a specific variable or function:
>>> help(math.sqrt)
In Python3 you can also see what is in a module by typing the name of the module, a dot and
pressing tab twice.
>>> math.'''

# import math
# help(math)

# help(math.sqrt)


'''2. Instead of importing an entire module, we can import a single function or variable using the from
keyword, for example:
>>> from math import sqrt
>>> sqrt(9)
3.0
This can be useful if we know we are going to use the function alot and want our code to look
neater. The downside is that we cannot have a function called, for example, sqrt() in our own
code.
'''

# from math import sqrt
# print(sqrt(9))

# from math import sqrt as squareroot
# print(squareroot(16))

# import time
# print(time.time())
# print(time.ctime())
# time.sleep(5)

# import glob

# print(glob.glob("Friend*"))
# print(glob.glob("*"))
# print(glob.glob("*.py"))
# print(glob.glob("*.txt"))
# print(glob.glob("student*"))

