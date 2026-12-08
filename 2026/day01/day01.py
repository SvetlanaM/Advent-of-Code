import sys
from collections import Counter
import math

INPUT_FILE = 'input.txt'
TOP_N = 3

def read_numbers(file_path: str) -> list[int]:
    with open(file_path, encoding='utf-8') as file:
        return list(map(int,file.read().split('\n')[:-1]))

def product_of(pairs: list[tuple[int, int]]) -> int:
    return math.prod(number for number, _ in pairs)

def solve(numbers: list[int]) -> tuple[int, int]:
    ranked = Counter(numbers).most_common()
    return product_of(ranked[:TOP_N]), product_of(ranked[-TOP_N:])

if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
    most_common, least_common = solve(read_numbers(path))
    print(f"Part 1: {most_common}")
    print(f"Part 2: {least_common}")

