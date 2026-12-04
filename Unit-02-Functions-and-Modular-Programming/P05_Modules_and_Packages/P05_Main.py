import arithmetic
from arithmetic import add, multiply
from student import details, results
import student

print("----- Importing the whole module -----")
print("Addition       =", arithmetic.add(10, 5))
print("Subtraction    =", arithmetic.subtract(10, 5))
print("Multiplication =", arithmetic.multiply(10, 5))
print("Division       =", arithmetic.divide(10, 5))

print("\n----- Importing selected functions -----")
print("add(7, 3)      =", add(7, 3))
print("multiply(7, 3) =", multiply(7, 3))

print("\n----- Using package modules -----")
info = details.get_details("Asha Patil", 101, "MCA")
details.show_details(info)
results.show_result([78, 85, 90, 66, 72])

print("\n----- Using functions given by __init__.py -----")
student.show_details(student.get_details("Rohan Joshi", 102, "MCA"))
print(student.calculate_result([50, 60, 70]))
