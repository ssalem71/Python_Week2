# Ask the user for a direction
direction = input("Towards which direction should I go (up, down, left or right)?\n")

# Normalise to lowercase and strip spaces
d = direction.lower()

if d == "up":
    print("\nI am moving in an upward direction!")
elif d == "down":
    print("\nI am moving in a downward direction!")
elif d == "left":
    print("\nI am moving to the left!")
elif d == "right":
    print("\nI am moving to the right!")
else:
    print("\nUnknown direction. Please choose up, down, left or right.")
