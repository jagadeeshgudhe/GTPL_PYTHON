#44 Special Variable name (Part 2)
def show():
    print("Inside demo module")

if __name__ == "__main__":
    print("demo module run directly")
else:
    print("demo imported to another module")
