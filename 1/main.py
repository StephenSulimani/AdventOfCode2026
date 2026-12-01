# Advent of Code 2026 - Day 1
# Stephen D. Sulimani

from typing import Dict, List
from collections import defaultdict


INPUT_FILENAME = "input.txt"


def read_input_file() -> Dict[int, int]:
    data = defaultdict(int)

    lines = open(INPUT_FILENAME, "r").readlines()

    for line in lines:
        line = line.strip()
        if not line:
            continue
        parsed = int(line)
        data[parsed] += 1

    return data


def k_most_frequent(data: Dict[int, int], k: int) -> List[tuple]:
    sorted_data = sorted(data.items(), key=lambda x: x[1], reverse=True)
    return sorted_data[:k]


def k_least_frequent(data: Dict[int, int], k: int) -> List[tuple]:
    sorted_data = sorted(data.items(), key=lambda x: x[1], reverse=False)
    return sorted_data[:k]


def _product(items: List[tuple]) -> int:
    product = 1
    for item in items:
        product *= item[0]
    return product


def main():
    data = read_input_file()
    most_freq = k_most_frequent(data, 3)

    most_freq_product = _product(most_freq)

    least_freq = k_least_frequent(data, 3)

    least_freq_product = _product(least_freq)

    print(f"Product of top 3 frequencies: {most_freq_product}")

    print(f"Product of bottom 3 frequencies: {least_freq_product}")


if __name__ == "__main__":
    main()
