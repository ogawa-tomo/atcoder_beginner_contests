N, M = map(int, input().split())
A_ = list(map(int, input().split()))
A = set(A_)
for _ in range(M):
    x, y = map(int, input().split())
    A.remove(x)
    A.add(y)

answer = list(A)
answer.sort()
print(*answer)
