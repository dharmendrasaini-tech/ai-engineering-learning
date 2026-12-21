"""Topic 1, Lesson 3: Temperature.

Simulates a model choosing the next word 10 times, at low and high temperature.
This is a demonstration only; no API call is made.
"""
import random

# The 4 possible next words after "The sky is"
options = ["blue", "clear", "falling", "green"]

# The chance of each word, in the same order as options
low_temp_chances = [99, 1, 0, 0]       # temperature 0.2: the top word is almost certain
high_temp_chances = [47, 29, 17, 6]    # temperature 2.0: chances are more equal

# Runs only when this file is executed directly, not when it is imported.
if __name__ == "__main__":
    # random.choices picks from options k times; a bigger weight means picked more often.
    low_picks = random.choices(options, weights=low_temp_chances, k=10)
    high_picks = random.choices(options, weights=high_temp_chances, k=10)

    print("Low temperature: ", low_picks)    # almost always "blue"
    print("High temperature:", high_picks)   # a mix, changes on every run
