file = open("student.txt", "w")
n = int(input("How many student records to write? "))
for i in range(n):
    roll = input("Enter roll number: ")
    name = input("Enter name: ")
    course = input("Enter course: ")
    file.write(roll + "," + name + "," + course + "\n")
file.close()
print("Records saved")

file = open("student.txt", "r")
print("\nFull file content:")
print(file.read())
file.close()

file = open("student.txt", "a")
m = int(input("How many more records to add? "))
for i in range(m):
    roll = input("Enter roll number: ")
    name = input("Enter name: ")
    course = input("Enter course: ")
    file.write(roll + "," + name + "," + course + "\n")
file.close()

file = open("student.txt", "r")
print("\nReading line by line:")
line = file.readline()
while line != "":
    print(line.strip())
    line = file.readline()
file.close()

file = open("student.txt", "r")
print("\nAll lines using readlines():")
lines = file.readlines()
for line in lines:
    print(line.strip())
file.close()

print("\nIs the file closed?", file.closed)
