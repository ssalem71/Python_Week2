# Nested decisions: find the phone
place = input("Where should I look?\n").strip().lower()

if place == "in the bedroom":
    spot = input("Where in the bedroom should I look?\n").strip().lower()
    if spot == "under the bed":
        print("Found some shoes but no phone.")
    else:
        print("Found some mess but no phone.")
elif place == "in the bathroom":
    spot = input("Where in the bathroom should I look?\n").strip().lower()
    if spot == "in the bathtub":
        print("Found a rubber duck but no phone")
    else:
        print("Found bathroom stuff but no phone.")
elif place == "in the living room":
    spot = input("Where in the living room should I look?\n").strip().lower()
    if spot == "on the table":
        print("Yes! I found my phone!")
    else:
        print("Found some stuff but no phone.")
else:
    print("I do not know where that is but I will keep looking.")
