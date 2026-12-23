from itertools import permutations

A1 = list(map(int, input().split()))
A2 = list(map(int, input().split()))
A3 = list(map(int, input().split()))

answer = 0
for perm in permutations([4, 5, 6]):
    # print(perm)
    answer += (
        (A1.count(perm[0]) / 6) * (A2.count(perm[1]) / 6) * (A3.count(perm[2]) / 6)
    )

print(answer)
