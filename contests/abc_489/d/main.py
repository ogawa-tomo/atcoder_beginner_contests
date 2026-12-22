# AC
# コンテスト提出
import sys

sys.setrecursionlimit(10**9)  # 10^9が限界らしく、10^10にするとREになっちゃった


class Node:
    def __init__(self, i: int) -> None:
        self.i = i
        self.to_nodes: list[Node] = []
        self.visited = False
        self.finished = False
        self.is_holiday = False

    def __repr__(self) -> str:
        return str(self.i + 1)


# サイクル検出
class CycleDetection:
    def __init__(self, nodes: list[Node]) -> None:
        self.nodes = nodes
        self.history: list[Node] = []

    def dfs(self, node: Node) -> Node | None:
        # print("yobareta", node)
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
A = list(map(int, input().split()))

nodes = [Node(i) for i in range(N)]
for i in range(N):
    to_node = nodes[i]
    from_node = nodes[A[i] - 1]
    from_node.to_nodes.append(to_node)

cd = CycleDetection(nodes)
answer = 0
for node in nodes:
    cycle = cd.get_cycle(node)
    # print(node, cycle)
    if cycle is not None and len(cycle) > 1:
        answer += len(cycle)

print(answer)
