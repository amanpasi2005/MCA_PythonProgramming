def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


def calculate(a, b, operation="add"):
    if operation == "add":
        return add(a, b)
    elif operation == "subtract":
        return subtract(a, b)
    elif operation == "multiply":
        return multiply(a, b)
    elif operation == "divide":
        return divide(a, b)
    else:
        return "Invalid operation"


x = float(input("Enter first number: "))
y = float(input("Enter second number: "))

print("\nUsing positional arguments")
print("Addition       =", add(x, y))
print("Subtraction    =", subtract(x, y))
print("Multiplication =", multiply(x, y))
print("Division       =", divide(x, y))

print("\nUsing keyword arguments")
print("Addition       =", add(b=y, a=x))
print("Subtraction    =", subtract(b=y, a=x))
print("Multiplication =", multiply(b=y, a=x))
print("Division       =", divide(b=y, a=x))

print("\nUsing default argument")
print("Default operation (add) =", calculate(x, y))
print("Operation = divide      =", calculate(x, y, operation="divide"))
