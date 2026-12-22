# 8. Write a program to shuffle a list using random module.

import random

cards = ["Ace", "King", "Queen", "Jack", "10", "9", "8"]
print("Before shuffle:", cards)

random.shuffle(cards)
print("After shuffle: ", cards)
