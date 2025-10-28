#25 Prime Number in Python
num = 7
for i in range(2, num):
    if num % i == 0:
        print(num, "is not a prime number")
        break
else:
    print(num, "is a prime number")

for num in range(2, 10):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num, "is prime")
