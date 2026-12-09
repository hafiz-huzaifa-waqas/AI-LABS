print("Count of Strings from a list that starts and end with same characters and have atleast 2 or more characters")

sample_lst = ["aba", "1221", "xyz", "hgfe", "yxyx"]

count = 0

for string in sample_lst:
    if len(string) >= 2 and string[0] == string[-1]:
        count += 1

print("List", sample_lst)

print("\nCount: ", count) 

