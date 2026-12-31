# TLE
# 間違ってないと思うのだが…
import sys


sys.setrecursionlimit(10**9)  # 10^9が限界らしく、10^10にするとREになっちゃった

dirs = ["U", "D", "R", "L"]


class Node:
    def __init__(self, s: str) -> None:
        self.s = s
        # self.to_node_by_dir[dir]: dir方向のノード
        self.to_node_by_dir: dict[str, Node] = dict()
        self.visited = False


class GetPath:
    def __init__(self, nodes: list[Node], start: Node, goal: Node) -> None:
        self.nodes = nodes
        self.start = start
        self.goal = goal
        self.path: list[str] = []

    def dfs(self, node: Node):
        node.visited = True
        if node == self.goal:
            return True
        for dir in node.to_node_by_dir:
            to_node = node.to_node_by_dir[dir]
            if not to_node.visited and self.dfs(to_node):
                self.path.append(dir)
                return True
        return False

    def get_path(self):
        if self.dfs(self.start):
            self.path.reverse()
            return "".join(self.path)


def get_path(nodes: list[Node], start: Node, goal: Node):
    # for node in nodes:
    #     node.visited = False
    gp = GetPath(nodes, start, goal)
    return gp.get_path()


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
    for s in S:
        d: dict[str, Node] = dict()
        if s in ("o", "x"):
            for dir in dirs:
                node = Node(s)
                d[dir] = node
                node_list.append(node)
        else:
            node = Node(s)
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
path = get_path(node_list, start_node, goal_node)
if path is not None:
    print("Yes")
    print(path)
else:
    print("No")
