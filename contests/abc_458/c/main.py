S = input()
N = len(S)

answer = 0
for i in range(N):
    s = S[i]
    if s == "C":
        answer += 1
        answer += min(i, N - i - 1)

print(answer)
