from collections import deque


class Node:
    def __init__(self, katasa: int) -> None:
        self.to_nodes: list[Node] = []
        self.distance: int | None = None  # スタートからの距離
        self.katasa = katasa

    def __repr__(self) -> str:
        return str(self.katasa)


def bfs(start_node: Node):
    d: deque[Node] = deque()

    d.append(start_node)
    start_node.distance = 0
    while d:
        node = d.popleft()
        if node.distance is None:
            raise
        distance = node.distance
        for to_node in node.to_nodes:
            if to_node.distance is None:
                d.append(to_node)
                to_node.distance = distance + 1


N = int(input())

grids: list[list[Node]] = []
for _ in range(N):
    row: list[Node] = []
    A = list(map(int, input().split()))
    for a in A:
        node = Node(a)
        row.append(node)
    grids.append(row)

# print(grids)

for i in range(N):
    for j in range(N):
        di = [1, 0, -1, 0]
        dj = [0, 1, 0, -1]
        grid = grids[i][j]
        for d in range(4):
            ii = i + di[d]
            jj = j + dj[d]
            if 0 <= ii < N and 0 <= jj < N:
                next_grid = grids[ii][jj]
                if (i + j) % 2 == 0:
                    # 次に食べるのは奇数番目
                    if next_grid.katasa < grid.katasa:
                        grid.to_nodes.append(next_grid)
                else:
                    if next_grid.katasa > grid.katasa:
                        grid.to_nodes.append(next_grid)

bfs(grids[0][0])

goal = grids[N - 1][N - 1]
if goal.distance is not None:
    print(goal.distance + 1)
else:
    print(-1)
