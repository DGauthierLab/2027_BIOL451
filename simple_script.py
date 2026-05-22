# This is a comment - it's ignored by Python
# 1. Ask for the user's name
name = input("Enter your name: ")

# 2. Ask for the user's age (convert it to an integer)
age = int(input("Enter your age: "))

# 3. Use logic to determine the greeting
if age < 18:
    print(f"Hello {name}, you are a minor.")
elif age >= 65:
    print(f"Hello {name}, you are a senior.")
else:
    print(f"Hello {name}, you are an adult.")

# 4. A basic loop that counts to 3
print("Starting the countdown:")
for i in range(1, 4):
    print(i)
