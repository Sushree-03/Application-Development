def binarySearch(arr, low, high, key):
    
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid

    elif key < arr[mid]:
        return binarySearch(arr, low, mid - 1, key)

    else:
        return binarySearch(arr, mid + 1, high, key)


arr = list(map(int, input("Enter elements: ").split()))

key = int(input("Enter element to search: "))

result = binarySearch(arr, 0, len(arr) - 1, key)

if result == -1:
    print("Element not found")
else:
    print("Element found at index:", result)