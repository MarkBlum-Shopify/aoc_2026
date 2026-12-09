import sys

sys.setrecursionlimit(100_000_000)
from collections import defaultdict, deque


f = open("t.txt").readlines()
# f = open("test.txt").readlines()


g = defaultdict(str)
grid = []
max_x = 0
max_y = 0
for yi, line in enumerate(f):
    max_y = max(max_y, yi)
    line = line.strip()
    l = []
    for xi, char in enumerate(line):
        l.append(char)
        max_x = max(max_x, xi)
        if char == ".":
            continue
        g[(xi, yi)] = char
    grid.append(l)
print(max_x, max_y)
# for line in grid:
#     print(line)

from collections import deque

candidates = deque([])

directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
for yi, line in enumerate(grid):
    for xi, el in enumerate(line):
        if el != ".":
            continue

        surrounded_by = []
        for dx, dy in directions:
            px = xi + dx
            py = yi + dy
            if px < 0 or px > max_x or py < 0 or py > max_y:
                surrounded_by.append("#")
            else:
                if grid[py][px] != ".":
                    surrounded_by.append(grid[py][px])
        if len(surrounded_by) > 1:
            candidates.append((xi, yi))

# print(candidates)


candidates_to_matching = {
    "F": [(1, 0), (0, 1)],
    "7": [(-1, 0), (0, 1)],
    "L": [(1, 0), (0, -1)],
    "J": [(-1, 0), (0, -1)],
    "-": [(-1, 0), (1, 0)],
    "|": [(0, 1), (0, -1)],
}

possibilities = set(candidates_to_matching.keys())
while candidates:
    curr_x, curr_y = candidates.popleft()
    # print(curr_x, curr_y)

    if grid[curr_y][curr_x] != ".":
        continue

    curr_possibilities = set(candidates_to_matching.keys())
    # right, left, down, up
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for dx, dy in directions:
        px = curr_x + dx
        py = curr_y + dy
        out_of_bounds = px < 0 or px > max_x or py < 0 or py > max_y
        if out_of_bounds:
            p_val = "#"
        else:
            p_val = grid[py][px]
        if p_val == ".":
            continue

        # right
        if (dx, dy) == (1, 0):
            if p_val in ["-", "7", "J"]:
                curr_possibilities = curr_possibilities.difference(set("7"))
                curr_possibilities = curr_possibilities.difference(set("J"))
                curr_possibilities = curr_possibilities.difference(set("|"))
            if p_val in ["|", "F", "L", "#"]:
                curr_possibilities = curr_possibilities.difference(set("-"))
                curr_possibilities = curr_possibilities.difference(set("F"))
                curr_possibilities = curr_possibilities.difference(set("L"))

        # left
        if (dx, dy) == (-1, 0):
            if p_val in ["-", "F", "L"]:
                curr_possibilities = curr_possibilities.difference(set("F"))
                curr_possibilities = curr_possibilities.difference(set("L"))
                curr_possibilities = curr_possibilities.difference(set("|"))
            if p_val in ["|", "7", "J", "#"]:
                curr_possibilities = curr_possibilities.difference(set("-"))
                curr_possibilities = curr_possibilities.difference(set("7"))
                curr_possibilities = curr_possibilities.difference(set("J"))

        # down
        if (dx, dy) == (0, 1):
            if p_val in ["|", "L", "J"]:
                curr_possibilities = curr_possibilities.difference(set("L"))
                curr_possibilities = curr_possibilities.difference(set("J"))
                curr_possibilities = curr_possibilities.difference(set("-"))
            if p_val in ["-", "7", "F", "#"]:
                curr_possibilities = curr_possibilities.difference(set("|"))
                curr_possibilities = curr_possibilities.difference(set("7"))
                curr_possibilities = curr_possibilities.difference(set("F"))
        # up
        if (dx, dy) == (0, -1):
            if p_val in ["|", "F", "7"]:
                curr_possibilities = curr_possibilities.difference(set("-"))
                curr_possibilities = curr_possibilities.difference(set("F"))
                curr_possibilities = curr_possibilities.difference(set("7"))
            if p_val in ["-", "L", "J", "#"]:
                curr_possibilities = curr_possibilities.difference(set("|"))
                curr_possibilities = curr_possibilities.difference(set("L"))
                curr_possibilities = curr_possibilities.difference(set("J"))
    if len(curr_possibilities) == 1:
        grid[curr_y][curr_x] = list(curr_possibilities)[0]
        for dx, dy in directions:
            px = curr_x + dx
            py = curr_y + dy
            if 0 <= px <= max_x and 0 <= py <= max_y and grid[py][px] == ".":
                candidates.append((px, py))
