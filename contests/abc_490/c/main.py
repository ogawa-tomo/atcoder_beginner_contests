# やりかけ
class Grid:
    def __init__(self, is_open: bool) -> None:
        self.is_open = is_open
        self.attached = False
        self.num = 0

    def __repr__(self) -> str:
        return str((self.is_open, self.num))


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

# belt[i][j]: i段目のj番目のベルト
belt = [belt1, belt2]
# print(belt)

for j in range(W):
    if j == 0:
        for i in range(2):
            grid = belt[i][j]
            if grid.is_open:
                grid.num = 1
                grid.attached = True
        continue

    # 1つ前の0段目、1段目のベルト
    before0 = belt[0][j - 1]
    before1 = belt[1][j - 1]

    grid0 = belt[0][j]
    grid1 = belt[1][j]

    # grid0について
    if before0.is_open or (not before0.is_open and not before1.is_open):
        grid0.num = max(before0.num + 1, before1.num + 1)
    else:
        grid0.num = max(before0.num, before1.num)

    # grid1について
    if before1.is_open or (not before0.is_open and not before1.is_open):
        grid1.num = max(before1.num + 1, before0.num + 1)
    else:
        grid1.num = max(before1.num, before0.num)

print(belt[0])
print(belt[1])
print(max(belt[0][W - 1].num, belt[1][W - 1].num))
