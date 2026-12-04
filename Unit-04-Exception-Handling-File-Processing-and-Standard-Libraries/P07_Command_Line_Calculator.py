import sys

if len(sys.argv) != 4:
    print("Usage: python P07_Command_Line_Calculator.py 10 5 +")
    sys.exit()

num1 = float(sys.argv[1])
num2 = float(sys.argv[2])
operator = sys.argv[3]

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 == 0:
        print("Cannot divide by zero")
        sys.exit()
    result = num1 / num2
else:
    print("Operator must be + - * or /")
    sys.exit()

print("Result =", result)
