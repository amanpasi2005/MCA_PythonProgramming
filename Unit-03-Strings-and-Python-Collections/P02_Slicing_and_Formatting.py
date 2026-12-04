full_name = input("Enter full name: ")
email = input("Enter email address: ")
mobile = input("Enter mobile number: ")

space = full_name.index(" ")
first_name = full_name[:space]
last_name = full_name[space + 1:]
reversed_name = full_name[::-1]

at = email.index("@")
username = email[:at]
domain = email[at + 1:]
last_four = mobile[-4:]

print("\nFirst name    :", first_name)
print("Last name     :", last_name)
print("Reversed name :", reversed_name)
print("Username      :", username)
print("Domain        :", domain)
print("Last 4 digits :", last_four)

print("\nPositive and negative indexing")
print("First letter :", full_name[0])
print("Last letter  :", full_name[-1])
print("Third letter :", full_name[2])
print("Third from last :", full_name[-3])

print("\nStudent information")
print(f"Name   : {full_name}")
print(f"Email  : {email}")
print(f"Mobile : XXXXXX{last_four}")

print("Name   : {}".format(full_name))
print("Email  : %s" % email)
