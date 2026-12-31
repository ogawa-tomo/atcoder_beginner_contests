T, X = map(int, input().split())
A = list(map(int, input().split()))

temp = A[0]
print(0, temp)
for t in range(1, T + 1):
    a = A[t]
    if abs(temp - a) >= X:
        temp = a
        print(t, temp)
