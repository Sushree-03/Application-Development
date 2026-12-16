import re
s = input("Enter a string: ")
result = re.findall(r'[A-Z][a-z]+', s)
print("Extracted sequences:", result)