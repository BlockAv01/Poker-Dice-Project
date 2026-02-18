'''
Ava Block

This code takes five dice values that are input by the user and outputs a score based on the rules of a dice game.
This dice game has eight categories that the dice can fall into, but you can only get the points for each category once,
and if the dice don't fall into a new category, the highest category is scratched out. These eight categories are:
five of a kind, large straight, four of a kind, full house, small straight, three of a kind, two pairs, and one pair.

I certify that this code is mine, and mine alone, in accordance with GVSU
academic honesty policy.

February 29, 2024
'''

# Define constants
ONE_PAIR = 10
TWO_PAIR = 20
THREE_OF_KIND = 25
SMALL_STRAIGHT = 30
FULL_HOUSE = 35
FOUR_OF_KIND = 40
LARGE_STRAIGHT = 45
FIVE_OF_KIND = 50

# Create a dictionary to check if a category has been taken yet
selected = {"five_of_kind": False,
         "large_straight": False,
         "four_of_kind": False,
         "full_house": False,
         "small_straight": False,
         "three_of_kind": False,
         "two_pair": False,
         "one_pair": False}

# Define a function to tally dice given a list of five numbers
def tally_dice(dice):
    tally = [0, 0, 0, 0, 0, 0, 0]
    for val in dice:
        val = int(val)
        if val >= 6:
            val = 6
        elif val <= 1:
            val = 1
        tally[val] += 1
    return tally

# Define a function to identify if there is a straight of a certain length in the given dice
def has_straight(length, dice):
    tally = tally_dice(dice)
    count = 0
    results = False
    for i in tally[1:]:
        if i > 0:
            count += 1
            if count >= length:
                results = True
        else:
            count = 0
    return results

# Define a function to check for multiples in the given dice
def has_multiples(count, dice):
    tally = tally_dice(dice)
    results = False
    for i in range(len(tally)):
        if tally[i] >= count:
            results = True
    return results

# Define functions to check for five, four, and three of a kind using the given dice
def five_of_kind(dice):
    results = False
    if has_multiples(5, dice):
        results = True
    return results

def four_of_kind(dice):
    results = False
    if has_multiples(4, dice):
        results = True
    return results

def three_of_kind(dice):
    results = False
    if has_multiples(3, dice):
        results = True
    return results

# Define a function to check for a full house using the given dice
def full_house(dice):
    results = False
    tally = tally_dice(dice)
    for i in tally:
        if i == 3:
            for n in tally:
                if n == 2:
                    results = True
    if five_of_kind(dice) is True:
        results = True
    return results

# Define functions to check for one pair and two pairs using the given dice
def one_pair(dice):
    results = False
    if has_multiples(2, dice) is True:
        results = True
    return results

def two_pair(dice):
    results = False
    tally = tally_dice(dice)
    tally2 = tally[:]
    for i in tally:
        if i == 2:
            tally2.remove(i)
            for n in tally2:
                if n == 2:
                    results = True
    if four_of_kind(dice) is True:
        results = True
    if five_of_kind(dice) is True:
        results = True
    if full_house(dice) is True:
        results = True
    return results

# Define functions to check for a small straight and a large straight using the given dice
def small_straight(dice):
    results = False
    if has_straight(4, dice) is True:
        results = True
    return results

def large_straight(dice):
    results = False
    if has_straight(5, dice) is True:
        results = True
    return results

'''
Define a function to read five dice values, check for errors (numbers greater than 6 or less than 1),
and return a list of those values
'''
def read_dice():
    dice = input('Enter 5 dice values (1-6):')
    dice = dice.split()
    for val in dice:
        val = int(val)
        if val >= 6:
            val = 6
        elif val <= 1:
            val = 1
    return dice

'''
Define a function to change the first category marked False in a dictionary to True.
This is in case the dice values don't match any new categories.
'''
def scratch_highest_category(selected):
    for key, value in selected.items():
        if value is False:
            selected[key] = True
            break

'''
Define a function to calculate the total score based on the previously defined functions.
Use a dictionary to make sure each category can only be selected once.
'''
def score_dice(rounds):
    score = 0
    for num in range(rounds):
        dice = read_dice()
        if five_of_kind(dice) is True and not selected.get("five_of_kind"):
            score += FIVE_OF_KIND
            selected["five_of_kind"] = True
        elif large_straight(dice) is True and not selected.get("large_straight"):
            score += LARGE_STRAIGHT
            selected["large_straight"] = True
        elif four_of_kind(dice) is True and not selected.get("four_of_kind"):
            score += FOUR_OF_KIND
            selected["four_of_kind"] = True
        elif full_house(dice) is True and not selected.get("full_house"):
            score += FULL_HOUSE
            selected["full_house"] = True
        elif small_straight(dice) is True and not selected.get("small_straight"):
            score += SMALL_STRAIGHT
            selected["small_straight"] = True
        elif three_of_kind(dice) is True and not selected.get("three_of_kind"):
            score += THREE_OF_KIND
            selected["three_of_kind"] = True
        elif two_pair(dice) is True and not selected.get("two_pair"):
            score += TWO_PAIR
            selected["two_pair"] = True
        elif one_pair(dice) is True and not selected.get("one_pair"):
            score += ONE_PAIR
            selected["one_pair"] = True
        else:
            scratch_highest_category(selected)
        print('Score:', score)

# Code for instructor testing
if __name__ == '__main__':
    rounds = int(input("# of rounds:"))
    score_dice(rounds)