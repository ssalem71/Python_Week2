# Read inputs
first_text = input("Please enter the first number.\n")
second_text = input("Please enter the second number.\n")

# Convert to integers (assumes valid whole numbers)
first_num = int(first_text)
second_num = int(second_text)

# Compare and report
if first_num < second_num:
    print("\nThe first number is the smallest!")
elif second_num < first_num:
    print("\nThe second number is the smallest!")
else:
    print("\nBoth are equal!")
