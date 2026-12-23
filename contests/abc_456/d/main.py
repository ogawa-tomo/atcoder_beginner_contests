from collections import defaultdict


S = input()
N = len(S)
MOD = 998244353

# d[s]: sで終わり、隣り合わない部分列の数
d: defaultdict[str, int] = defaultdict(int)
answer = 0
for i in range(N):
    s = S[i]

    # これまでの隣り合わない部分列のうち、sで終わらないものと、sだけの文字列
    a = answer - d[s] + 1
    answer += a
    answer %= MOD
    d[s] += a
    d[s] %= MOD

print(answer)
