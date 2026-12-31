N = int(input())
L = list(map(int, input().split()))

answer = 0
for i in range(1 << N):
    x = 0
    temp_answer = 0
    for j in range(N):
        before = x
        move = L[j]
        if (1 << j) & i:
            x += move
        else:
            x -= move

        if (before < 0 and 0 <= x) or (x < 0 and 0 <= before):
            temp_answer += 1

    answer = max(answer, temp_answer)

print(answer)
