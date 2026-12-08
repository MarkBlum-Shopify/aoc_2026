f = open("t.txt").readlines()
# f = open("test.txt").readlines()

seed = f[0].split()[-1]
password_start = int(f[1].split()[-1])
password_len = int(f[2].split()[-1])


n = 1
while len(seed) < (password_start + password_len):
    seed = seed + seed[n - 1 : n - 1 + n][::-1]
    n += 1


print(seed[password_start - 1 : password_start + password_len - 1])


# part 2


seed = f[0].split()[-1]
password_start = int(f[1].split()[-1]) + 100_000_000_000_000
password_len = int(f[2].split()[-1])

from math import sqrt, floor

# can I store an "offset" and trim my string?
# ^ nope, hand and paper worked out the below:
# Added string at N = [N-1: 2N - 2] < math notation
# L(N) = N + N(N-1)/2
# Which N an idx lives in: IDX = len(S) + (N^2 - N)/2 cuz L(N) tell us length so find closest
# Reduce down to what that idx spot came from via [N-1: 2N - 2] until we hit seed idx


def solve_idx(idx):
    while idx > len(seed) - 1:
        N = int(floor((1 + sqrt(1 - 4 * (2 * len(seed) - 2 * idx))) / 2))
        L = int(len(seed) + (N * (N - 1)) / 2)
        offset_from_N = idx - L
        idx = (2 * N - 2) - offset_from_N

    return seed[idx]


ans = ""
print(solve_idx(15))
print(solve_idx(16))
print(solve_idx(17))
print(solve_idx(18))
print(solve_idx(19))
for idx in range(password_start - 1, password_start + password_len - 1):
    ans += str(solve_idx(idx))
print(ans)


# n = 1
# offset = 0
# while len(seed) + offset < (password_start + password_len):
#     # print(n, offset, len(seed), seed)
#     seed = seed + seed[:n][::-1]
#     seed = seed[1:]
#     offset += 1
#     n += 1
#
#
# print(seed, password_start, offset)
# print(seed[password_start - 1 - offset : password_start + password_len - 1 - offset])