ans = 0
char_to_cost = {
    ".": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}
for yi, line in enumerate(grid):
    for xi, char in enumerate(line):
        if char not in char_to_cost:
            continue
        ans += char_to_cost[char] * (1 + (yi) + (xi * 1000))
print(ans)


# part 2
#

g = defaultdict(str)
grid = []
max_x = 0
max_y = 0
playable_squares = 0
for yi, line in enumerate(f):
    max_y = max(max_y, yi)
    line = line.strip()
    l = []
    for xi, char in enumerate(line):
        l.append(char)
        if char != "#":
            playable_squares += 1
        max_x = max(max_x, xi)
        if char == ".":
            continue
        g[(xi, yi)] = char
    grid.append(l)


def options(curr_x, curr_y):
    curr_possibilities = set(candidates_to_matching.keys())
    # right, left, down, up
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for dx, dy in directions:
        px = curr_x + dx
        py = curr_y + dy
        out_of_bounds = px < 0 or px > max_x or py < 0 or py > max_y
        if out_of_bounds:
            p_val = "#"
        else:
            p_val = grid[py][px]
        if p_val == ".":
            continue

        # right
        if (dx, dy) == (1, 0):
            if p_val in ["-", "7", "J"]:
                curr_possibilities = curr_possibilities.difference(set("7"))
                curr_possibilities = curr_possibilities.difference(set("J"))
                curr_possibilities = curr_possibilities.difference(set("|"))
            if p_val in ["|", "F", "L", "#"]:
                curr_possibilities = curr_possibilities.difference(set("-"))
                curr_possibilities = curr_possibilities.difference(set("F"))
                curr_possibilities = curr_possibilities.difference(set("L"))

        # left
        if (dx, dy) == (-1, 0):
            if p_val in ["-", "F", "L"]:
                curr_possibilities = curr_possibilities.difference(set("F"))
                curr_possibilities = curr_possibilities.difference(set("L"))
                curr_possibilities = curr_possibilities.difference(set("|"))
            if p_val in ["|", "7", "J", "#"]:
                curr_possibilities = curr_possibilities.difference(set("-"))
                curr_possibilities = curr_possibilities.difference(set("7"))
                curr_possibilities = curr_possibilities.difference(set("J"))

        # down
        if (dx, dy) == (0, 1):
            if p_val in ["|", "L", "J"]:
                curr_possibilities = curr_possibilities.difference(set("L"))
                curr_possibilities = curr_possibilities.difference(set("J"))
                curr_possibilities = curr_possibilities.difference(set("-"))
            if p_val in ["-", "7", "F", "#"]:
                curr_possibilities = curr_possibilities.difference(set("|"))
                curr_possibilities = curr_possibilities.difference(set("7"))
                curr_possibilities = curr_possibilities.difference(set("F"))
        # up
        if (dx, dy) == (0, -1):
            if p_val in ["|", "F", "7"]:
                curr_possibilities = curr_possibilities.difference(set("-"))
                curr_possibilities = curr_possibilities.difference(set("F"))
                curr_possibilities = curr_possibilities.difference(set("7"))
            if p_val in ["-", "L", "J", "#"]:
                curr_possibilities = curr_possibilities.difference(set("|"))
                curr_possibilities = curr_possibilities.difference(set("L"))
                curr_possibilities = curr_possibilities.difference(set("J"))
    return curr_possibilities


def loops_early(xi, yi):
    dx, dy = candidates_to_matching[grid[yi][xi]][0]
    seen = set()
    seen.add((xi, yi))
    q = deque([(xi, yi)])
    while q:
        curr_x, curr_y = q.popleft()
        for dx, dy in candidates_to_matching[grid[curr_y][curr_x]]:
            px = curr_x + dx
            py = curr_y + dy
            if grid[py][px] in (".", "#"):
                return False
            if (px, py) not in seen:
                seen.add((px, py))
                q.append((px, py))

    return len(seen) < playable_squares


