def get_details(name, roll_no, course):
    return {"Name": name, "Roll No": roll_no, "Course": course}


def show_details(details):
    print("----- Student Details -----")
    for key, value in details.items():
        print(key, ":", value)
