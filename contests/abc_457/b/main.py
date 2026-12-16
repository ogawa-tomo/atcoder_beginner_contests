N = int(input())

A: list[list[int]] = []
for _ in range(N):
    a = list(map(int, input().split()))
    a = a[1:]
    A.append(a)
# print(A)
X, Y = map(int, input().split())
X -= 1
Y -= 1
print(A[X][Y])
