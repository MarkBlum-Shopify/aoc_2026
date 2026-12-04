f = open("t.txt").readlines()
ans = 0
for line in f:
    line = line.strip()
    idx = 0
    curr = line[idx]
    size = 1
    while True:
        win = True
        rows = [line[0 + i : size + i] for i in range(0, len(line), size)]
        for idx in range(len(rows[0])):
            all_column = set()
            for row in rows:
                # print(line, row, idx)
                if idx >= len(row) or row[idx] == "?":
                    continue
                all_column.add(row[idx])
            if len(all_column) > 1:
                win = False
                break
        if win:
            ans += size
            break
        size += 1
print(ans)

## pt 2

ans = 0
m = 0
line = "".join(line.strip() for line in f)

idx = 0
curr = line[idx]
size = 1
while True:
    win = True
    rows = [line[0 + i : size + i] for i in range(0, len(line), size)]
    for idx in range(len(rows[0])):
        all_column = set()
        for row in rows:
            # print(line, row, idx)
            if idx >= len(row) or row[idx] == "?":
                continue
            all_column.add(row[idx])
        if len(all_column) > 1:
            win = False
            break
    if win:
        ans += size
        break
    size += 1

print(ans)
