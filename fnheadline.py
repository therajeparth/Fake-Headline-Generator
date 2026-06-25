import random

subjects=[
    "Virat Kohli",
    "Vijay Sir",
    "Narender Modi",
    "Nirmala",
    "Auto rickshaw Driver from pusad",
    "Monkeys",
    "Dogs"

]

actions=[
    "launches",
    "cancels",
    "eats",
    "dances ",
    "orders",
    "celebrets"
]

place_or_thing=[
    "at red wall",
    "in Mumbai Local Train",
    "a plate of vada pav",
    "inside Circus",
    "during cricket match",
    "on footpath"
]

while True:
    subject=random.choice(subjects);
    action=random.choice(actions);
    place_or_things=random.choice(place_or_thing);
    headline=f" BREAKING NEWS : {subject} {action} {place_or_things} "
    print("\n"+headline)
    user=input("want more headlines (YES/NO): ").strip()
    if user=="NO":
        break
print("Thank You Have a nice Day ")