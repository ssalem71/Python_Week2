# Initialise counters
even_count = 0
odd_count = 0

# Read three whole numbers
n1 = int(input("Please enter the first whole number.\n"))
n2 = int(input("Please enter the second whole number.\n"))
n3 = int(input("Please enter the third whole number.\n"))

# Update counters for each number
for n in (n1, n2, n3):
    if n % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

# Final report
print(f"\nThere were {even_count} even and {odd_count} odd numbers.")
