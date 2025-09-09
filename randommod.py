import random
print("Random number(1-10):", random.randint(1,10))
colors=["Red","Blue","Green","Yellow"]
print("Random choice from list:",random.choice(colors))
random.shuffle(colors)
print("Shuffled list:",colors)
