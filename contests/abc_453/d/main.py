# MLE
# O(10^6)の配列をO(10^6)個作るから
from collections import deque

dirs = ["U", "D", "L", "R"]


class Node:
    def __init__(self, h: int, w: int, s: str) -> None:
        self.h = h
        self.w = w
        self.s = s
        self.distance: int | None = None
        self.distance_by_dir: dict[str, int | None] = dict()
        for dir in dirs:
            self.distance_by_dir[dir] = None
        self.to_nodes: dict[str, dict[str, Node]] = dict()
        for dir in dirs:
            self.to_nodes[dir] = dict()

        # self.set_to_nodes()

        self.path_by_dir: dict[str, list[str]] = dict()
        for dir in dirs:
            self.path_by_dir[dir] = []
        self.path: list[str] = []

    def set_to_nodes(self):
        for from_dir in dirs:
            dhs = [-1, 1, 0, 0]
            dws = [0, 0, -1, 1]
            for k in range(4):
                dir = dirs[k]
                if self.s == "o" and from_dir != dir:
                    continue
                if self.s == "x" and from_dir == dir:
                    continue
                dh = dhs[k]
                dw = dws[k]
                hh = self.h + dh
                ww = self.w + dw
                if 0 <= hh < H and 0 <= ww < W:
                    to_node = nodes[hh][ww]
                    if to_node.s == "#":
                        continue
                    self.to_nodes[from_dir][dir] = to_node

    def get_distance(self, from_dir: str):
        match self.s:
            case "x" | "o":
                return self.distance_by_dir[from_dir]
            case _:
                return self.distance

    def set_distance(self, distance: int, from_dir: str):
        # print("set distance")
        match self.s:
            case "x" | "o":
                self.distance_by_dir[from_dir] = distance
            case _:
                self.distance = distance

    def get_path(self, from_dir: str):
        match self.s:
            case "x" | "o":
                return self.path_by_dir[from_dir]
            case _:
                return self.path

    def set_path(self, path: list[str], from_dir: str):
        match self.s:
            case "x" | "o":
                self.path_by_dir[from_dir] = path
            case _:
                self.path = path


class QueueObject:
    def __init__(self, node: Node, dir: str) -> None:
        self.node = node
        self.dir = dir


# 幅優先探索
def bfs(start_node: Node):
    d: deque[QueueObject] = deque()

    d.append(QueueObject(start_node, "U"))
    start_node.set_distance(0, "U")
    finish = False
    while d:
        q = d.popleft()
        node = q.node
        from_dir = q.dir
        distance = node.get_distance(from_dir)
        if distance is None:
            raise
        # print(node.to_nodes)
        for to_dir in node.to_nodes[from_dir]:
            to_node = node.to_nodes[from_dir][to_dir]
            # print(to_node)
            # print(to_node.get_distance(to_dir))
            if to_node.get_distance(to_dir) is None:
                # print("hoge")
                d.append(QueueObject(to_node, to_dir))
                to_node.set_distance(distance + 1, to_dir)
                path = node.get_path(from_dir).copy()
                path.append(to_dir)
                to_node.set_path(path, to_dir)
                # if node == start_node:
                #     print(path)
                #     print(to_node.get_path(to_dir), to_node.path, to_node.path_by_dir)

                if to_node == goal_node:
                    finish = True
                    break
            if finish:
                break
        if finish:
            break


H, W = map(int, input().split())

nodes: list[list[Node]] = []
start_node: Node | None = None
goal_node: Node | None = None
for h in range(H):
    row: list[Node] = []
    S = input()
    for w in range(W):
        s = S[w]
        node = Node(h, w, s)
        row.append(node)
        if s == "S":
            start_node = node
        elif s == "G":
            goal_node = node
    nodes.append(row)

for h in range(H):
    for w in range(W):
        nodes[h][w].set_to_nodes()


if start_node is None:
    raise
if goal_node is None:
    raise
bfs(start_node)

for dir in dirs:
    distance = goal_node.get_distance(dir)
    if distance is not None:
        print("Yes")
        print("".join(goal_node.get_path(dir)))
        exit()
print("No")

# for h in range(H):
#     for w in range(W):
#         node = nodes[h][w]
#         for dir in dirs:
#             print(node.path)
#             print(node.path_by_dir)
#             print(node.get_path(dir))
