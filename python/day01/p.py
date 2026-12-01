from collections import Counter

f = open("t.txt").readlines()

numbers = [int(line.strip()) for line in f if line]

c = Counter(numbers)
ans = 1
for i, x in c.most_common(3):
    ans *= i
print(ans)


### pt 2
f = open("t.txt").readlines()

numbers = [int(line.strip()) for line in f if line]


c = Counter(numbers)
freqs = [(k, v) for k, v in c.items()]

freqs.sort(key=lambda x: x[1])

print(freqs[0][0] * freqs[1][0] * freqs[2][0])
