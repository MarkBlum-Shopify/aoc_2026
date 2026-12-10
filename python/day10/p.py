from collections import defaultdict, deque
import heapq

f = open("t.txt").readlines()
# f = open("test.txt").readlines()


grids = []
starts = []
idx = 0
g = defaultdict(str)

yi = 0
sub_idx_start = 0
for line in f:
    line = line.strip()
    if line == "":
        grids.append(g)
        g = defaultdict(str)
        yi = 0
        idx += 1
        continue
    for xi, char in enumerate(line):
        if char == "@":
            starts.append((idx, sub_idx_start, 0, xi, yi))
            sub_idx_start += 1
        g[(xi, yi)] = char
    yi += 1

grids.append(g)

q = deque(starts)
directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
seen = set()
ans = 1
found_idxs = set()
grid_shortests = defaultdict(list)
for curr_grid, sub_idx_start, curr_steps, curr_x, curr_y in starts:
    seen.add((curr_grid, curr_x, curr_y))

# for part 2
sub_idx_S_points = dict()

while q:
    curr_grid, sub_idx_start, curr_steps, curr_x, curr_y = q.popleft()
    if (curr_grid, sub_idx_start) in found_idxs:
        continue

    for dx, dy in directions:
        px = dx + curr_x
        py = dy + curr_y
        if (curr_grid, px, py) in seen:
            continue
        if grids[curr_grid][(px, py)] == "#":
            continue
        if grids[curr_grid][(px, py)] == "S":
            sub_idx_S_points[(curr_grid, sub_idx_start)] = (px, py)
            found_idxs.add((curr_grid, sub_idx_start))
            grid_shortests[curr_grid].append(curr_steps + 1)
            break
        q.append((curr_grid, sub_idx_start, curr_steps + 1, px, py))
        seen.add((curr_grid, px, py))
for k, v in grid_shortests.items():
    ans *= sum(v)
print(ans)

# part 2, really slowww but works!

grids = []
starts = []
idx = 0
g = defaultdict(str)

yi = 0
sub_idx_start = 0
for line in f:
    line = line.strip()
    if line == "":
        grids.append(g)
        g = defaultdict(str)
        yi = 0
        idx += 1
        continue
    for xi, char in enumerate(line):
        if char == "@":
            starts.append((idx, sub_idx_start, 0, xi, yi))
            sub_idx_start += 1
        g[(xi, yi)] = char
    yi += 1

grids.append(g)
combined_starts = []
s = defaultdict(list)
for idx, sub_idx_start, steps, xi, yi in starts:
    s[idx].append((sub_idx_start, xi, yi))


def manhat(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])


seen = set()
# need to generate A* heuristic for distance to S's
for k, v in s.items():
    # grid_idx, heuristic, steps, curr_points_with_idx
    manhats = [manhat(sub_idx_S_points[(k, p[0])], (p[1], p[2])) for p in v]
    combined_starts.append((k, max(manhats), 0, tuple(v)))
    seen.add(tuple(v))

q = combined_starts
heapq.heapify(q)
directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
ans = 1
found_idxs = set()
while q:
    curr_grid, curr_heuristic, curr_steps, curr_points = heapq.heappop(q)
    if curr_grid in found_idxs:
        continue
    if all(grids[curr_grid][(x, y)] == "S" for _, x, y in curr_points):
        print(curr_grid, curr_steps)
        ans *= curr_steps
        found_idxs.add(curr_grid)
        continue

    for dx, dy in directions:
        new_points = []
        for curr_point in curr_points:
            curr_x = curr_point[1]
            curr_y = curr_point[2]
            px = dx + curr_x
            py = dy + curr_y
            if grids[curr_grid][(px, py)] == "#":
                new_points.append((curr_point[0], curr_x, curr_y))
            else:
                new_points.append((curr_point[0], px, py))
        new_points = tuple(new_points)
        if new_points in seen:
            continue
        seen.add(new_points)
        manhats = [
            manhat(sub_idx_S_points[(curr_grid, p[0])], (p[1], p[2]))
            for p in new_points
        ]
        heapq.heappush(
            q, (curr_grid, curr_steps + 1 + max(manhats), curr_steps + 1, new_points)
        )

print(ans)
