# Review: decisions + nested + logical operators
mood = input("Your mood (brave/chill)?\n").strip().lower()
weather = input("\nWeather (sunny/rainy/windy)?\n").strip().lower()
has_map = input("\nDo you have a map (yes/no)?\n").strip().lower() == "yes"

# Uses OR and AND, plus a nested decision; also shows NOT
if (mood == "brave" or weather == "sunny") and has_map:
    path = input("\nChoose your path (cave/bridge):\n").strip().lower()  # nested
    if path == "cave":
        print("\nYou explore the cave and find sparkling crystals!")
    else:
        print("\nYou cross the old bridge and reach a scenic lookout.")
elif not has_map:
    print("\nYou don't have a map — stick to the marked trail.")
else:
    print("\nConditions uncertain — take the short loop and head back safely.")
