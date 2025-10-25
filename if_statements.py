# Ask the user for the type of book
book_type = input("What type of book is this? ")

# Check if the book type is 'adventure'
if book_type.lower() == "adventure":
    print("\nI like adventure books!")

# This message is always displayed
print("\nFinished reading book.")

# Ask the user for an activity
activity = input("Please enter the activity to be performed.\n")

# Normalise input to lowercase so 'Calculate' or 'CALCULATE' also match
if activity.lower() == "calculate":
    print("\nPerforming calculations...")
else:
    print("\nPerforming activity...")

# Final message always shown
print("\nActivity completed!")

#
#