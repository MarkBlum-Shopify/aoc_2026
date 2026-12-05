f = open("t.txt").readlines()[0]
# f = open("test.txt").readlines()[0]


moves = [l.strip() for l in f.split()]


from collections import defaultdict

nums_to_moves = defaultdict(list)
nums_to_moves[0].append([])


from itertools import product


# 10923 too low?
for perm in product(moves, repeat=3):
    start = "0"
    for btn in perm:
        if not start:
            start = "0"
        if btn == "[7]":
            start += "7"
        elif btn == "[9]":
            start += "9"
        elif btn == "[*5]":
            start = str(int(start) * 5)
        elif btn == "[1->9]":
            tmp = ""
            for char in start:
                if char == "1":
                    tmp += "9"
                else:
                    tmp += char
            start = tmp
        elif btn == "[bksp]":
            start = start[0:-1]
        elif btn == "[*9]":
            start = str(int(start) * 9)
        elif btn == "[oct]":
            start = str(oct(int(start)))[2:]
        elif btn == "[/3]":
            start = str(int(start) // 3)
        elif btn == "[/2]":
            start = str(int(start) // 2)
        elif btn == "[0->4]":
            tmp = ""
            for char in start:
                if char == "0":
                    tmp += "4"
                else:
                    tmp += char
            start = tmp
        else:
            print("impossible")
    if not start:
        start = "0"
    nums_to_moves[int(start)].append(perm)

print(sum(nums_to_moves.keys()))


nums_to_moves = defaultdict(list)
nums_to_moves[0].append([])


from itertools import product

from collections import deque


# 10923 too low?
def play(start, btn):
    # if not start:
    #     start = "0"
    if btn == "[7]":
        if len(start) != 4:
            start += "7"
    elif btn == "[9]":
        if len(start) != 4:
            start += "9"
    elif btn == "[*5]":
        tmp = str(int(start) * 5)
        if int(tmp) < 10_000:
            start = str(int(start) * 5)

    elif btn == "[1->9]":
        tmp = ""
        for char in start:
            if char == "1":
                tmp += "9"
            else:
                tmp += char
        start = tmp
    elif btn == "[bksp]":
        start = start[0:-1]
    elif btn == "[*9]":
        tmp = str(int(start) * 9)
        if int(tmp) < 10_000:
            start = str(int(start) * 9)
    elif btn == "[oct]":
        tmp = str(oct(int(start)))[2:]
        if int(tmp) < 10_000:
            start = str(oct(int(start)))[2:]
    elif btn == "[/3]":
        start = str(int(start) // 3)
    elif btn == "[/2]":
        start = str(int(start) // 2)
    elif btn == "[0->4]":
        tmp = ""
        for char in start:
            if char == "0":
                tmp += "4"
            else:
                tmp += char
        start = tmp
    else:
        print("impossible")
    if not start:
        start = "0"
    return start


q = deque([("0")])
seen = set()
seen.add(0)
while q:
    # print(q)
    curr_num = q.popleft()
    for move in moves:
        next_num = play(curr_num, move)
        if int(next_num) not in seen:
            seen.add(int(next_num))
            q.append(next_num)

print(sum(seen))
