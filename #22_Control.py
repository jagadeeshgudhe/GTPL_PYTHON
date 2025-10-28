#22 Break, Continue, Pass
for i in range(1, 6):
    if i == 3:
        break
    print(i)

for i in range(5):
    if i == 2:
        continue
    if i == 4:
        pass
    print(i)
