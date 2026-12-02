import sys

fn = sys.argv[1] if len(sys.argv) > 1 else "test.txt"

with open(fn, "r") as f:
    program = f.read().strip()

pattern = "roygbv" 

def sum_1(p: str)->int:
    return calc_dist(p)

def sum_2(p: str)->int:
    return calc_dist(rearrange(p))

def rearrange(prog: str)->str:
    return "".join(sorted(prog, key="rvbgyo".index))

def steps_to(curr: str, target: str)->int:
    steps = (pattern.index(target) - pattern.index(curr)) % len(pattern)
    return steps or len(pattern)

def calc_dist(prog: str)->int:
    total, curr = 0, "r"
    for c in prog:
        total += steps_to(curr, c)
        curr = c
    return total

print("task 1: "+ str(sum_1(program)))
print("task 2: "+ str(sum_2(program)))
