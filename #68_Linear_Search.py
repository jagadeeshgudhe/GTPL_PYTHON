#68 Linear Search in Python
# Linear Search using while loop
numbers = [5, 8, 4, 6, 9, 2]
n = int(input("Enter number to search: "))

pos = -1

def search(numbers, n):
    i = 0
    while i < len(numbers):
        if numbers[i] == n:
            globals()['pos'] = i
            return True
        i += 1
    return False

if search(numbers, n):
    print("Found at position", pos + 1)
else:
    print("Not found")


