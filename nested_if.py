# Ask for the cover type
cover = input("What type of cover does the book have? (hard/soft)\n").strip().lower()

# Nested decision
if cover == "soft":
    perfect = input("Is the book perfect-bound? (yes/no)\n").strip().lower()
    if perfect == "yes":
        print("\nSoft cover, perfect bound books are very popular!")
    else:
        print("\nSoft covers with coils or stitches are great for short books")
elif cover == "hard":
    print("\nBooks with hard covers can be more expensive!")
else:
    print("\nUnknown cover type. Please enter 'hard' or 'soft'.")
