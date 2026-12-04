company = "ABC Institute"
count = 10


def show_local():
    company = "Local Institute"
    print("Inside function, company =", company)


def change_global():
    global count
    print("Count before change =", count)
    count = count + 5
    print("Count after change  =", count)


def lifetime_demo():
    temp = 100
    print("Local variable temp is created, value =", temp)
    print("Function ends now, so temp will be destroyed")


print("----- Global and Local variables -----")
print("Outside function, company =", company)
show_local()
print("Outside again, company =", company)

print("\n----- global keyword -----")
change_global()
print("Outside function, count =", count)

print("\n----- Lifetime of variables -----")
lifetime_demo()
try:
    print(temp)
except NameError:
    print("temp does not exist outside the function")
print("Global variable count still exists =", count)

print("\n----- Lambda functions -----")
square = lambda x: x * x
cube = lambda x: x * x * x
maximum = lambda a, b: a if a > b else b
addition = lambda a, b: a + b

print("Square of 5      =", square(5))
print("Cube of 3        =", cube(3))
print("Maximum of 8, 12 =", maximum(8, 12))
print("Sum of 7 and 9   =", addition(7, 9))
