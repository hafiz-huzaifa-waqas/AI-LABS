my_list = [
    "Banana", "Cat", "Grapes", "Mango", "Ahmed", "Food", "Plant", "AI", "Dragon"
    ]

result = [word.lower() for word in my_list if len(word) > 5]

print("\n", result, "\n")

