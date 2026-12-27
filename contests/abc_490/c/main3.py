# AC
from collections import defaultdict


class Grid:
    def __init__(self, is_open: bool) -> None:
        self.is_open = is_open
        # self.num[bool]: ここにバッジがある／ないときのここまでの最大枚数
        self.num: defaultdict[bool, int] = defaultdict(int)


W = int(input())
S1 = input()
S2 = input()

belt1 = [Grid(s == ".") for s in S1]
belt2 = [Grid(s == ".") for s in S2]

# belt[i][j].num[False]: i段目のj番目のベルトににバッジがないときの最大値
# belt[i][j].num[True]: i段目のj番目のベルトににバッジがあるときの最大値
belt = [belt1, belt2]
# print(belt)

for j in range(W):
    for i in range(2):
        grid = belt[i][j]

        if j == 0:
            if grid.is_open:
                grid.num[True] = 1
            continue

        before_same = belt[i][j - 1]
        before_other = belt[(i + 1) % 2][j - 1]

        if grid.is_open:
            grid.num[True] = (
                max(
                    before_same.num[False],
                    before_other.num[True],
                    before_other.num[False],
                )
                + 1
            )
        grid.num[False] = max(
            before_same.num[False],
            before_same.num[True],
            before_other.num[False],
            before_other.num[True],
        )


answer = 0
for i in range(2):
    for b in [False, True]:
        answer = max(answer, belt[i][W - 1].num[b])

print(answer)
