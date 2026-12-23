S = input()
N = len(S)
MOD = 998244353

left = 0
answer = 0
while left < N:
    right = left

    while right < N - 1 and S[right + 1] != S[right]:
        right += 1

    length = right - left + 1

    answer += length * (length + 1) // 2
    answer %= MOD

    left = right + 1

print(answer)
