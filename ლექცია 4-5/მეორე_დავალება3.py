import re

def check_phone(number):
    pattern = r'\(\d{3}\) \d{3}-\d{3}'
    if re.fullmatch(pattern, number):
        return number
    else:
        return "Invalid format"

phone = input("შეიყვანეთ ტელეფონის ნომერი: ")
print(check_phone(phone))