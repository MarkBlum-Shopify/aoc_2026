from collections import defaultdict

f = open("t.txt").readlines()
# f = open("test.txt").readlines()


g = defaultdict(set)
in_degree = defaultdict(set)
max_number = 0

numbers = set()
for line in f:
    line = line.strip()
    start_node, connected_to = line.split("-")
    connected_lst = connected_to.split(",")
    for connected_node in connected_lst:
        g[start_node].add(connected_node)
        g[connected_node].add(start_node)
        numbers.add(start_node)
        numbers.add(connected_node)
        max_number = max(max_number, int(start_node))
        max_number = max(max_number, int(connected_node))
in_degree = {k: len(v) for k, v in g.items()}

# for i in range(max_number + 1):
#     if str(i) not in numbers:
#         print(f"{i} not in numbers")
corners = [k for k, v in g.items() if len(v) == 2]
# print(corners)
# print(len(numbers))
from math import sqrt

m = int(sqrt(len(numbers)))

grid = [["."] * m for _ in range(m)]
# for line in grid:
#     print(line)
# grid = defaultdict(str)

start = corners[0]
seen = set()
from collections import deque

## build perimeter  then one row at a time

grid[0][0] = start
seen = set()
curr_node = start
shared = g[start]
seen.add(curr_node)
for _ in range(m // 2):
    neighbors = [neighbor for neighbor in g[curr_node]]
    candidates = set()
    for nei in neighbors:
        for nei_nei in g[nei]:
            if nei_nei in candidates:
                curr_node = nei_nei
            if nei_nei in seen:
                continue
            candidates.add(nei_nei)
            seen.add(nei_nei)

# print("asdasdf")
# print(curr_node)

# part 2

num_to_grid = dict()
num_to_grid[start] = (0, 0)
seen = set()
seen.add(start)

grid[0][0] = start
for yi in range(m):
    for xi in range(m):
        # for line in grid:
        #     print(line)
        if yi == 0 and xi == 0:
            # arbitrarily pick the first
            pass
        elif xi == 0:
            above = grid[yi - 1][xi]
            neighbors_of_above = g[above]
            # print(xi, yi, grid[yi][xi - 1], neighbors_of_above)
            candidate = sorted(
                [
                    (nei, len(g[nei]))
                    for nei in neighbors_of_above
                    if nei not in num_to_grid
                ],
                key=lambda x: x[1],
            )[0][0]
            grid[yi][xi] = candidate
            num_to_grid[candidate] = (xi, yi)
            seen.add(candidate)

        elif yi == 0:
            to_left = grid[yi][xi - 1]
            neighbors_of_left = g[to_left]
            # print(xi, yi, grid[yi][xi - 1], neighbors_of_left)
            candidate = sorted(
                [
                    (nei, len(g[nei]))
                    for nei in neighbors_of_left
                    if nei not in num_to_grid
                ],
                key=lambda x: x[1],
            )[0][0]
            grid[yi][xi] = candidate
            num_to_grid[candidate] = (xi, yi)
            seen.add(candidate)
        else:
            to_left = grid[yi][xi - 1]
            neighbors_of_left = g[to_left]
            above = grid[yi - 1][xi]
            neighbors_of_above = g[above]
            candidates = list(neighbors_of_left.intersection(neighbors_of_above))
            candidate = [
                candidate for candidate in candidates if candidate not in seen
            ][0]
            grid[yi][xi] = candidate
            num_to_grid[candidate] = (xi, yi)
            seen.add(candidate)

normal_rotated_90 = [list(row) for row in zip(*grid[::-1])]
normal_rotated_180 = [list(row) for row in zip(*normal_rotated_90[::-1])]
normal_rotated_270 = [list(row) for row in zip(*normal_rotated_180[::-1])]

flipped = [list(row) for row in zip(*grid)]
flipped_rotated_90 = [list(row) for row in zip(*flipped[::-1])]
flipped_rotated_180 = [list(row) for row in zip(*flipped_rotated_90[::-1])]
flipped_rotated_270 = [list(row) for row in zip(*flipped_rotated_180[::-1])]
flipped_anti = [list(row) for row in zip(*grid[::-1])][::-1]
flipped_anti_rotated_90 = [list(row) for row in zip(*flipped_anti[::-1])]
flipped_anti_rotated_180 = [list(row) for row in zip(*flipped_anti_rotated_90[::-1])]
flipped_anti_rotated_270 = [list(row) for row in zip(*flipped_anti_rotated_180[::-1])]
flipped_vert = grid[::-1]
flipped_vert_rotated_90 = [list(row) for row in zip(*flipped_vert[::-1])]
flipped_vert_rotated_180 = [list(row) for row in zip(*flipped_vert_rotated_90[::-1])]
flipped_vert_rotated_270 = [list(row) for row in zip(*flipped_vert_rotated_180[::-1])]
flipped_horiz = [row[::-1] for row in grid]
flipped_horiz_rotated_90 = [list(row) for row in zip(*flipped_horiz[::-1])]
flipped_horiz_rotated_180 = [list(row) for row in zip(*flipped_horiz_rotated_90[::-1])]
flipped_horiz_rotated_270 = [list(row) for row in zip(*flipped_horiz_rotated_180[::-1])]
# print(grid[m // 2][m // 2])
# print(flipped[m // 2][m // 2])
# print(flipped_anti[m // 2][m // 2])
# for line in grid:
#     print(line)
#
#   1-2: dx = 18, dy = -29
#   2-3: dx = 27, dy = -24
#   1-3: dx = 9, dy = 5
for name, curr_grid in [
    ("grid", grid),
    ("grid_90", normal_rotated_90),
    ("grid_180", normal_rotated_180),
    ("grid_270", normal_rotated_270),
    ("flipped", flipped),
    ("flipped_90", flipped_rotated_90),
    ("flipped_180", flipped_rotated_180),
    ("flipped_270", flipped_rotated_270),
    ("flipped_anti", flipped_anti),
    ("flipped_anti_90", flipped_anti_rotated_90),
    ("flipped_anti_180", flipped_anti_rotated_180),
    ("flipped_anti_270", flipped_anti_rotated_270),
    ("flipped_vert", flipped_vert),
    ("flipped_vert_90", flipped_vert_rotated_90),
    ("flipped_vert_180", flipped_vert_rotated_180),
    ("flipped_vert_270", flipped_vert_rotated_270),
    ("flipped_horiz", flipped_horiz),
    ("flipped_horiz_90", flipped_horiz_rotated_90),
    ("flipped_horiz_180", flipped_horiz_rotated_180),
    ("flipped_horiz_270", flipped_horiz_rotated_270),
]:
    points = dict()
    for yi in range(m):
        for xi in range(m):
            if curr_grid[yi][xi] == "2026":
                pass
                # print(f"2026 {name} {xi},{yi}")
            if curr_grid[yi][xi] == "1":
                points[1] = (xi, yi)
            if curr_grid[yi][xi] == "2":
                points[2] = (xi, yi)
            if curr_grid[yi][xi] == "3":
                points[3] = (xi, yi)
    # if abs(points[2][0] - points[1][0]) == abs(10 - 11) and abs(
    #     points[2][1] - points[1][1]
    # ) == abs(22 - 20):
    #     print(name, " asdfadsfasdf")
    #     print(points)
    # print(name, " asdfadsfasdf")

    def dist(v1, v2):
        return v1 - v2

    if (
        (points[2][0] - points[1][0]) == (29 - 47)
        and (points[2][1] - points[1][1]) == (59 - 30)
        and (points[3][0] - points[2][0]) == 27
        and (points[3][1] - points[2][1]) == -24
        and (points[3][0] - points[1][0]) == 9
        and (points[3][1] - points[1][1]) == 5
    ):
        print(name, " asdfadsfasdf")
        for yi in range(m):
            for xi in range(m):
                if int(curr_grid[yi][xi]) == 2026:
                    # (41, 15) is wrong, 38,18 also wrong
                    print(points[1])
                    print(f"{47 + xi - points[1][0]},{30 + yi - points[1][1]}")
                    print(num_to_grid["2026"])
