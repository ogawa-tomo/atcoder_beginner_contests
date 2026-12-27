import sys
from collections import deque


class Node:
    def __init__(self) -> None:
        self.to_links: list[Link] = []
        self.distance: int | None = None  # スタートからの距離


class Link:
    def __init__(self, to_node: Node, color: int) -> None:
        self.to_node = to_node
        self.color = color


# 幅優先探索
def bfs(start_node: Node, has_colors: set[int]):
    d: deque[Node] = deque()

    d.append(start_node)
    start_node.distance = 0
    while d:
        node = d.popleft()
        if node.distance is None:
            raise
        distance = node.distance
        for to_link in node.to_links:
            if to_link.color not in has_colors:
                continue
            to_node = to_link.to_node
            if to_node.distance is None:
                d.append(to_node)
                to_node.distance = distance + 1


N, M, Y = map(int, input().split())
P = list(map(int, input().split()))

nodes = [Node() for _ in range(N)]
for _ in range(M):
    u, v, c = map(int, input().split())
    u -= 1
    v -= 1
    c -= 1
    node_u = nodes[u]
    node_v = nodes[v]

    node_u.to_links.append(Link(node_v, c))
    node_v.to_links.append(Link(node_u, c))

answer = sys.maxsize
for i in range(1 << 8):
    has_colors: set[int] = set()
    cost = 0
    for c in range(8):
        if (1 << c) & i:
            has_colors.add(c)
            cost += P[c]
    if cost > Y:
        continue
    # print(has_colors)

    for node in nodes:
        node.distance = None

    bfs(nodes[0], has_colors)

    goal = nodes[N - 1]
    distance = goal.distance
    if distance is not None:
        answer = min(answer, distance)

if answer == sys.maxsize:
    print(-1)
else:
    print(answer)
