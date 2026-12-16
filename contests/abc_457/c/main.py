N, K = map(int, input().split())
A: list[list[int]] = []
L: list[int] = []
for _ in range(N):
    a = list(map(int, input().split()))
    A.append(a[1:])
    L.append(a[0])
C = list(map(int, input().split()))
# print(L)
# print(C)

K -= 1

index = 0
i = 0
for i in range(N):
    if index <= K < index + C[i] * L[i]:
        break
    index += C[i] * L[i]

print(A[i][(K - index) % L[i]])
