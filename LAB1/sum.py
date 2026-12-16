n = int(input("Enter number of elements: "))

lst = []

for i in range(n):
    num = int(input("Enter element: "))
    lst.append(num)

new_lst = []

for num in lst:
    sum = 0

    while num > 0:
        digit = num % 10
        sum = sum + digit
        num = num // 10

    new_lst.append(sum)

print("Original List:", lst)
print("Sum of digits:", new_lst)