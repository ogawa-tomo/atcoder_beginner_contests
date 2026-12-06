from collections import deque


class Grid:
    def __init__(self, is_black: bool) -> None:
        self.is_black = is_black
        self.to_grids: list[Grid] = []
        self.black_distance: int | None = None  # スタートからの距離
        self.white_distance: int | None = None  # スタートからの距離

    def __repr__(self) -> str:
        if not self.is_black:
            # 黒からの距離が偶数なら黒、奇数なら白
            if self.black_distance is None or self.black_distance % 2 == 1:
                return "."
            return "#"
        else:
            # 白からの距離が奇数なら黒、偶数なら白
            if self.white_distance is None or self.white_distance % 2 == 0:
                return "."
            return "#"


# 多始点BFS
# 黒からの距離
def black_bfs(start_grids: list[Grid]):
    d: deque[Grid] = deque()

    for grid in start_grids:
        d.append(grid)
        grid.black_distance = 0
    while d:
        grid = d.popleft()
        if grid.black_distance is None:
            raise
        black_distance = grid.black_distance
        for to_grid in grid.to_grids:
            if to_grid.black_distance is None:
                d.append(to_grid)
                to_grid.black_distance = black_distance + 1


# 白からの距離
def white_bfs(start_grids: list[Grid]):
    d: deque[Grid] = deque()

    for grid in start_grids:
        d.append(grid)
        grid.white_distance = 0
    while d:
        grid = d.popleft()
        if grid.white_distance is None:
            raise
        white_distance = grid.white_distance
        for to_grid in grid.to_grids:
            if to_grid.white_distance is None:
                d.append(to_grid)
                to_grid.white_distance = white_distance + 1


H, W = map(int, input().split())

grids: list[list[Grid]] = []
black_grids: list[Grid] = []
for _ in range(H):
    row: list[Grid] = []
    S = input()
    for s in S:
        grid = Grid(s == "#")
        row.append(grid)
        if grid.is_black:
            black_grids.append(grid)
    grids.append(row)

# 黒に隣接した白のグリッド
black_neighbor_white_grids: list[Grid] = []
for h in range(H):
    for w in range(W):
        grid = grids[h][w]
        dhs = [1, 1, 0, -1, -1, -1, 0, 1]
        dws = [0, 1, 1, 1, 0, -1, -1, -1]
        for n in range(8):
            dh = dhs[n]
            dw = dws[n]
            hh = h + dh
            ww = w + dw
            if 0 <= hh < H and 0 <= ww < W:
                to_grid = grids[hh][ww]
                grid.to_grids.append(to_grid)

                if grid.is_black and not to_grid.is_black:
                    black_neighbor_white_grids.append(to_grid)

black_neighbor_white_grids = list(set(black_neighbor_white_grids))
black_bfs(black_grids)
white_bfs(black_neighbor_white_grids)

for row in grids:
    print("".join([str(g) for g in row]))
