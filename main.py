import random

subjects = [
    "sharukh khan",
    "virat kohli",
    "nirmala sitaraman",
    "a group of monkey",
    "narendra modi",
    "auto rikshaw driver from delhi",

]

actions = [
    "launches",
    "eats",
    "orders",
    "celibrates",
    "declear war on",
    "carless",

]

place_or_things =[
    "at red fort ",
    "mumbai local train",
    "Plate of samosa",
    "inside parliament",
    "at ganga ghaat",
    "during IPl match",
    "India gate",

]

while True:
    subject= random.choice(subjects)
    action= random.choice(actions)
    place_or_thing= random.choice(place_or_things)

    headline = f"BREAKING NEWS:{subject} {action} {place_or_thing}"
    print(" \n" ,headline )

    user_input = input("\n Do you want another headline(yes/no)--").strip().lower()

    if user_input == "no":
        break

    print("\n Thanks for using the fake news geadline genrator.have a fun day ")












