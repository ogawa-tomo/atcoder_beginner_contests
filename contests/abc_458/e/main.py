# modを法として階乗、割り算、combinationを計算
# ただしmodは素数
# あらかじめすべての階乗を計算しておくので、繰り返し計算するときに使う
class FactorialMod:
    def __init__(self, mod: int, fact_max: int) -> None:
        self.mod = mod
        # factorials[n]: nの階乗
        self.factorials: list[int] = [1]
        tmp = 1
        for i in range(1, fact_max):
            tmp *= i
            tmp %= self.mod
            self.factorials.append(tmp)

    def fact(self, n: int):
        return self.factorials[n]

    def divide(self, a: int, b: int):
        if b % self.mod == 0:
            raise
        return a * pow(b, self.mod - 2, self.mod) % self.mod

    # modを法としたnCr（ただしmodは素数）
    def comb(self, n: int, r: int):
        if r < 0 or n < r:
            return 0

        # nの階乗
        n_fact = self.factorials[n]

        # rの階乗
        r_fact = self.factorials[r]
        # n-rの階乗
        n_r_fact = self.factorials[n - r]

        return self.divide(n_fact, r_fact * n_r_fact % self.mod)


X1, X2, X3 = map(int, input().split())
MOD = 998244353

# 同じ階乗を何度も計算するので、あらかじめ用意しておき、それを利用してcombinationを計算する（でないとTLE）
f = FactorialMod(MOD, 2 * 10**6)

# 2を仕切りだと思うと、X2+1箇所に分けられる
# そのうちk箇所に1が入っている
answer = 0
for k in range(1, X2 + 2):
    # X2+1箇所からk箇所を選ぶ選び方
    p1 = f.comb(X2 + 1, k)

    # X1個の1をk箇所に区切る
    # X1-1箇所の区切りからk-1箇所を選ぶ選び方
    p2 = f.comb(X1 - 1, k - 1)

    # 残りX2+1-k箇所にX3個の3が入っている（入っていない箇所があってもいい）
    # 一般に、n箇所にm個のものを入れる（入っていない箇所があってもいい）
    # n+m-1個の並びからn-1個を選び、選んだところを境界とすれば、m個のものがn箇所に仕切られる（入っていない箇所もありうる）
    # したがって、X2+X3-k個の並びからX2-k個を選ぶ選び方
    p3 = f.comb(X2 + X3 - k, X2 - k)

    patterns = p1 * p2 * p3 % MOD

    answer += patterns
    answer %= MOD

print(answer)
