# AC
# コンテスト提出
class Grid:
    def __init__(self, is_open: bool) -> None:
        self.is_open = is_open
        self.attached_case = 0
        self.non_attached_case = 0

    def __repr__(self) -> str:
        return str((self.attached_case, self.non_attached_case))


W = int(input())
S1 = input()
S2 = input()

belt1: list[Grid] = []
for s1 in S1:
    grid = Grid(s1 == ".")
    belt1.append(grid)
belt2: list[Grid] = []
for s2 in S2:
    grid = Grid(s2 == ".")
    belt2.append(grid)

# belt[i][j].attached_case: i段目のj番目のベルトにあるとき、最大値
# belt[i][j].non_attached_case: i段目のj番目のベルトにないとき、最大値
belt = [belt1, belt2]
# print(belt)

for j in range(W):
    if j == 0:
        for i in range(2):
            grid = belt[i][j]
            if grid.is_open:
                grid.attached_case = 1
        continue

    # 1つ前の0段目、1段目のベルト
    before0 = belt[0][j - 1]
    before1 = belt[1][j - 1]

    grid0 = belt[0][j]
    grid1 = belt[1][j]

    # grid0について
    if grid0.is_open:
        grid0.attached_case = (
            max(
                before0.non_attached_case,
                before1.attached_case,
                before1.non_attached_case,
            )
            + 1
        )
    grid0.non_attached_case = max(
        before0.non_attached_case,
        before0.attached_case,
        before1.non_attached_case,
        before1.attached_case,
    )

    # grid1について
    if grid1.is_open:
        grid1.attached_case = (
            max(
                before0.non_attached_case,
                before0.attached_case,
                before1.non_attached_case,
            )
            + 1
        )
    grid1.non_attached_case = max(
        before0.non_attached_case,
        before0.attached_case,
        before1.non_attached_case,
        before1.attached_case,
    )


# print(belt[0])
# print(belt[1])
print(
    max(
        belt[0][W - 1].attached_case,
        belt[0][W - 1].non_attached_case,
        belt[1][W - 1].attached_case,
        belt[1][W - 1].non_attached_case,
    )
)
