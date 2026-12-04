from datetime import datetime, date

now = datetime.now()
print("Current date and time =", now)
print("Day   =", now.day)
print("Month =", now.month)
print("Year  =", now.year)

first_date = date(2025, 1, 15)
today = date.today()
difference = today - first_date
print("\nDays between", first_date, "and", today, "=", difference.days)
