"""Topic 1, Lesson 1 add-on: Byte Pair Encoding (BPE).

One BPE training step: count neighbouring pairs, then merge the most frequent pair.
Repeating these two steps builds longer and longer tokens.
"""


# Part 1: count neighbouring pairs
def count_pairs(tokens):
    # Dictionary: key = a pair of tokens, value = how many times it appears.
    pair_counts = {}

    # Stop one position early: the last token has no right-hand neighbour.
    for i in range(len(tokens) - 1):
        # Take the token and its right-hand neighbour as one pair.
        pair = (tokens[i], tokens[i + 1])

        # .get(pair, 0) returns the current count, or 0 if the pair is new; then add 1.
        pair_counts[pair] = pair_counts.get(pair, 0) + 1

    return pair_counts


# Part 2: merge a pair
def merge_pair(tokens, pair):
    # Build a new list instead of changing the original.
    result = []
    i = 0

    # A while loop is used because i sometimes moves by 2 and sometimes by 1.
    while i < len(tokens):
        # First check i + 1 is inside the list, then check if the two tokens match the pair.
        if i + 1 < len(tokens) and pair == (tokens[i], tokens[i + 1]):
            # Join the two strings into one token, e.g. "l" + "o" -> "lo".
            joined_string = "".join((tokens[i], tokens[i + 1]))

            result.append(joined_string)
            # Both tokens are used, so skip ahead by 2.
            i += 2

        else:
            # No match: keep this token as it is and move ahead by 1.
            # This also adds the last token, so the loop always finishes.
            result.append(tokens[i])
            i += 1

    return result


# Runs only when this file is executed directly, not when it is imported.
if __name__ == "__main__":
    text = "low lower lowest"

    # Start of BPE: every character is its own token.
    # Note: removing spaces is a simplification; real BPE never merges across words.
    tokens = list(text.replace(" ", ""))
    print("Start: ", tokens)

    # Step 1: count every neighbouring pair.
    pair_counts = count_pairs(tokens)

    # Step 2: pick the pair with the highest count (BPE always merges the most frequent pair).
    best = max(pair_counts, key=pair_counts.get)
    print("Most frequent pair: ", best)

    # Step 3: merge that pair everywhere, and save the result for the next round.
    tokens = merge_pair(tokens, best)
    print("After merge: ", tokens)

    # Quick checks: each line should print True.
    print(merge_pair(["l", "o", "w"], ("l", "o")) == ["lo", "w"])
    print(merge_pair(["l", "o", "w", "l", "o"], ("l", "o")) == ["lo", "w", "lo"])
    print(merge_pair(["a", "b", "c"], ("x", "y")) == ["a", "b", "c"])  # pair not found
