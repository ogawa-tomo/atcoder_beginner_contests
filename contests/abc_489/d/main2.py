# AC
import sys
from collections import defaultdict

sys.setrecursionlimit(10**9)  # 10^9が限界らしく、10^10にするとREになっちゃった


class Node:
    def __init__(self, i: int) -> None:
        self.i = i
        self.to_nodes: list[Node] = []

    def __repr__(self) -> str:
        return str(self.i)


# サイクル検出
class CycleDetection:
    def __init__(self, nodes: list[Node]) -> None:
        self.nodes = nodes
        self.history: list[Node] = []
        self.visited: defaultdict[Node, bool] = defaultdict(bool)
        self.finished: defaultdict[Node, bool] = defaultdict(bool)

    def dfs(self, node: Node) -> Node | None:
        self.visited[node] = True
        self.history.append(node)
        for to_node in node.to_nodes:
            if self.finished[to_node]:
                continue
            if self.visited[to_node]:
                # サイクル検出
                self.finished[node] = True
                return to_node

            cycle_start_node = self.dfs(to_node)
            if cycle_start_node is not None:
                self.finished[node] = True
                return cycle_start_node

        self.finished[node] = True
        self.history.pop()

    def get_cycle_starts_with(self, node: Node):
        if self.visited[node] or self.finished[node]:
            return None
        cycle_start_node = self.dfs(node)
        if cycle_start_node is None:
            return None
        cycle: list[Node] = []
        while self.history:
            node = self.history.pop()
            cycle.append(node)
            if node == cycle_start_node:
                break
        self.history.clear()
        cycle.reverse()
        return cycle

    def get_cycle(self):
        for node in self.nodes:
            cycle = self.get_cycle_starts_with(node)
            if cycle is not None:
                return cycle
        return None

    def get_cycles(self):
        cycles: list[list[Node]] = []
        for node in self.nodes:
            cycle = self.get_cycle_starts_with(node)
            if cycle is not None:
                cycles.append(cycle)
        return cycles


# 1つサイクルが見つかったら即座に返す
def get_cycle(nodes: list[Node]):
    cd = CycleDetection(nodes)
    return cd.get_cycle()


# 連結成分ごとにサイクルがあれば返す（1つの連結成分に複数のサイクルがあるとき、すべてを返す保証はない）
def get_cycles(nodes: list[Node]):
    cd = CycleDetection(nodes)
    return cd.get_cycles()


N = int(input())
A = list(map(int, input().split()))

nodes = [Node(i) for i in range(N)]
for i in range(N):
    to_node = nodes[i]
    from_node = nodes[A[i] - 1]
    from_node.to_nodes.append(to_node)

cd = CycleDetection(nodes)
answer = 0
cycles = cd.get_cycles()
for cycle in cycles:
    if len(cycle) > 1:
        answer += len(cycle)

print(answer)
