class CircularList(list):
    def __getitem__(self, index):
        return super().__getitem__(index % len(self))


PATTERN = CircularList(list("roygbv"))


def main():
    dist = compute_distance("roygbv")
    assert dist == 11
    dist = compute_distance("vbgyor")
    assert dist == 30
    assert compute_distance("vvvvvv") == 35
    input = open("input.txt").read()
    print(compute_distance(input.strip()))
    assert rearrange_to_maximize_distance("rybryb") == "rrbbyy"
    rearranged = rearrange_to_maximize_distance(input.strip())
    print(compute_distance(rearranged))


def letter_distance(c1: str, c2: str) -> int:
    idx1 = PATTERN.index(c1)
    idx2 = PATTERN.index(c2)
    if idx2 <= idx1:
        idx2 += len(PATTERN)
    return idx2 - idx1


def rearrange_to_maximize_distance(program: str) -> str:
    """
    Rearrange the characters in the program to maximize the total calculated distance.

    Example: rybryb -> rrbbyy

    Find Pairs first, then organize pairs by furthest distance from last pairs.

    Pairs of "r" should always come first."""

    char_counts = {}
    for c in program:
        char_counts[c] = char_counts.get(c, 0) + 1

    result = ["r" * char_counts["r"]]

    char_counts["r"] = 0

    # while chars still available, look for next char that is furthest away
    while any(char_counts.values()):
        last_char = result[-1][-1]
        best_char = None
        max_dist = -1
        for char, count in char_counts.items():
            if count > 0:
                dist = letter_distance(last_char, char)
                if dist > max_dist:
                    max_dist = dist
                    best_char = char
        result.append(best_char * char_counts[best_char])
        char_counts[best_char] = 0

    return "".join(result)


def compute_distance(program: str) -> int:
    total_dist = 0
    current_pos = "r"

    for c in program:
        total_dist += letter_distance(current_pos, c)
        current_pos = c

    return total_dist


if __name__ == "__main__":
    main()
