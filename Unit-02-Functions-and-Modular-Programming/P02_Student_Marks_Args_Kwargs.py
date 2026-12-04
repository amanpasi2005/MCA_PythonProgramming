def find_result(*marks):
    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)
    return total, average, highest


def show_result(name, subjects, marks, **details):
    total, average, highest = find_result(*marks)

    print("\n----- STUDENT RESULT -----")
    print("Name :", name)
    for key, value in details.items():
        print(key, ":", value)

    print("\nSubject          Marks")
    for i in range(len(subjects)):
        print(f"{subjects[i]:<15} {marks[i]:>6}")

    print("\nTotal marks   :", total)
    print("Average marks :", round(average, 2))
    print("Highest marks :", highest)


name = input("Enter student name: ")
roll = input("Enter roll number: ")
student_class = input("Enter class: ")
n = int(input("How many subjects? "))

subjects = []
marks = []
for i in range(n):
    subject = input("Enter subject name: ")
    mark = float(input("Enter marks in " + subject + ": "))
    subjects.append(subject)
    marks.append(mark)

show_result(name, subjects, marks, Roll_No=roll, Class=student_class)
