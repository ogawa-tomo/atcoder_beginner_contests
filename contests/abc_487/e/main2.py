# やりかけ
A, B, K = map(int, input().split())
MOD = 998244353

n = 0
for i in range(1, 10):
    n = A * i
    if n % B != 0:
        print(n)
