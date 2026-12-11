f = open("t.txt").readlines()
# f = open("test.txt").readlines()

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
