import string
print("Password Complexity Checker")
print("----------------------------")

password = input("Enter your password: ")
score = 0
if len(password) >= 8: # Checking password length
    score += 2
else:
    print("Password should contain at least 8 characters.")
upper = False   # here i am Checking uppercase letters
lower = False
digit = False
special = False

for char in password:
    if char.isupper():
        upper = True

    elif char.islower():
        lower = True

    elif char.isdigit():
        digit = True

    elif char in string.punctuation:
        special = True
if upper:        # Calculating password strength
    score += 1
else:
    print("Add at least one uppercase letter.")

if lower:
    score += 1
else:
    print("Add at least one lowercase letter.")

if digit:
    score += 1
else:
    print("Add at least one number.")

if special:
    score += 1
else:
    print("Add at least one special character.")


print("\nPassword Strength Result")  # Displaying the result

if score <= 2:
    print("Strength: Weak")
elif score <= 4:
    print("Strength: Medium")
else:
    print("Strength: Strong")

print("Score:", score, "/ 6")
