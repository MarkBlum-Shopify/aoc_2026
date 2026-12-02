f = open("t.txt").readlines()[0].strip()

seq = list("roygbv" * 2)

map_to_dist = {}
for i in range(6):
    for j in range(6):
        map_to_dist[(seq[i], seq[j])] = seq[i + 1 :].index(seq[j]) + 1


prev = "r"
ans = 0

for char in f:
    ans += map_to_dist[(prev, char)]
    prev = char
print(ans)


## pt 2
from collections import Counter


# "r, v, b, g, y, o

order = list("rvbgyo")

c = Counter(f)

new = ""
for char in order:
    new += char * c[char]
prev = "r"
ans = 0

for char in new:
    ans += map_to_dist[(prev, char)]
    prev = char
print(ans)
