# AC
import math
import sys
from collections import defaultdict, deque

sys.setrecursionlimit(10**9)  # 10^9が限界らしく、10^10にするとREになっちゃった


class Node:
    def __init__(self, i: int) -> None:
        self.i = i
        self.to_node: Node | None = None
        self.from_nodes: list[Node] = []
        self.connected_nodes: list[Node] = []
        self.visited = False
        self.finished = False
        self.in_cycle = False
        self.cycle_number: int | None = None

    def __repr__(self) -> str:
        return str(self.i)


class DFS:
    def __init__(self) -> None:
        self.nodes: list[Node] = []

    def dfs(self, node: Node):
        self.nodes.append(node)
        node.visited = True
        for connected_node in node.connected_nodes:
            if not connected_node.visited:
                self.dfs(connected_node)

    def get_connected_nodes(self, node: Node):
        self.dfs(node)
        return self.nodes


def get_connected_nodes(node: Node):
    dfs = DFS()
    return dfs.get_connected_nodes(node)


# dfsにより連結成分を求める
def get_connected_nodes_list(nodes: list[Node]):
    connected_nodes_list: list[list[Node]] = []
    for node in nodes:
        if node.visited:
            continue
        connected_nodes = get_connected_nodes(node)
        connected_nodes_list.append(connected_nodes)

    return connected_nodes_list


# サイクル検出
class CycleDetection:
    def __init__(self, nodes: list[Node]) -> None:
        self.nodes = nodes
        self.history: list[Node] = []

    def dfs(self, node: Node) -> Node | None:
        node.visited = True
        self.history.append(node)
        to_node = node.to_node
        if to_node is not None:
            if not to_node.finished and to_node.visited:
                # サイクル検出
                return to_node

            cycle_start_node = self.dfs(to_node)
            if cycle_start_node is not None:
                return cycle_start_node

        node.finished = True
        self.history.pop()

    def get_cycle(self):
        cycle_start_node = self.dfs(self.nodes[0])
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


def get_cycle(nodes: list[Node]):
    cd = CycleDetection(nodes)
    return cd.get_cycle()


# 多始点BFS
def bfs(start_nodes: list[Node]):
    cycle_length = len(start_nodes)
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


N = int(input())
P = list(map(int, input().split()))

nodes = [Node(i) for i in range(N)]
for i in range(N):
    p = P[i] - 1
    from_node = nodes[i]
    to_node = nodes[p]
    from_node.to_node = to_node
    to_node.from_nodes.append(from_node)
    from_node.connected_nodes.append(to_node)
    to_node.connected_nodes.append(from_node)

connected_nodes_list = get_connected_nodes_list(nodes)

answer = 0
for nodes in connected_nodes_list:
    for node in nodes:
        node.visited = False
    cycle = get_cycle(nodes)
    if cycle is None:
        raise
    cycle_length = len(cycle)

    for i in range(cycle_length):
        node = cycle[i]
        node.in_cycle = True
        node.cycle_number = i

    bfs(cycle)

    count_by_cycle_number: defaultdict[int, int] = defaultdict(int)
    for node in nodes:
        cycle_number = node.cycle_number
        if cycle_number is None:
            raise
        count_by_cycle_number[cycle_number] += 1

    for number in count_by_cycle_number:
        answer += math.comb(count_by_cycle_number[number], 2)
    # print(answer)
print(answer)
