# WA
import heapq
import sys


class Node:
    def __init__(self) -> None:
        self.upper_to_links: list[Link] = []
        self.lower_to_links: list[Link] = []
        self.upper_distance = sys.maxsize
        self.lower_distance = sys.maxsize
        self.visited = False
        self.upper_finalized = False
        self.lower_finalized = False


class Link:
    def __init__(self, distance: int, to_node: Node):
        self.distance = distance
        self.to_node = to_node
        self.upper_used = False
        self.lower_used = False


# キューには同じノードが追加されることがある。
# キューに追加済みのノードに対してdistanceを操作すると、キューが正常に動作しない。
# したがって、キューに追加するための専用のクラスを用意する。
class UpperQueueObject:
    def __init__(self, node: Node):
        self.node = node
        self.distance = node.upper_distance

    def __lt__(self, other):
        # 大きい方をとりたい
        return self.distance > other.distance

    def __repr__(self):
        return str(self.distance)


class LowerQueueObject:
    def __init__(self, node: Node):
        self.node = node
        self.distance = node.lower_distance

    def __lt__(self, other):
        # 小さい方をとりたい
        return self.distance < other.distance

    def __repr__(self):
        return str(self.distance)


def upper_dijkstra(start_node: Node):
    q: list[UpperQueueObject] = []
    start_node.upper_distance = 0
    prev_distance = 0
    current_distance_sum = 0

    heapq.heappush(q, UpperQueueObject(start_node))
    while q:
        queue_object = heapq.heappop(q)
        node = queue_object.node

        if node.upper_finalized:
            continue
        node.upper_finalized = True

        for to_link in node.upper_to_links:
            to_node = to_link.to_node
            if to_link.upper_used:
                continue
            to_link.upper_used = True
            if to_link.distance <= prev_distance:
                continue
            distance = node.upper_distance + to_link.distance
            if distance > to_node.upper_distance:
                to_node.upper_distance = distance
                heapq.heappush(q, UpperQueueObject(to_node))
                current_distance_sum = max(current_distance_sum, distance)

    return current_distance_sum


def lower_dijkstra(start_node: Node):
    q: list[LowerQueueObject] = []
    start_node.lower_distance = 0
    prev_distance = 0
    current_distance_sum = 0

    heapq.heappush(q, LowerQueueObject(start_node))
    while q:
        queue_object = heapq.heappop(q)
        node = queue_object.node

        if node.lower_finalized:
            continue
        node.lower_finalized = True

        for to_link in node.lower_to_links:
            to_node = to_link.to_node
            if to_link.lower_used:
                continue
            to_link.lower_used = True
            if to_link.distance <= prev_distance:
                continue
            distance = node.lower_distance + to_link.distance
            if distance < to_node.lower_distance:
                to_node.lower_distance = distance
                heapq.heappush(q, LowerQueueObject(to_node))
                current_distance_sum = max(current_distance_sum, distance)

    return current_distance_sum


T = int(input())

for _ in range(T):
    N, M = map(int, input().split())

    nodes = [Node() for _ in range(N)]
    for _ in range(M):
        u, v, c = map(int, input().split())
        u -= 1
        v -= 1
        node_u = nodes[u]
        node_v = nodes[v]
        node_u.upper_to_links.append(Link(c, node_v))
        node_u.lower_to_links.append(Link(c, node_v))
        node_v.upper_to_links.append(Link(c, node_u))
        node_v.lower_to_links.append(Link(c, node_u))

    answer = 0
    for node in nodes:
        upper = upper_dijkstra(node)
        lower = lower_dijkstra(node)
        answer = max(answer, upper + lower)
    print(answer)
