# AND logic with two inputs
heard = input("What did I hear?\n").strip().lower()
seen  = input("\nWhat did I see?\n").strip().lower()

if heard == "grrr" and seen == "two red eyes":
    print("\nThere is a scary creature.  I should get out of here!")
else:
    print("\nI am a little scared but I will continue.")
