#35 Fibonacci Sequence
n = int(input("Enter how many terms: "))

a, b = 0, 1
count = 0

while count < n:
    print(a)
    c = a + b
    a = b
    b = c
    count += 1
