import sys
from collections import Counter

fn = sys.argv[1] if len(sys.argv) > 1 else "test.txt"

with open(fn, "rb") as f:
    nums = list(map(int, f.readlines()))

def sum_1(nums: list[int]):
    c = Counter(list(nums))
    items = [item for item, _ in c.most_common(3)]
    if len(items) != 3:
        raise ValueError
    return items[0]*items[1]*items[2]

def sum_2(nums :list[int]):
    c = Counter(list(nums))
    items = [item for item, _ in c.most_common()[-3:]]
    if len(items) != 3:
        raise ValueError
    return items[0]*items[1]*items[2]

print("task 1: "+ str(sum_1(nums)))
print("task 2: "+ str(sum_2(nums)))

