#A simple python code to identify your password's strength
password = input("Enter your password: ")

length = len(password)

has_upper = False
has_lower = False
has_digit = False
has_special = False

special_characters = "!@#$%^&*()-_=+[]{}|\\:;\"'<>,.?/"

for char in password:
    if char.isupper():
        has_upper = True
    elif char.islower():
        has_lower = True
    elif char.isdigit():
        has_digit = True
    elif char in special_characters:
        has_special = True

score = 0

if length >= 8:
    score += 1
if has_upper:
    score += 1
if has_lower:
    score += 1
if has_digit:
    score += 1
if has_special:
    score += 1

print("\nPassword Analysis")
print("-----------------")
print(f"Length: {length}")
print(f"Uppercase: {has_upper}")
print(f"Lowercase: {has_lower}")
print(f"Numbers: {has_digit}")
print(f"Special Characters: {has_special}")

if score <= 2:
    print("\nStrength: Weak 🔴")
elif score == 3 or score == 4:
    print("\nStrength: Medium 🟡")
else:
    print("\nStrength: Strong 🟢")
