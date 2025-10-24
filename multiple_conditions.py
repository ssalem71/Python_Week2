# Multiple conditions with OR
adventure = input("What type of adventure should I have?\n").strip().lower()

if adventure in ("scary", "short"):
    print("\nEntering the dark forest!")
elif adventure in ("safe", "long"):
    print("\nTaking the safe route!")
else:
    print("\nNot sure which route to take.")
