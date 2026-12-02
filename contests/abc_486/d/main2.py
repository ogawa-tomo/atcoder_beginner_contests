# AC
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

# dp[i][l]: i番目のモンスターを倒したまたはやり過ごしたとき、レベルがlであるとき、消費体力の最小値
dp: list[list[int | None]] = []
for _ in range(N + 1):
    dp.append([None] * (N + 2))

# 最初はレベル1で、消費体力0
dp[0][1] = 0
for i in range(1, N + 1):
    monster = monsters[i - 1]

    for l in range(1, N + 2):
        lower_level_power = dp[i - 1][l - 1]  # 1つ前でレベルが1低いときのパワー
        same_level_power = dp[i - 1][l]  # 1つ前で同じレベルのときのパワー

        if i == N:
            # 最後は必ず戦う必要がある
            if monster.level > l - 1 or lower_level_power is None:
                dp[i][l] = None
            else:
                dp[i][l] = lower_level_power + monster.power
            continue

        if monster.level > l - 1 or lower_level_power is None:
            # やりすごすしかない
            dp[i][l] = same_level_power
        elif same_level_power is None:
            # 戦うしかない
            dp[i][l] = lower_level_power + monster.power
        else:
            # 戦うかやりすごすか最適なほう
            dp[i][l] = min(same_level_power, lower_level_power + monster.power)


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
