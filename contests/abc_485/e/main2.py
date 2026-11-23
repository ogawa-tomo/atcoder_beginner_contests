# TLE
from collections import defaultdict, deque
import sys

max_distance = sys.maxsize


class Node:
    def __init__(self) -> None:
        # self.distance[c]: 直前に色cの道路を通ってたどりついたときの距離
        # 初期値は0
        self.distance: defaultdict[int, int] = defaultdict(int)
        self.to_links: list[Link] = []
        # self.finalized[c]: 直前に色cの道路を通ってたどり着いたとき、最終化されたか
        self.finalized: defaultdict[int, bool] = defaultdict(bool)

    def __repr__(self):
        return str(self.distance)


class Link:
    def __init__(self, color: int, to_node: Node):
        self.color = color
        self.to_node = to_node


class QueueObject:
    def __init__(self, node: Node, color: int):
        self.node = node
        self.distance = node.distance[color]
        self.color = color

    def __lt__(self, other):
        return self.distance < other.distance

    def __repr__(self):
        return str(self.distance)


def bfs(start_node: Node):
    d: deque[QueueObject] = deque()

    d.append(QueueObject(start_node, 0))
    start_node.distance[0] = 0
    while d:
        q = d.popleft()
        node = q.node
        color = q.color
        distance = node.distance[color]
        for to_link in node.to_links:
            to_color = to_link.color
            if color == to_color:
                continue
            to_node = to_link.to_node
            distance = node.distance[color] + 1

            if to_color not in to_node.distance:
                to_node.distance[to_color] = distance
                d.append(QueueObject(to_node, to_color))


N, M = map(int, input().split())

nodes = [Node() for _ in range(N)]
for _ in range(M):
    u, v, c = map(int, input().split())
    u -= 1
    v -= 1
    node_u = nodes[u]
    node_v = nodes[v]
    link = Link(c, node_v)
    node_u.to_links.append(link)

bfs(nodes[0])
# for node in nodes:
#     print(node.distance)
# print(nodes[N - 1].distance)
distances = nodes[N - 1].distance.values()
if distances:
    print(min(distances))
else:
    print(-1)
