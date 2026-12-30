# MLE, WA
# WAはともかく、MLEになるのはなぜ…
import sys


sys.setrecursionlimit(10**9)  # 10^9が限界らしく、10^10にするとREになっちゃった


class Node:
    def __init__(self) -> None:
        self.is_open = True
        self.to_nodes: dict[str, Node] = dict()
        self.visited = False


dirs = ["U", "R", "L", "D"]


class GetPath:
    def __init__(self, nodes: list[Node], start: Node, goal: Node) -> None:
        self.nodes = nodes
        self.start = start
        self.goal = goal
        self.path: list[str] = []

    def dfs(self, node: Node):
        node.visited = True
        if node == self.goal:
            # self.path.append(node)
            return True
        for dir in dirs:
            if dir not in node.to_nodes:
                continue
            to_node = node.to_nodes[dir]
            if not to_node.visited and self.dfs(to_node):
                self.path.append(dir)
                return True
        return False

    def get_path(self):
        if self.dfs(self.start):
            self.path.reverse()
            return self.path


def get_path(nodes: list[Node], start: Node, goal: Node):
    for node in nodes:
        node.visited = False
    gp = GetPath(nodes, start, goal)
    return gp.get_path()


T = int(input())

for _ in range(T):
    N, A, B = map(int, input().split())

    if N % 2 == 1:
        print("No")
        continue

    grids: list[list[Node]] = []
    grids_list: list[Node] = []
    for _ in range(N):
        row: list[Node] = []
        for _ in range(N):
            grid = Node()
            row.append(grid)
            grids_list.append(grid)
        grids.append(row)

    grids[A - 1][B - 1].is_open = False

    for i in range(N):
        for j in range(N):
            grid = grids[i][j]
            if not grid.is_open:
                continue

            # 上、右、左、下の順
            dis = [-1, 0, 0, 1]
            djs = [0, 1, -1, 0]
            for k in range(4):
                ii = i + dis[k]
                jj = j + djs[k]
                dir = dirs[k]
                if 0 <= ii < N and 0 <= jj < N:
                    to_grid = grids[ii][jj]
                    if not to_grid.is_open:
                        continue
                    grid.to_nodes[dir] = to_grid

    path = get_path(grids_list, grids[0][0], grids[N - 1][N - 1])

    if path is not None:
        print("Yes")
        print("".join(path))
    else:
        print("No")
