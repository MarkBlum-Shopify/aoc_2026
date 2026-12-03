f = open("t.txt").readlines()
# f = open("test.txt").readlines()


g = {}

max_x = 0
max_y = 0
for y, line in enumerate(f):
    max_y = max(max_y, y)
    for x, char in enumerate(line.strip()):
        max_x = max(max_x, x)
        if char == "#":
            g[(x, y)] = char

seen = set()
ans = 0

for (point_x, point_y), val in g.items():
    for xi in range(point_x + 1, max_x + 1):
        if (xi, point_y) in g:
            candidate_dist = xi - point_x
            py = point_y + candidate_dist
            points = (point_x, point_y, xi, py)
            if (point_x, py) in g and (xi, py) in g and points not in seen:
                ans += 1
                seen.add(points)


print(ans)


### pt 2


f = open("t.txt").readlines()
# f = open("test.txt").readlines()


g = {}

max_x = 0
max_y = 0
for y, line in enumerate(f):
    max_y = max(max_y, y)
    for x, char in enumerate(line.strip()):
        max_x = max(max_x, x)
        if char == "#":
            g[(x, y)] = char

seen = set()
ans = 0

from functools import cache

xs = sorted([x for x, _ in g.items()])
ys = sorted([y for _, y in g.items()])


@cache
def dist(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])


print(len(g))
i = 0
points_by_x = sorted(list(g.keys()), key=lambda x: x[0])
points_by_y = sorted(list(g.keys()), key=lambda x: x[1])
for xi, (x1, y1) in enumerate(points_by_x):
    i += 1
    if i % 10 == 0:
        print("next 10")
        print(i, len(g))
    p1 = (x1, y1)
    for x2i in range(xi, len(points_by_x)):
        p2 = points_by_x[x2i]
        x2 = p2[0]
        y2 = p2[1]

        # for (x2, y2), val in g.items():
        # p2 = (x2, y2)
        # print(p1, p2)
        d = dist(p1, p2)
        for x3i in range(xi, len(points_by_x)):
            p3 = points_by_x[x3i]
            x3 = p3[0]
            y3 = p3[1]
            # for (x3, y3), val in g.items():
            # p3 = (x3, y3)
            if y3 < y2 or x3 <= x1:
                continue
            if dist(p2, p3) != d:
                continue

            for x4i in range(xi, len(points_by_x)):
                p4 = points_by_x[x4i]
                x4 = p4[0]
                y4 = p4[1]
                # for (x4, y4), val in g.items():
                if y4 < y1 or x4 < x1 or x4 > x3:
                    continue
                if dist(p3, p4) != d:
                    continue
                ps = tuple(sorted((p1, p2, p3, p4)))
                if ps in seen:
                    continue
                if dist(p1, p2) == dist(p2, p3) == dist(p3, p4) == dist(p1, p4) and (
                    dist(p1, p3) == dist(p2, p4)
                ):
                    # print(p1, p2, p3, p4)
                    # print(ps)
                    # for lin in range(max_y + 1):
                    #     print(
                    #         "".join(
                    #             "#" if (q, lin) in ps else "." for q in range(max_x + 1)
                    #         )
                    #     )
                    ans += 1
                    seen.add(ps)
print(ans)


# for (x1, y1), val in g.items():
#     p1 = (x1, y1)
#     points = set()
#     points.add(p1)
#     for (x2, y2), val in g.items():
#         # if x2 < x1:
#         #     continue
#         p2 = (x2, y2)
#         if p2 in points:
#             continue
#         points.add(p2)
#         d = dist(p1, p2)
#         for (x3, y3), val in g.items():
#             if y3 < y1:
#                 continue
#             p3 = (x3, y3)
#             if p3 in points:
#                 continue
#             points.add(p3)
#             for (x4, y4), val in g.items():
#                 if x4 < x2:
#                     continue
#                 p4 = (x4, y4)
#                 if p4 in points:
#                     continue
#                 points.add(p4)
#
#                 ps = tuple(sorted((p1, p2, p3, p4)))
#
#                 if ps in seen:
#                     continue
#
#                 if (
#                     dist(ps[0], ps[1])
#                     == dist(ps[0], ps[2])
#                     == dist(ps[1], ps[3])
#                     == dist(ps[2], ps[3])
#                     and dist(ps[1], ps[3]) == dist(ps[2], ps[3])
#                     and dist(ps[0], ps[1]) == dist(ps[2], ps[3])
#                     and dist(ps[0], ps[3]) == dist(ps[1], ps[2])
#                 ):
#                     # print(ps)
#                     # for lin in range(max_y + 1):
#                     #     print(
#                     #         "".join(
#                     #             "#" if (q, lin) in ps else "." for q in range(max_x + 1)
#                     #         )
#                     #     )
#                     ans += 1
#                 seen.add(ps)
#                 # if (
#                 #     dist(p1, p2)
#                 #     == dist(p1, p3)
#                 #     == dist(p1, p3)
#                 #     == dist(p2, p4)
#                 #     == dist(p3, p4)
#                 #     and dist(p2, p4) == dist(p3, p4)
#                 #     and dist(p1, p2) == dist(p3, p4)
#                 #     and dist(p1, p4) == dist(p2, p3)
#                 # ):
#                 #     print(p1, p2, p3, p4)
#                 #     for lin in range(max_y + 1):
#                 #         print(
#                 #             "".join(
#                 #                 "#" if (q, lin) in ps else "." for q in range(max_x + 1)
#                 #             )
#                 #         )
#                 #     ans += 1
#                 #     seen.add(ps)
#                 points.remove(p4)
#             points.remove(p3)
#         points.remove(p2)
#
#
# print(ans)
