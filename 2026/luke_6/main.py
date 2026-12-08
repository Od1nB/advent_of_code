import sys
from collections import Counter, defaultdict, deque

fn = sys.argv[1] if len(sys.argv) > 1 else "test.txt"

graph: dict[int, set[int]] = defaultdict(set)
with open(fn, "r") as f:
    for line in f.read().split():
        a, rest = line.split("-")
        a = int(a)
        for b in map(int, rest.split(",")):
            graph[a].add(b)
            graph[b].add(a)

(Counter(len(v) for v in graph.values()).get(2)) # 4 cornes
(len(graph)) # Num ligths. Can be sqrted ==> square

def bfs(start: int) -> dict[int, int]:
    dist = {start: 0}
    q = deque([start])
    while q:
        x = q.popleft()
        for y in graph[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                q.append(y)
    return dist


corners = [k for k, v in graph.items() if len(v) == 2]
dists = [bfs(c) for c in corners]
n = int(len(graph) ** 0.5)
middle = next(x for x in graph if all(d[x] == n - 1 for d in dists))

d0 = dists[0] # d0 = r + c
neighbour_corner = next(corner for corner in corners if d0[corner] == n - 1)
d1 = bfs(neighbour_corner) # d1 = r + (n-1-c)
# ==> r = (d0 + d1 - (n-1)) / 2 && c = (d0 - d1 + (n-1)) / 2
pos = {x: ((d0[x] + d1[x] - (n - 1)) // 2, (d0[x] - d1[x] + (n - 1)) // 2) for x in graph}

if fn == "test.txt":
    targets, query = {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7
else:
    targets, query = {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026

orientations = [
    lambda r, c: (r, c),
    lambda r, c: (c, -r),
    lambda r, c: (-r, -c),
    lambda r, c: (-c, r),
    lambda r, c: (r, -c),
    lambda r, c: (-c, -r),
    lambda r, c: (-r, c),
    lambda r, c: (c, r),
]


def place(turn) -> dict[int, tuple[int, int]]:
    turned = {x: turn(r, c) for x, (r, c) in pos.items()}
    dx = targets[1][0] - turned[1][0]
    dy = targets[1][1] - turned[1][1]
    return {x: (a + dx, b + dy) for x, (a, b) in turned.items()}


for turn in orientations:
    world = place(turn)
    if all(world[k] == t for k, t in targets.items()):
        answer = world[query]

print("task 1: " + str(middle))
print("task 2: " + ",".join(map(str, answer)))
