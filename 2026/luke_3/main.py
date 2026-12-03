import sys

fn = sys.argv[1] if len(sys.argv) > 1 else "test.txt"

with open(fn, "r") as f:
    lines = list(f.readlines())

def parse():
    points = set()
    rows = {}
    for r, line in enumerate(lines):
        # print(r, line)
        for c, char in enumerate(line):
            if char == "#":
                # print((r,c))
                if not rows.get(r):
                    rows[r] = [c]
                else:
                    rows[r].append(c)
                
                points.add((r,c))
    return points, rows

def count_squares(points, rows) -> int:
    tot = 0
    for r, cols in rows.items():
        for i in range(len(cols)):
            for j in range(i + 1, len(cols)):
                cl, cr = cols[i], cols[j]
                d = cr - cl
                if (r + d, cl) in points and (r + d, cr) in points:
                    tot += 1 
    return tot

def other_corners(p1, p2):
     (r1, c1), (r2, c2) = p1, p2
     dr, dc = r2 - r1, c2 - c1
     return (r2 - dc, c2 + dr), (r1 - dc, c1 + dr)

def count_rotated_squares(points) -> int:
     count = 0
     for a in points:
         for b in points:
             if a == b: continue

             c, d = other_corners(a, b)
             if c in points and d in points:
                 count += 1
     return count // 4 # each square found from each corner

points, rows = parse()

print("task 1: "+ str(count_squares(points, rows)))
print("task 2: "+ str(count_rotated_squares(points)))
