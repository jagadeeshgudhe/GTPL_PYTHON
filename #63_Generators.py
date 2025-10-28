#63 Generators
def square_numbers(n):
    for i in range(n):
        yield i * i

gen = square_numbers(5)

for num in gen:
    print(num)

def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = fibonacci()
for i in range(6):
    print(next(fib), end=" ")
