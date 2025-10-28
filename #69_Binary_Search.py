#69 Binary Search in Python
numbers = [4, 7, 8, 12, 45, 99, 102, 702, 10987, 56668]
n = int(input("Enter number to search: "))

pos = -1

def search(numbers, n):
    low = 0
    high = len(numbers) - 1
    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] == n:
            globals()['pos'] = mid
            return True
        elif numbers[mid] < n:
            low = mid + 1
        else:
            high = mid - 1
    return False

if search(numbers, n):
    print("Found at position", pos + 1)
else:
    print("Not found")


