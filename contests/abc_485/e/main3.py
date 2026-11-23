# よく分からんがWA
from collections import deque


class Distance:
    def __init__(self, value: int, color: int) -> None:
        self.value = value
        self.color = color

    def __repr__(self) -> str:
        return str((self.value, self.color))


class Node:
    def __init__(self) -> None:
        # first_distance: いちばん短い距離（経由してきた色つき）
        # second_distance: 2番目に短い距離（経由してきた色つき）
        self.first_distance: Distance | None = None
        self.second_distance: Distance | None = None
        self.to_links: list[Link] = []

    def __repr__(self):
        return str((self.first_distance, self.second_distance))


class Link:
    def __init__(self, color: int, to_node: Node):
        self.color = color
        self.to_node = to_node


def bfs(start_node: Node):
    d: deque[Node] = deque()

    start_node.first_distance = Distance(0, 0)
    d.append(start_node)

    while d:
        node = d.popleft()
        first_distance = node.first_distance
        second_distance = node.second_distance

        for current_distance in [first_distance, second_distance]:
            if current_distance is None:
                continue
            for to_link in node.to_links:
                link_color = to_link.color
                to_node = to_link.to_node

                if link_color == current_distance.color:
                    continue
                to_distance = Distance(current_distance.value + 1, link_color)
                if to_node.first_distance is None:
                    to_node.first_distance = to_distance
                    d.append(to_node)
                elif (
                    to_node.second_distance is None
                    and to_node.first_distance.color != link_color
                ):
                    to_node.second_distance = to_distance
                    d.append(to_node)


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
    print(distance.value)
else:
    print(-1)
#
# for node in nodes:
#     print(node)
