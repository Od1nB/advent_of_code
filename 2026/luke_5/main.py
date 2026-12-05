import sys
from collections.abc import Callable

fn = sys.argv[1] if len(sys.argv) > 1 else "test.txt"

with open(fn, "r") as f:
    tokens = [t.strip("[]") for t in f.read().split()]

type Button = Callable[[int],int]
def make_button(tok: str)->Button:
    if tok == "oct":
        return lambda v: int(oct(v)[2:])
    if tok == "bksp":
        return lambda v: int(str(v)[:-1] or 0)
    if tok.startswith("*"):
        return lambda v, a=int(tok[1:]): v * a
    if tok.startswith("/"):
        return lambda v, a=int(tok[1:]): v // a
    if "->" in tok:
        a, b = tok.split("->")
        return lambda v, a=a, b=b: int(str(v).replace(a, b))
    return lambda v, a=tok: int(str(v) + a) if v else int(a)

buttons = [make_button(t) for t in tokens]

def reachable(presses: int) -> set[int]:
    seen = {0}
    frontier = {0}
    for _ in range(presses):
        frontier = {f(v) for v in frontier for f in buttons}
        seen |= frontier
    return seen

def reachable_all(limit: int = 9999) -> set[int]:
    seen = {0}
    frontier = {0}
    while frontier:
        frontier = {
            r
            for v in frontier
            for f in buttons
            if (r := f(v)) <= limit
        } - seen
        seen |= frontier
    return seen

print("task 1: " + str(sum(reachable(3))))
print("task 2: " + str(sum(reachable_all())))
