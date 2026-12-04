n = int(input("How many numbers do you want in the list? "))
numbers = []
for i in range(n):
    value = int(input("Enter number: "))
    numbers.append(value)
print("List =", numbers)

position = int(input("\nEnter position to insert at: "))
value = int(input("Enter value to insert: "))
numbers.insert(position, value)
print("After insert =", numbers)

remove_value = int(input("Enter value to remove: "))
if remove_value in numbers:
    numbers.remove(remove_value)
print("After remove =", numbers)

removed = numbers.pop()
print("After pop (removed", removed, ") =", numbers)

numbers.append(100)
numbers.extend([5, 15])
print("After append and extend =", numbers)

print("\nAscending order  :", sorted(numbers))
print("Descending order :", sorted(numbers, reverse=True))

numbers.sort()
numbers.reverse()
print("After sort() and reverse() =", numbers)

print("\nMaximum =", max(numbers))
print("Minimum =", min(numbers))
print("Sum     =", sum(numbers))

print("\nConcatenation :", numbers + [1, 2])
print("Repetition    :", [0, 1] * 3)
print("First element :", numbers[0])
print("Last element  :", numbers[-1])
print("Is 100 in the list?", 100 in numbers)

even = [x for x in numbers if x % 2 == 0]
odd = [x for x in numbers if x % 2 != 0]
squares = [x * x for x in numbers]
print("\nEven numbers :", even)
print("Odd numbers  :", odd)
print("Squares      :", squares)