def fill(candidates):
    matched = []
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    while candidates:
        curr_x, curr_y = candidates.popleft()
        # print(curr_x, curr_y)

        if grid[curr_y][curr_x] != ".":
            continue
        curr_possibilities = options(curr_x, curr_y)

        if len(curr_possibilities) == 0:
            return False, matched
        if len(curr_possibilities) == 1:
            grid[curr_y][curr_x] = list(curr_possibilities)[0]
            matched.append((curr_x, curr_y))
            if loops_early(curr_x, curr_y):
                return False, matched
            for dx, dy in directions:
                px = curr_x + dx
                py = curr_y + dy
                if 0 <= px <= max_x and 0 <= py <= max_y and grid[py][px] == ".":
                    candidates.append((px, py))
    return True, matched


while True:
    more = False
    for yi in range(max_y + 1):
        for xi in range(max_x + 1):
            if grid[yi][xi] != ".":
                continue
            neis = []
            for dx, dy in directions:
                px = dx + xi
                py = dy + yi
                if 0 <= px <= max_x and 0 <= py <= max_y and grid[py][px] == ".":
                    neis.append((px, py))
            solid_option = None
            to_match = True
            for option in options(xi, yi):
                grid[yi][xi] = option
                if not loops_early(xi, yi):
                    worked, matched = fill(deque(neis))
                    for mx, my in matched:
                        grid[my][mx] = "."
                    grid[yi][xi] = "."
                    if worked and solid_option is None:
                        solid_option = option
                    elif worked and solid_option is not None:
                        to_match = False
                        break

            if to_match and solid_option is not None:
                grid[yi][xi] = solid_option
                fill(deque(neis))
                more = True
    if not more:
        break


print("pt 2")
for line in grid:
    print(line)
ans = 0
for yi, line in enumerate(grid):
    for xi, char in enumerate(line):
        if char not in char_to_cost:
            continue
        ans += char_to_cost[char] * (1 + (yi) + (xi * 1000))
print(ans)
exit()


# part 2
print("pt 2")


start = (0, 0)
seen = set()
for yi, line in enumerate(grid):
    for xi, char in enumerate(line):
        if char == "#":
            seen.add((xi, yi))


