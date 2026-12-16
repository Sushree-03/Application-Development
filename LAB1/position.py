s = input("Enter a string: ")
n = len(s)

d = int(input("Enter number of positions to rotate: "))

if d < 0 or d > n:
    print("Invalid position")
else:
    ch = input("Enter L for left or R for right rotation: ")

    if ch == 'L':
        result = s[d:] + s[:d]

    elif ch == 'R':
        result = s[n-d:] + s[:n-d]

    else:
        print("Invalid choice")
        result = ""

    if ch == 'L' or ch == 'R':
        print("Rotated string:", result)