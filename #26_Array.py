#26 Array in Python
from array import array

numbers = array('i', [10, 20, 30])
for num in numbers:
    print(num)

numbers = array('i', [1, 2, 3])
numbers.append(4)
numbers.remove(2)
print(numbers)
