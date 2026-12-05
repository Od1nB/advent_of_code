import sys

fn = sys.argv[1] if len(sys.argv) > 1 else "test.txt"

with open(fn, "r") as f:
    lines = [l for l in map(str.strip, f.readlines()) if l]

def fits(line: str, length: int) -> bool:
    instructions = {}
    for pos, color in enumerate(line):
        if color == "?":
            continue
        if instructions.setdefault(pos % length, color) != color:
            return False
    return True

def cheapest_print(line: str) -> int:
    for n in range(1, len(line) + 1):
        if fits(line, n):
            return n
    return len(line)

def sum_1()->int:
    tot = 0
    for line in lines:
        tot += cheapest_print(line)
    return tot
    
def sum_2()->int:
    return cheapest_print("".join(lines))

print("task 1: "+ str(sum_1()))
print("task 2: "+ str(sum_2()))
