#24 For Else in Python
for i in range(3):
    print("Iteration:", i)
else:
    print("Loop finished successfully!")

for i in range(5):
    if i == 3:
        print("Breaking loop at:", i)
        break
    print(i)
else:
    print("Loop completed")