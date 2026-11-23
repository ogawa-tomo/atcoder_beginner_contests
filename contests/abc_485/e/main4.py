# AC
from collections import deque


class Distance:
    def __init__(self, value: int, color: int) -> None:
        self.value = value
        self.color = color

    def __repr__(self) -> str:
        return str((self.value, self.color))


class Node:
    def __init__(self) -> None:
        self.first_distance: int | None = None
        self.first_distance_color = 0
        self.second_distance: int | None = None
        self.to_links: list[Link] = []

    def __repr__(self):
        return str((self.first_distance, self.second_distance))


class Link:
    def __init__(self, color: int, to_node: Node):
        self.color = color
        self.to_node = to_node


class QueueObject:
    def __init__(self, node: Node, distance: int, color: int) -> None:
        self.node = node
        self.distance = distance
        self.color = color


def bfs(start_node: Node):
    d: deque[QueueObject] = deque()

    start_node.first_distance = 0
    start_node.first_distance_color = 0
    d.append(QueueObject(start_node, 0, 0))

    while d:
        q = d.popleft()
        node = q.node
        distance = q.distance + 1
        color = q.color

        for to_link in node.to_links:
            link_color = to_link.color
            to_node = to_link.to_node

            if link_color == color:
                continue
            if to_node.first_distance is None:
                to_node.first_distance = distance
                to_node.first_distance_color = link_color
                d.append(QueueObject(to_node, distance, link_color))
            elif (
                to_node.second_distance is None
                and to_node.first_distance_color != link_color
            ):
                to_node.second_distance = distance
                d.append(QueueObject(to_node, distance, link_color))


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

distance = nodes[N - 1].first_distance
if distance is not None:
    print(distance)
else:
    print(-1)
#
# for node in nodes:
#     print(node)
