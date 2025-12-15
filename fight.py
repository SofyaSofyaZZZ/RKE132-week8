import random


def calculate_hit(name, weapon):
    base = len(name)
    bonus = random.randint(0, len(weapon))
    return base + bonus
