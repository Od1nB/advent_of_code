import sys
from fractions import Fraction
from functools import cache

fn = sys.argv[1] if len(sys.argv) > 1 else "test.txt"
sys.setrecursionlimit(10_000)

equals = "="
def equation(rhs: int, *terms: tuple[int, str]) -> dict[str, Fraction]:
    eq = {equals: Fraction(rhs)}
    for coef, name in terms:
        eq[name] = eq.get(name, 0) + Fraction(coef)
    return eq

x_eqs: list[dict[str, Fraction]] = []
y_eqs: list[dict[str, Fraction]] = []
instrs: dict[str, tuple] = {}
with open(fn, "r") as f:
    for line in f.read().split("\n"):
        match line.split():
            case []:
                continue
            case [name, "is", "at", coords]:
                x, y = map(int, coords.split(","))
                instrs[name] = ("at", x, y)
                x_eqs.append(equation(x,(1,name)))
                y_eqs.append(equation(y, (1,name)))
            case [name, "is", "between", a, "and", b]:
                instrs[name] = ("mid", a, b)
                x_eqs.append(equation(0,(-1,a),(-1,b), (2,name)))
                y_eqs.append(equation(0,(-1,a),(-1,b), (2,name)))
            case [name, "is", delta, "from", src]:
                dx, dy = map(int, delta.split(","))
                instrs[name] = ("off", src, dx, dy)
                x_eqs.append(equation(dx, (1,name),(-1, src)))
                y_eqs.append(equation(dy, (1,name),(-1, src)))
            case _:
                raise ValueError(f"unparsed line: {line!r}")



in_progress: set[str] = set()
@cache
def resolve(name: str) -> tuple[int, int]:
    if name in in_progress:
        print(f"error: location {name!r} depends on itself (cycle), using 0,0", file=sys.stderr)
        return 0, 0
    in_progress.add(name)
    try:
        return resolve_instr(name)
    finally:
        in_progress.discard(name)


def resolve_instr(name: str) -> tuple[int, int]:
    match instrs.get(name):
        case None:
            print(f"error: location {name!r} is not defined, using 0,0", file=sys.stderr)
            return 0, 0
        case ("at", x, y):
            return x, y
        case ("off", src, dx, dy):
            x, y = resolve(src)
            return x + dx, y + dy
        case ("mid", a, b):
            (x1, y1), (x2, y2) = resolve(a), resolve(b)
            if (x1 + x2) % 2 or (y1 + y2) % 2:
                print(f"error: non-integer midpoint at {name!r}, rounding down", file=sys.stderr)
            return (x1 + x2) // 2, (y1 + y2) // 2
        case _:
            print(f"error: something is wrong for {name!r}, using 0,0", file=sys.stderr)
            return 0,0


def eliminate(eq: dict, name: str, solved_eq: dict) -> None:
    factor = eq[name]
    for key, coef in solved_eq.items():
        eq[key] = eq.get(key, 0) - factor * coef
        if eq[key] == 0 and key != equals:
            del eq[key]

def unknowns(eq: dict) -> list[str]:return [key for key in eq if key != equals]
def solve_for(target: str, equations: list[dict]) -> Fraction | None:
    solved: dict[str, dict] = {}
    for eq in equations:
        eq = dict(eq)

        while True:
            known = [name for name in unknowns(eq) if name in solved] 
            if not known:
                break
            eliminate(eq, known[0], solved[known[0]])

        if unknowns(eq) == [target]:
                return eq[equals]/ eq[target]

        others = [name for name in unknowns(eq) if name != target]
        if not others:
            if eq[equals] != 0:
                print("error: something is ugga bugga, skipping", file=sys.stderr)
            continue
        name = others[0]
        scale = eq[name]
        solved[name] = {key: coef / scale for key, coef in eq.items()}

    return None


def locate(name: str) -> tuple[Fraction, Fraction]:
    x, y = solve_for(name, x_eqs), solve_for(name, y_eqs)
    if x is None or y is None:
        print(f"error: location {name!r} is not determined, using 0,0", file=sys.stderr)
        return Fraction(0), Fraction(0)
    return x, y


print("task 1: " + ",".join(map(str, resolve("SHOVEL"))))
print("task 2: " + ",".join(map(str, locate("X"))))
