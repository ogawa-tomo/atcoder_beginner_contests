N, M = map(int, input().split())

answer = 0
while M > 0:
    x = N % M
    M = x
    answer += 1
print(answer)
