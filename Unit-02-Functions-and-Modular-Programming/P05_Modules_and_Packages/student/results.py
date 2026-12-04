def calculate_result(marks):
    total = sum(marks)
    percentage = total / len(marks)
    if percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "Fail"
    return total, percentage, grade


def show_result(marks):
    total, percentage, grade = calculate_result(marks)
    print("----- Student Result -----")
    print("Total      :", total)
    print("Percentage :", round(percentage, 2))
    print("Grade      :", grade)
