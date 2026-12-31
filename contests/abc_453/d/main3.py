# TLE
# 間違ってないと思うのだが…
from collections import deque


dirs = ["U", "D", "R", "L"]


class Node:
    def __init__(self, h: int, w: int, s: str) -> None:
        self.h = h
        self.w = w
        self.s = s
        # self.to_node_by_dir[dir]: dir方向のノード
        self.to_node_by_dir: dict[str, Node] = dict()
        self.distance: int | None = None
        self.from_node: Node | None = None
        self.from_dir = ""


# 幅優先探索
def bfs(start_node: Node):
    d: deque[Node] = deque()

    d.append(start_node)
    start_node.distance = 0
    while d:
        node = d.popleft()
        if node.distance is None:
            raise
        distance = node.distance
        for to_dir in node.to_node_by_dir:
            to_node = node.to_node_by_dir[to_dir]
            if to_node.distance is None:
                d.append(to_node)
                to_node.distance = distance + 1
                to_node.from_dir = to_dir
                to_node.from_node = node


H, W = map(int, input().split())

# nodes[h][w][from_dir]: (h, w)にあり、dirから来たときのノード
# 来た方向が関係なければ、ぜんぶ同じノード
nodes: list[list[dict[str, Node]]] = []
node_list: list[Node] = []
start_node: Node | None = None
goal_node: Node | None = None
for h in range(H):
    row: list[dict[str, Node]] = []
    S = input()
    for w in range(W):
        s = S[w]
        d: dict[str, Node] = dict()
        if s in ("o", "x"):
            for dir in dirs:
                node = Node(h, w, s)
                d[dir] = node
                node_list.append(node)
        else:
            node = Node(h, w, s)
            for dir in dirs:
                d[dir] = node
            node_list.append(node)
            if s == "S":
                start_node = node
            elif s == "G":
                goal_node = node
        row.append(d)
    nodes.append(row)

for h in range(H):
    for w in range(W):
        for from_dir in dirs:
            node = nodes[h][w][from_dir]

            dhs = [-1, 1, 0, 0]
            dws = [0, 0, 1, -1]
            for k in range(4):
                to_dir = dirs[k]
                dh = dhs[k]
                dw = dws[k]
                hh = h + dh
                ww = w + dw
                if hh < 0 or H <= hh or ww < 0 or W <= ww:
                    continue
                if node.s == "o" and from_dir != to_dir:
                    continue
                if node.s == "x" and from_dir == to_dir:
                    continue
                to_node = nodes[hh][ww][to_dir]
                if to_node.s == "#":
                    continue
                node.to_node_by_dir[to_dir] = to_node


if start_node is None or goal_node is None:
    raise


bfs(start_node)
if goal_node.distance is not None:
    print("Yes")
    node = goal_node
    path: list[str] = []
    while node != start_node:
        path.append(node.from_dir)
        from_node = node.from_node
        if from_node is None:
            raise
        node = from_node

    path.reverse()
    print("".join(path))
else:
    print("No")
