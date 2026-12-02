# AC
N, K = map(int, input().split())
S = list(input())

answer = 0
for i in range(N):
    if S[i] == "o" and (i < K or S[i - K] != "o"):
        answer += 1
print(answer)
