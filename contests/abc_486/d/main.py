# AC
# コンテスト時提出コード
import sys


class Monster:
    def __init__(self, level: int, power: int) -> None:
        self.level = level
        self.power = power


N = int(input())

monsters: list[Monster] = []
for _ in range(N):
    l, p = map(int, input().split())
    monster = Monster(l, p)
    monsters.append(monster)

# dp[i][l]: i番目のモンスターを倒したとき、レベルがlであるとき、消費体力の最小値
dp: list[list[int | None]] = []
for _ in range(N + 1):
    dp.append([None] * (N + 2))

# 最初はレベル1で、消費体力0
dp[0][1] = 0
for i in range(1, N):
    monster = monsters[i - 1]

    for l in range(1, N + 2):
        if monster.level > l - 1:
            # 1つ前のレベルよりモンスターのレベルが高ければ、戦う選択肢はない
            dp[i][l] = dp[i - 1][l]
        else:
            # 戦わないか、戦ってレベルが上がるか
            if dp[i - 1][l - 1] is None:
                dp[i][l] = dp[i - 1][l]
            else:
                if dp[i - 1][l] is None:
                    dp[i][l] = dp[i - 1][l - 1] + monster.power
                else:
                    dp[i][l] = min(dp[i - 1][l], dp[i - 1][l - 1] + monster.power)

monster = monsters[N - 1]
for l in range(1, N + 2):
    # 最後は必ず戦う必要がある
    if monster.level > l - 1:
        continue
    if dp[N - 1][l - 1] is None:
        dp[N][l] = None
    else:
        dp[N][l] = dp[N - 1][l - 1] + monster.power

answer: int | None = None
for p in dp[N]:
    if p is not None:
        if answer is None:
            answer = p
        else:
            answer = min(answer, p)
if answer is not None:
    print(answer)
else:
    print(-1)
# for row in dp:
#     print(row)
