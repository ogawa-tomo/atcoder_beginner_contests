# AC
# コンテスト提出
import math
import sys
from collections import defaultdict, deque
from typing import Union

sys.setrecursionlimit(10**9)  # 10^9が限界らしく、10^10にするとREになっちゃった


class Node:
    def __init__(self, i: int) -> None:
        self.i = i
        self.to_nodes: list[Node] = []
        self.connected_nodes: list[Node] = []
        self.from_nodes: list[Node] = []
        self.visited = False
        self.finished = False
        self.is_holiday = False
        self.parent: Union[None, Node] = None
        self.size = 1
        self.in_cycle = False
        self.cycle_number: int | None = None
        self.distance: int | None = None  # スタートからの距離

    def __repr__(self) -> str:
        return str(self.i)

    @property
    def root(self):
        if self.parent is None:
            return self
        return self.parent.root


def is_same(node1: Node, node2: Node):
    return node1.root == node2.root


def unite(node1: Node, node2: Node):
    if is_same(node1, node2):
        return
    root1 = node1.root
    root2 = node2.root
    if root1.size < root2.size:
        root1.parent = root2
        root2.size += root1.size
    else:
        root2.parent = root1
        root1.size += root2.size


# サイクル検出
class CycleDetection:
    def __init__(self, nodes: list[Node]) -> None:
        self.nodes = nodes
        self.history: list[Node] = []

    def dfs(self, node: Node) -> Node | None:
        node.visited = True
        self.history.append(node)
        for to_node in node.to_nodes:
            if to_node.finished:
                continue
            if to_node.visited:
                # サイクル検出
                return to_node

            cycle_start_node = self.dfs(to_node)
            if cycle_start_node is not None:
                return cycle_start_node

        node.finished = True
        self.history.pop()

    def get_cycle(self, detection_start_node: Node):
        cycle_start_node = self.dfs(detection_start_node)
        if cycle_start_node is None:
            return None
        cycle: list[Node] = []
        while self.history:
            node = self.history.pop()
            cycle.append(node)
            if node == cycle_start_node:
                break
        cycle.reverse()
        return cycle


def get_cycle(nodes: list[Node], detection_start_node: Node):
    cd = CycleDetection(nodes)
    return cd.get_cycle(detection_start_node)


N = int(input())
P = list(map(int, input().split()))

nodes = [Node(i) for i in range(N)]
for i in range(N):
    p = P[i] - 1
    from_node = nodes[i]
    to_node = nodes[p]
    unite(from_node, to_node)
    from_node.to_nodes.append(to_node)
    to_node.from_nodes.append(from_node)
    from_node.connected_nodes.append(to_node)
    to_node.connected_nodes.append(from_node)

roots: set[Node] = set()
for node in nodes:
    roots.add(node.root)

# print(roots)


class DFS:
    def __init__(self) -> None:
        self.nodes: list[Node] = []

    def dfs(self, node: Node):
        node.visited = True
        self.nodes.append(node)
        for to_node in node.connected_nodes:
            if not to_node.visited:
                self.dfs(to_node)


# 多始点BFS
def bfs(start_nodes: list[Node], cycle_length: int):
    d: deque[Node] = deque()

    for node in start_nodes:
        d.append(node)
    while d:
        node = d.popleft()
        if node.cycle_number is None:
            raise
        cycle_number = node.cycle_number
        next_cycle_number = (cycle_number - 1) % cycle_length
        for from_node in node.from_nodes:
            if from_node.cycle_number is None:
                d.append(from_node)
                from_node.cycle_number = next_cycle_number


answer = 0
for root in roots:
    dfs = DFS()
    dfs.dfs(root)
    nodes = dfs.nodes

    # print(nodes)
    for node in nodes:
        node.visited = False
    cycle = get_cycle(nodes, nodes[0])
    if cycle is None:
        raise
    cycle_length = len(cycle)
    # print(cycle)

    for i in range(cycle_length):
        node = cycle[i]
        node.in_cycle = True
        node.cycle_number = i
    bfs(cycle, cycle_length)
    n: defaultdict[int, int] = defaultdict(int)
    for node in nodes:
        cycle_number = node.cycle_number
        if cycle_number is None:
            raise
        n[cycle_number] += 1

    for number in n:
        answer += math.comb(n[number], 2)
    # print(answer)
print(answer)