def dfs(node):
    if node == start and len(seen) == (max_x + 1) * (max_y + 1):
        ans = 0
        char_to_cost = {
            ".": 0,
            "|": 2,
            "-": 3,
            "F": 5,
            "7": 7,
            "L": 11,
            "J": 13,
        }
        for yi, line in enumerate(grid):
            for xi, char in enumerate(line):
                if char not in char_to_cost:
                    continue
                ans += char_to_cost[char] * (1 + (yi) + (xi * 1000))
        print(ans)
        exit()

    if node in seen:
        return
    seen.add(node)
    curr_x, curr_y = node
    if grid[curr_y][curr_x] == ".":
        curr_possibilities = set(candidates_to_matching.keys())
        # right, left, down, up
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        for dx, dy in directions:
            px = curr_x + dx
            py = curr_y + dy
            out_of_bounds = px < 0 or px > max_x or py < 0 or py > max_y
            # right
            if (dx, dy) == (1, 0):
                if out_of_bounds:
                    curr_possibilities = curr_possibilities.difference(set("-"))
                    curr_possibilities = curr_possibilities.difference(set("F"))
                    curr_possibilities = curr_possibilities.difference(set("L"))
                    continue
                p_val = grid[py][px]
                if p_val in ["-", "7", "J"]:
                    curr_possibilities = curr_possibilities.difference(set("7"))
                    curr_possibilities = curr_possibilities.difference(set("J"))
                    curr_possibilities = curr_possibilities.difference(set("|"))
                if p_val in ["|", "F", "L", "#"]:
                    curr_possibilities = curr_possibilities.difference(set("-"))
                    curr_possibilities = curr_possibilities.difference(set("F"))
                    curr_possibilities = curr_possibilities.difference(set("L"))

            # left
            if (dx, dy) == (-1, 0):
                if out_of_bounds:
                    curr_possibilities = curr_possibilities.difference(set("-"))
                    curr_possibilities = curr_possibilities.difference(set("7"))
                    curr_possibilities = curr_possibilities.difference(set("J"))
                    continue
                p_val = grid[py][px]
                if p_val in ["-", "F", "L"]:
                    curr_possibilities = curr_possibilities.difference(set("F"))
                    curr_possibilities = curr_possibilities.difference(set("L"))
                    curr_possibilities = curr_possibilities.difference(set("|"))
                if p_val in ["|", "7", "J", "#"]:
                    curr_possibilities = curr_possibilities.difference(set("-"))
                    curr_possibilities = curr_possibilities.difference(set("7"))
                    curr_possibilities = curr_possibilities.difference(set("J"))

            # down
            if (dx, dy) == (0, 1):
                if out_of_bounds:
                    curr_possibilities = curr_possibilities.difference(set("|"))
                    curr_possibilities = curr_possibilities.difference(set("F"))
                    curr_possibilities = curr_possibilities.difference(set("7"))
                    continue
                p_val = grid[py][px]
                if p_val in ["|", "L", "J"]:
                    curr_possibilities = curr_possibilities.difference(set("L"))
                    curr_possibilities = curr_possibilities.difference(set("J"))
                    curr_possibilities = curr_possibilities.difference(set("-"))
                if p_val in ["-", "7", "F", "#"]:
                    curr_possibilities = curr_possibilities.difference(set("|"))
                    curr_possibilities = curr_possibilities.difference(set("7"))
                    curr_possibilities = curr_possibilities.difference(set("F"))
            # up
            if (dx, dy) == (0, -1):
                if out_of_bounds:
                    curr_possibilities = curr_possibilities.difference(set("|"))
                    curr_possibilities = curr_possibilities.difference(set("L"))
                    curr_possibilities = curr_possibilities.difference(set("J"))
                    continue
                p_val = grid[py][px]
                if p_val in ["|", "F", "7"]:
                    curr_possibilities = curr_possibilities.difference(set("-"))
                    curr_possibilities = curr_possibilities.difference(set("F"))
                    curr_possibilities = curr_possibilities.difference(set("7"))
                if p_val in ["-", "L", "J", "#"]:
                    curr_possibilities = curr_possibilities.difference(set("|"))
                    curr_possibilities = curr_possibilities.difference(set("L"))
                    curr_possibilities = curr_possibilities.difference(set("J"))
        for possibility in list(curr_possibilities):
            grid[curr_y][curr_x] = possibility
            if possibility == "|":
                dfs((curr_x, curr_y + 1))
                dfs((curr_x, curr_y - 1))
            elif possibility == "-":
                dfs((curr_x + 1, curr_y))
                dfs((curr_x - 1, curr_y))
            elif possibility == "J":
                dfs((curr_x - 1, curr_y))
                dfs((curr_x, curr_y - 1))
            elif possibility == "7":
                dfs((curr_x - 1, curr_y))
                dfs((curr_x, curr_y + 1))
            elif possibility == "F":
                dfs((curr_x + 1, curr_y))
                dfs((curr_x, curr_y + 1))
            elif possibility == "L":
                dfs((curr_x + 1, curr_y))
                dfs((curr_x, curr_y - 1))

            grid[curr_y][curr_x] = "."
    else:
        real_val = grid[curr_y][curr_x]
        if real_val == "|":
            dfs((curr_x, curr_y + 1))
            dfs((curr_x, curr_y - 1))
        elif real_val == "-":
            dfs((curr_x + 1, curr_y))
            dfs((curr_x - 1, curr_y))
        elif real_val == "J":
            dfs((curr_x - 1, curr_y))
            dfs((curr_x, curr_y - 1))
        elif real_val == "7":
            dfs((curr_x - 1, curr_y))
            dfs((curr_x, curr_y + 1))
        elif real_val == "F":
            dfs((curr_x + 1, curr_y))
            dfs((curr_x, curr_y + 1))
        elif real_val == "L":
            dfs((curr_x + 1, curr_y))
            dfs((curr_x, curr_y - 1))
    seen.remove(node)


dfs(start)
