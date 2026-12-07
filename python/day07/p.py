from collections import defaultdict, deque
import z3

f = open("t.txt").readlines()
# f = open("test.txt").readlines()


adj = defaultdict(list)
both_adj = defaultdict(list)
i_degree = defaultdict(int)

g = defaultdict(list)
node_to_op = defaultdict(tuple)
special_g = defaultdict(list)
s = z3.Solver()

for line in f:
    line = line.strip()
    if "at" in line:
        split_up = line.split()
        node = split_up[0]
        x, y = (int(z) for z in split_up[-1].split(","))
        # # is special, means already known
        adj[node].append(("equals", x, y))
        special_g[node].append((0, f"({x} + {y}j)"))
        i_degree[node] = 0
        s.add(x == z3.Real(f"{node}_x"), y == z3.Real(f"{node}_y"))
        # node_to_op[node] = (
        #     "known",
        #     x,
        #     y,
        # )
    if "from" in line:
        split_up = line.split()
        node = split_up[0]
        connected_to = split_up[-1]
        x, y = (int(z) for z in split_up[2].split(","))
        adj[node].append(("connected", connected_to, x, y))
        both_adj[node].append(connected_to)
        both_adj[connected_to].append(node)
        g[node].append(connected_to)
        g[connected_to].append(node)
        adj[connected_to].append(("connected", node, -x, -y))
        special_g[node].append(
            (1, connected_to, f"({x} + {y}j)")
        )  # + {connected_to})"))
        special_g[connected_to].append((1, node, f"(-{x} + -{y}j"))  # + {node})"))
        i_degree[node] = 1
        s.add(
            z3.Real(f"{connected_to}_x") + x == z3.Real(f"{node}_x"),
            z3.Real(f"{connected_to}_y") + y == z3.Real(f"{node}_y"),
        )
        # node_to_op[node] = "connected"
    if "between" in line:
        split_up = line.split()
        node = split_up[0]
        first_node = split_up[3]
        second_node = split_up[-1]
        adj[node].append(("between", first_node, second_node))
        both_adj[first_node].append(node)
        both_adj[second_node].append(node)
        both_adj[node].append(first_node)
        both_adj[node].append(second_node)
        # adj[node].append(first_node)
        g[node].append(first_node)
        g[node].append(second_node)
        special_g[node].append(
            (3, first_node, second_node, f"(({first_node} + {second_node})//2))")
        )
        special_g[first_node].append(
            (2, node, second_node, f"(2*{node} - {second_node})")
        )
        special_g[second_node].append(
            (2, node, first_node, f"(2*{node} - {first_node})")
        )
        i_degree[node] = 2
        s.add(
            z3.Real(f"{first_node}_x") + z3.Real(f"{second_node}_x")
            == 2 * z3.Real(f"{node}_x"),
            z3.Real(f"{first_node}_y") + z3.Real(f"{second_node}_y")
            == 2 * z3.Real(f"{node}_y"),
        )
        # adj[node].append(second_node)
print(s.check())
m = s.model()
print(m[z3.Real("X_x")])
print(m[z3.Real("X_y")])


exit()


def dfs(node):
    if not node:
        return

    for nei in adj[node]:
        val = nei[0]
        if val[0] == "between":
            t = dfs(val[1])
            t2 = dfs(val[2])

            return (int((t[0] + t2[0]) // 2), int((t[1] + t2[1]) // 2))
        if val[0] == "connected":
            t = dfs(val[1])
            return (t[0] + val[2], t[1] + val[3])
        if val[0] == "equals":
            return (val[1], val[2])


print(dfs("SHOVEL"))
seen = set()


from functools import cache


def dfs2(node):
    if node in seen:
        return False
    seen.add(node)
    for nei in special_g[node]:
        # if nei in seen:
        #     continue
        if nei[0] == 0:
            return nei[1]
        if nei[0] == 1:
            # seen.add(nei[1])
            t = dfs2(nei[1])
            # seen.remove(nei[1])
            if t != False:
                # print(t, nei[2])
                return f"{t} + {nei[2]}"
        if nei[0] == 2:
            # seen.add(nei[1])
            a = dfs2(nei[1])
            # seen.remove(nei[1])
            # seen.add(nei[2])
            b = dfs2(nei[2])
            # seen.remove(nei[2])
            if a and b:
                return f"(2*({a}) - {b}"
        if nei[0] == 3:
            # seen.add(nei[1])
            a = dfs2(nei[1])
            # seen.remove(nei[1])
            # seen.add(nei[2])
            b = dfs2(nei[2])
            # seen.remove(nei[2])
            if a and b:
                return f"(({a} + {b})/2)"
    seen.remove(node)
    return False


print("ans below")
t = dfs2("X")
print(t)
print(eval(t))
exit()


## part 2 topo sort till we find X
in_degrees = dict()
for k, v in adj.items():
    if v[0][0] == "between":
        in_degrees[k] = 2
    if v[0][0] == "connected":
        in_degrees[k] = 1
    if v[0][0] == "equals":
        in_degrees[k] = 0

starts = [(k, adj[k][0][1], adj[k][0][2]) for k, v in i_degree.items() if v == 0]

from collections import deque

q = deque(starts)


while q:
    curr_node, curr_x, curr_y = q.popleft()
    print(curr_node, both_adj[curr_node])
    if curr_node == "X":
        print(curr_x, curr_y)
    for nei in g[curr_node]:
        i_degree[nei] -= 1
        # if i_degree[nei] == 0:
        #     q.append((nei, curr_x, curr_y))
        # if nei not in adj:
        #     adj[nei] = [("equals", curr_x, curr_y)]
        #     continue
        t = adj[nei][0]
        if t[0] == "connected":
            print(curr_node, nei, adj[nei])
            adj[nei] = [("equals", curr_x + t[2], curr_y + t[3])]
            q.append((nei, curr_x + t[2], curr_y + t[3]))
        if t[0] == "between":
            if t[1] == curr_node:
                adj[nei] = [("connected", t[2], curr_x, curr_y)]
            if t[2] == curr_node:
                adj[nei] = [("connected", t[1], curr_x, curr_y)]
