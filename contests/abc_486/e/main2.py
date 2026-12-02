# AC
from collections import defaultdict


class Node:
    def __init__(self, i: int) -> None:
        self.i = i
        self.total_distance = 0


class Link:
    def __init__(self, node1: Node, node2: Node) -> None:
        self.node1 = node1
        self.node2 = node2


T = int(input())

for _ in range(T):
    N, M = map(int, input().split())

    nodes = [Node(i) for i in range(N)]
    links_by_distance: defaultdict[int, list[Link]] = defaultdict(list)
    distances: list[int] = []
    for _ in range(M):
        u, v, c = map(int, input().split())
        u -= 1
        v -= 1
        node_u = nodes[u]
        node_v = nodes[v]
        link = Link(node_u, node_v)
        links_by_distance[c].append(link)
        distances.append(c)

    distances = list(set(distances))
    distances.sort()

    for distance in distances:
        links = links_by_distance[distance]

        # 最後にdistanceのリンクを使ってノードにたどり着いたときの合計距離の最大値
        total_distance_candidate_by_node: defaultdict[Node, int] = defaultdict(int)
        for link in links:
            node1 = link.node1
            node2 = link.node2

            total_distance_candidate_by_node[node1] = max(
                total_distance_candidate_by_node[node1], node2.total_distance + distance
            )
            total_distance_candidate_by_node[node2] = max(
                total_distance_candidate_by_node[node2], node1.total_distance + distance
            )

        # distance以下のリンクを使ってノードにたどり着いたときの合計距離の最大値
        for node in total_distance_candidate_by_node:
            node.total_distance = max(
                node.total_distance, total_distance_candidate_by_node[node]
            )

    answer = max([node.total_distance for node in nodes])
    print(answer)
