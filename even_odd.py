# Ask the user for a whole number
user_input = input("Please enter a whole number.\n")

# Convert text input to an integer
n = int(user_input)  # assumes a valid integer is entered

# 3) Use modulus to decide if even or odd
if n % 2 == 0:
    print(f"\nThe number {n} is an even number.")
else:
    print(f"\nThe number {n} is an odd number.")
