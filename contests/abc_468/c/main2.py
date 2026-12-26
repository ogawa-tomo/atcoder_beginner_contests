from itertools import permutations

N = int(input())
P = list(map(int, input().split()))
Q = list(map(int, input().split()))

answer = 0
for pattern in permutations(range(1, N + 1)):
    if P < list(pattern) < Q:
        answer += 1

print(answer)
