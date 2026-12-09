def GCD(A: int, B: int):
    while A > 0 and B > 0:
        if A > B:
            A = A % B
        else:
            B = B % A

    if A == 0:
        return B
    else:
        return A


T = int(input())
MOD = 998244353

for _ in range(T):
    N, M = map(int, input().split())

    answer = 0
    for d in range(1, len(str(N)) + 1):
        L = 10 ** (d - 1)
        R = min(10**d, N + 1)
        if L >= R:
            break
        g = GCD(10**d - 1, M)
        answer += (N // (M // g)) * (R - L)
        answer %= MOD

    print(answer)
