import sys

fn = sys.argv[1] if len(sys.argv) > 1 else "test.txt"

with open(fn, "rb") as f:
    nums = list(map(int, f.readlines()))

def sum_1(nums: list[int]):
    ns = sorted(nums)
    for x in ns:
        if 2020-x in ns: return x*(2020-x)

def sum_2(nums :list[int]):
    ns = sorted(nums, reverse=True)
    for x in ns:
        for y in ns:
            if 2020-(x +y) in ns: return x*y*(2020-(x+y))
    return 0

print("task 1: "+ str(sum_1(nums)))
print("task 2: "+ str(sum_2(nums)))

