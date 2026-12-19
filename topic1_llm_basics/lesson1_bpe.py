"""Topic 1, Lesson 1 add-on: Byte Pair Encoding (BPE).

One BPE training step: count neighbouring pairs, then merge the most frequent pair.
"""


# Part 1: count neighbouring pairs
def count_pairs(tokens):
    pair_counts = {}

    for i in range(len(tokens) - 1):
        pair = (tokens[i], tokens[i + 1])

        pair_counts[pair] = pair_counts.get(pair, 0) + 1

    return pair_counts


# Part 2: merge a pair
def merge_pair(tokens, pair):
    result = []
    i = 0

    while i < len(tokens):
        if i + 1 < len(tokens) and pair == (tokens[i], tokens[i + 1]):
            joined_string = "".join((tokens[i], tokens[i + 1]))

            result.append(joined_string)
            i += 2

        else:
            result.append(tokens[i])
            i += 1

    return result


if __name__ == "__main__":
    text = "low lower lowest"
    tokens = list(text.replace(" ", ""))
    print("Start: ", tokens)

    pair_counts = count_pairs(tokens)
    best = max(pair_counts, key=pair_counts.get)
    print("Most frequent pair: ", best)

    tokens = merge_pair(tokens, best)
    print("After merge: ", tokens)

    print(merge_pair(["l", "o", "w"], ("l", "o")) == ["lo", "w"])
    print(merge_pair(["l", "o", "w", "l", "o"], ("l", "o")) == ["lo", "w", "lo"])
    print(merge_pair(["a", "b", "c"], ("x", "y")) == ["a", "b", "c"])
