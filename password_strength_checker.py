import string

password = input("Enter your password: ")

length = len(password) >= 8
upper = any(c.isupper() for c in password)
lower = any(c.islower() for c in password)
digit = any(c.isdigit() for c in password)
special = any(c in string.punctuation for c in password)

score = sum([length, upper, lower, digit, special])

print("\nPassword Analysis:")
print("Length >= 8:", length)
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digit:", digit)
print("Special Character:", special)

if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Medium")
else:
    print("Strength: Weak")