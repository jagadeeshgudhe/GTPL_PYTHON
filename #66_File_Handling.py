#66 File handling
with open("example.txt", "w") as file:
    file.write("Hello, Jagadeesh!\n")
    file.write("This is file handling in Python.")

with open("example.txt", "r") as file:
    content = file.read()
    print(content)

with open("example.txt", "a") as file:
    file.write("\nAppending new text.")
