import heapq
import sys

max_distance = sys.maxsize


class Node:
    def __init__(self) -> None:
        self.distance = max_distance
        self.to_links: list[Link] = []
        self.finalized = False

    def __repr__(self):
        return str(self.distance)


class Link:
    def __init__(self, distance: int, to_node: Node):
        self.distance = distance
        self.to_node = to_node


# キューには同じノードが追加されることがある。
# キューに追加済みのノードに対してdistanceを操作すると、キューが正常に動作しない。
# したがって、キューに追加するための専用のクラスを用意する。
class QueueObject:
    def __init__(self, node: Node):
        self.node = node
        self.distance = node.distance

    def __lt__(self, other):
        return self.distance < other.distance

    def __repr__(self):
        return str(self.distance)


def dijkstra(start_node: Node):
    q: list[QueueObject] = []
    start_node.distance = 0

    heapq.heappush(q, QueueObject(start_node))
    while q:
        queue_object = heapq.heappop(q)
        node = queue_object.node

        if node.finalized:
            continue
        node.finalized = True

        for to_link in node.to_links:
            to_node = to_link.to_node
            distance = node.distance + to_link.distance
            if distance < to_node.distance:
                to_node.distance = distance
                heapq.heappush(q, QueueObject(to_node))


N, M, Y = map(int, input().split())

nodes = [Node() for _ in range(N)]
for _ in range(M):
    u, v, T = map(int, input().split())
    u -= 1
    v -= 1
    node_u = nodes[u]
    node_v = nodes[v]
    node_u.to_links.append(Link(T, node_v))
    node_v.to_links.append(Link(T, node_u))


X = list(map(int, input().split()))
w1 = Node()
w2 = Node()
w1.to_links.append(Link(Y, w2))
for i in range(N):
    x = X[i]
    node = nodes[i]
    node.to_links.append(Link(x, w1))
    w2.to_links.append(Link(x, node))

dijkstra(nodes[0])

answer = [node.distance for node in nodes]
print(*answer[1:])
