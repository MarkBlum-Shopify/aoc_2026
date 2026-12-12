from collections import defaultdict, deque

f = open("t.txt").readlines()
# f = open("test.txt").readlines()

# looking at input a lot of "ins" are dead ends.
# Go through each grid and find which 4 inputs dont dead end
# Also find which grids can reach the right column (final candidate)
# Find which grids can start at left column (start candidate)
# All grids are 19x19 (18x18 0-idx)
# All grids are entered at (9, 0), (0, 9), (18, 9), (9, 18)
# Find all pairs that dont lead to dead ends
# e.g. gC cant happen because g exiting right can only exit there's no path to enter g elsewhere and escape right and then
#   C's left receiving point is a dead end
#
# I wonder if all grids only have ONE path in -> out that works, let me test that
# not true :( some only have one but some have more

rooms = dict()

curr_room = None
recursive = []
mundane = []
filling_recursive = 0
for line in f:
    line = line.strip()
    if "Room" in line:
        if curr_room:
            rooms[curr_room] = (recursive, mundane)
        curr_room = line.split()[-1][1]
        recursive = []
        mundane = []
        filling_recursive = 0
        continue
    if not line:
        filling_recursive = (filling_recursive + 1) % 2
        continue
    if filling_recursive:
        sub_l = []
        for char in line:
            sub_l.append(char)
        recursive.append(sub_l)
    else:
        sub_l = []
        for char in line:
            sub_l.append(char)
        mundane.append(sub_l)
if curr_room:
    rooms[curr_room] = (recursive, mundane)


n = len(mundane[0]) // 2
targets = [(n, 0), (0, n), (2 * n, n), (n, 2 * n)]
directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

valid_rooms_dists = defaultdict(lambda: defaultdict(dict))
coord_to_dir_enter = {
    # enter from left is moving from right
    (0, n): (1, 0),
    # enter from top is moving down
    (n, 0): (0, 1),
    # enter from bottom is moving up
    (n, 2 * n): (0, -1),
    # enter from right is moving left
    (2 * n, n): (-1, 0),
}
coord_to_dir_exit = {
    # exit from left is moving from left
    (0, n): (-1, 0),
    # exit from top is moving up
    (n, 0): (0, -1),
    # exit from bottom is moving down
    (n, 2 * n): (0, 1),
    # exit from right is moving right
    (2 * n, n): (1, 0),
}
t = defaultdict(list)
for room, (_, mundane) in rooms.items():
    print(f"checking room: {room}")
    for start in targets:
        seen = set()
        sub_targets = set()
        for target in targets:
            if target != start:
                sub_targets.add(target)

        q = deque([(0, start)])
        seen.add(start)
        while q:
            curr_dist, (curr_x, curr_y) = q.popleft()

            for dx, dy in directions:
                px = curr_x + dx
                py = curr_y + dy
                if 0 <= px <= len(mundane[0]) - 1 and 0 <= py <= len(mundane[0]) - 1:
                    if mundane[py][px] != "#":
                        if (px, py) not in seen:
                            if (px, py) in sub_targets:
                                valid_rooms_dists[room][coord_to_dir_enter[start]][
                                    coord_to_dir_exit[(px, py)]
                                ] = curr_dist + 1
                                t[(room, tuple(sorted([start, (px, py)])))].append(
                                    curr_dist + 1
                                )
                                print(
                                    f"{start}, found {(px, py)}, dist: {curr_dist + 1}"
                                )
                            seen.add((px, py))
                            q.append((curr_dist + 1, (px, py)))

import heapq


def next_lvl_dists():
    global valid_rooms_dists
    new_valid_rooms_dists = defaultdict(lambda: defaultdict(dict))

    # for every room slowly build up from start -> end the shortest paths from the next recursive block and those exits
    for room, (recursive, mundane) in rooms.items():
        for start in targets:
            enter = coord_to_dir_enter[start]
            curr_x, curr_y = start
            h = [(0, curr_x, curr_y, enter)]
            seen = {(curr_x, curr_y, enter): 0}
            while h:
                curr_dist, cx, cy, curr_enter = heapq.heappop(h)
                if seen[(cx, cy, curr_enter)] < curr_dist:
                    continue
                rec_room = recursive[cy][cx]
                for exit_dir, rec_dist in valid_rooms_dists[rec_room][
                    curr_enter
                ].items():
                    if (cx, cy) in coord_to_dir_exit and coord_to_dir_exit[
                        (cx, cy)
                    ] == exit_dir:
                        tmp = curr_dist + rec_dist
                        if (
                            exit_dir not in new_valid_rooms_dists[room][enter]
                            or tmp < new_valid_rooms_dists[room][enter][exit_dir]
                        ):
                            new_valid_rooms_dists[room][enter][exit_dir] = tmp

                    dx, dy = exit_dir
                    px = cx + dx
                    py = cy + dy
                    if 0 <= px <= 2 * n and 0 <= py <= 2 * n:
                        new_dist = curr_dist + rec_dist + 1
                        if (px, py, exit_dir) not in seen:
                            seen[(px, py, exit_dir)] = new_dist
                            heapq.heappush(h, (new_dist, px, py, exit_dir))
    valid_rooms_dists = new_valid_rooms_dists


for _ in range(9):
    next_lvl_dists()

# final coming in from left (moving right) exiting right
print(valid_rooms_dists["T"][(1, 0)][(1, 0)])


# c = 0
# s = 0
# for k, v in t.items():
#     for d in v:
#         c += 1
#         s += d
# print(t.values())
# print(s / c)
# final resursive is 18**8 across, yolo tried that * 30 (eyeballed the avg dist to be 30) and was too low # 509506891230 526490454271 too low as well (*31)

#
# too big to generate the full recursieve map
# curr_map = [["T"]]
# for _ in range(8):
#     new_map = []
#     for row in curr_map:
#         for sub_y in range(19):
#             new_row = []
#             for room_name in row:
#                 new_row.extend(rooms[room_name][0][sub_y])
#             new_map.append(new_row)
#     curr_map = new_map
#
#
# print(len(curr_map))
# print(room, mundane)
