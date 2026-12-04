print("----- Division -----")
try:
    a = int(input("Enter numerator: "))
    b = int(input("Enter denominator: "))
    result = a / b
except ZeroDivisionError:
    print("Error: you cannot divide by zero")
except ValueError:
    print("Error: please enter whole numbers only")
else:
    print("Result =", result)
    print("No error happened")
finally:
    print("Division part finished")

print("\n----- List index -----")
numbers = [10, 20, 30]
try:
    index = int(input("Enter an index for the list [10, 20, 30]: "))
    print("Element =", numbers[index])
except IndexError:
    print("Error: that index is not in the list")
except ValueError:
    print("Error: index must be a number")
finally:
    print("List part finished")

print("\n----- Age check -----")
try:
    age = int(input("Enter your age: "))
    if age < 18:
        raise ValueError("Age must be 18 or more")
    print("You are eligible")
except ValueError as error:
    print("Error:", error)
