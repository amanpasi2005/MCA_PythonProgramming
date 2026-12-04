print("----- Tuple -----")
roll_numbers = (101, 102, 103, 104, 105, 106)
print("Tuple =", roll_numbers)
for roll in roll_numbers:
    print("Roll number:", roll)

print("First element  =", roll_numbers[0])
print("Last element   =", roll_numbers[-1])
print("Slicing [1:4]  =", roll_numbers[1:4])
print("Concatenation  =", roll_numbers + (107, 108))

print("\n----- Sets -----")
course_a = {101, 102, 103, 104, 105}
course_b = {104, 105, 106, 107}
print("Course A =", course_a)
print("Course B =", course_b)

print("Union                =", course_a | course_b)
print("Intersection         =", course_a & course_b)
print("Difference (A - B)   =", course_a - course_b)
print("Symmetric difference =", course_a ^ course_b)

small = {101, 102}
print("\nIs {101, 102} a subset of A?   ", small.issubset(course_a))
print("Is A a superset of {101, 102}? ", course_a.issuperset(small))

course_a.add(110)
print("After adding 110   =", course_a)
course_a.remove(110)
print("After removing 110 =", course_a)

print("\n----- Set comprehension -----")
squares = {x * x for x in range(1, 11) if x % 2 == 0}
print("Squares of even numbers from 1 to 10 =", squares)
