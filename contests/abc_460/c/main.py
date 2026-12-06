N, M = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

A.sort()
B.sort()

n = 0
m = 0
answer = 0
while n < N and m < M:
    a = A[n]
    b = B[m]
    if b <= a * 2:
        answer += 1
    else:
        while n < N - 1:
            n += 1
            a = A[n]
            if b <= a * 2:
                answer += 1
                break
    m += 1
    n += 1
print(answer)
