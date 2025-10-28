#27 Array values from user + Search in Array
from array import array

arr = array('i', [])
n = int(input("Enter number of elements: "))

for i in range(n):
    val = int(input("Enter value: "))
    arr.append(val)

print("Array elements are:", arr)

x = int(input("Enter number to search: "))
for i in range(len(arr)):
    if arr[i] == x:
        print("Found at index:", i)
        break
else:
    print("Not found")
