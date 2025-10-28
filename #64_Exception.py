#64 Exception Handling

# Example 1: Basic Exception Handling
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Example 2: Multiple Exceptions
try:
    num = int(input("Enter a number: "))
    result = 100 / num
    print("Result:", result)
except ValueError:
    print("Invalid input! Enter a valid number.")
except ZeroDivisionError:
    print("Cannot divide by zero!")
finally:
    print("Finally block always executes")
