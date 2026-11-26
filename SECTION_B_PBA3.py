import re

pattern = r"^(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z0-9]).+$"

n = int(input("Enter number of passwords: "))

for i in range(n):
    password = input("Enter password: ")

    if re.match(pattern, password):
        print(password, "- Valid password")
    else:
        print(password, "- Invalid password")
