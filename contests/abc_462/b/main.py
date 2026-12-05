from collections import defaultdict


N = int(input())

answers: defaultdict[int, list[int]] = defaultdict(list)
for i in range(N):
    A_ = list(map(int, input().split()))
    K = A_[0]
    A = A_[1:]
    for a in A:
        answers[a].append(i + 1)

for i in range(1, N + 1):
    answer = answers[i]
    print(len(answer), *answer)
