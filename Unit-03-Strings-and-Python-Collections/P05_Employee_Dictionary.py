employee = {"id": 101, "name": "Amit Kulkarni", "department": "IT", "salary": 55000}
print("Employee =", employee)

employee["email"] = "amit@example.com"
print("\nAfter adding email    =", employee)

employee["salary"] = 60000
print("After updating salary =", employee)

del employee["email"]
print("After deleting email  =", employee)

print("\nKeys   :", list(employee.keys()))
print("Values :", list(employee.values()))
print("Items  :")
for key, value in employee.items():
    print("  ", key, "->", value)

all_employees = {
    101: {"name": "Amit Kulkarni", "department": "IT", "salary": 60000},
    102: {"name": "Neha Deshmukh", "department": "HR", "salary": 45000},
    103: {"name": "Sagar More", "department": "Finance", "salary": 72000},
    104: {"name": "Priya Shah", "department": "IT", "salary": 38000},
}

emp_id = int(input("\nEnter employee ID to search: "))
if emp_id in all_employees:
    print("Employee found:", all_employees[emp_id])
else:
    print("Employee not found")

limit = int(input("\nShow employees earning above: "))
high_salary = {i: e for i, e in all_employees.items() if e["salary"] > limit}
for i in high_salary:
    print(i, high_salary[i])
