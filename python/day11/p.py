f = open("t.txt").readlines()
f = open("test.txt").readlines()

acc = 2026
for line in f:
    line = line.strip()
    split_line = line.split()
    if "if" in line:
        if ">" in line:
            if acc > int(split_line[-1]):
                exec(" ".join(split_line[0:5]))
        else:
            if acc < int(split_line[-1]):
                exec(" ".join(split_line[0:5]))
    else:
        exec(line)
print(acc)


# part 2
# 2026
# 2026 = X - 359
# X = 2026 + 359
# X = 4769 - Y if Y < 2385
# 2385 = 4769 - Y if Y < 2385
# Split 1: Y = -1 * (2385-4769) = 2384
# Split 2: 2385 = Z - 1 if acc < 2384

f = open("t.txt").readlines()
# f = open("test.txt").readlines()


lines = []


ans = 0
for line in f:
    line = line.strip()
    split_line = line.split()
    lines.append(line)

candidates = [469, 470, 471, 472]
for i, curr_val in enumerate(candidates):
    print("==============================")
    for line_idx, line in enumerate(lines):
        print(curr_val, line)
        split_line = line.split()
        if split_line[3] == "+":
            new_val = curr_val + int(split_line[4])
        else:
            new_val = int(split_line[2]) - curr_val
        if "if" in line:
            if ">" in line:
                if curr_val > int(split_line[-1]):
                    print(f"condition is true, moving from {curr_val} -> {new_val}")
                    curr_val = new_val
                else:
                    print(f"condition is false, keeping {curr_val}")
            if "<" in line:
                if curr_val < int(split_line[-1]):
                    print(f"condition is true, moving from {curr_val} -> {new_val}")
                    curr_val = new_val
                else:
                    print(f"condition is false, keeping {curr_val}")
        else:
            print(f"no condition, moving from {curr_val} -> {new_val}")
            curr_val = new_val
        print()

intervals = [(2026, 2026)]
for line in lines[::-1]:
    split_line = line.split()
    new_inters = []
    for interval in intervals:
        low, high = interval
        # backwards of known = acc + X => [known_low - X, known_high - X]
        if split_line[3] == "+":
            x = int(split_line[4])
            invert_low = low - x
            invert_high = high - x
        # backwards of known = X - acc => [X - known_high, X - known_low]
        else:
            x = int(split_line[2])
            invert_low = x - high
            invert_high = x - low
        if "if" in line:
            end_val = int(split_line[-1])
            if ">" in line:
                # take up until condition happens if any apply
                if low <= min(high, end_val):
                    new_inters.append((low, min(high, end_val)))
                # take up from conditional == true until max
                if max(invert_low, end_val + 1) <= invert_high:
                    new_inters.append((max(invert_low, end_val + 1), invert_high))
            if "<" in line:
                # take down from high until condition happens if any apply
                if high >= max(low, end_val):
                    new_inters.append((max(low, end_val), high))
                # take down from conditional == true until min
                if min(invert_high, end_val - 1) >= invert_low:
                    new_inters.append((invert_low, min(invert_high, end_val - 1)))
        else:
            new_inters.append((invert_low, invert_high))
    new_inters.sort()
    combined_inters = []
    for low, high in new_inters:
        if combined_inters and low <= combined_inters[-1][1] + 1:
            combined_inters[-1] = (
                combined_inters[-1][0],
                max(combined_inters[-1][1], high),
            )
        else:
            combined_inters.append((low, high))
    intervals = combined_inters

print(sum(high - low + 1 for low, high in intervals))
# print(intervals)
exit()

# works on example, OOOOOOMs on input :(
from functools import cache


@cache
def dfs(i, curr_val):
    if i < 0:
        return [curr_val]

    line = lines[i]
    split_line = line.split()
    rtn = []
    if split_line[3] == "+":
        new_val = curr_val - int(split_line[4])
    else:
        new_val = int(split_line[2]) - curr_val
    if "if" in line:
        if ">" in line:
            if curr_val <= int(split_line[-1]):
                rtn += dfs(i - 1, curr_val)
            if new_val > int(split_line[-1]):
                rtn += dfs(i - 1, new_val)
        else:
            if curr_val >= int(split_line[-1]):
                rtn += dfs(i - 1, curr_val)
            if new_val < int(split_line[-1]):
                rtn += dfs(i - 1, new_val)
    else:
        return dfs(i - 1, new_val)
    return rtn


ans = dfs(len(lines) - 1, 2026)
print(len(ans), ans)
