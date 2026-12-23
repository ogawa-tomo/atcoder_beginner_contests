import sys
from collections import defaultdict

sys.setrecursionlimit(10**9)  # 10^9が限界らしく、10^10にするとREになっちゃった


class Node:
    def __init__(self) -> None:
        self.to_nodes: list[Node] = []
        self.is_holiday = False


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


T = int(input())

for _ in range(T):
    N, M = map(int, input().split())

    links: list[tuple[int, int]] = []
    for _ in range(M):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        links.append((u, v))

    W = int(input())
    S: list[str] = []
    for _ in range(N):
        S.append(input())

    # cities[i][w]: i番目の都市のw曜日
    cities: list[list[Node]] = []
    for _ in range(N):
        row = [Node() for _ in range(W)]
        cities.append(row)

    for i in range(N):
        for w in range(W):
            city = cities[i][w]
            s = S[i][w]
            if s == "o":
                city.is_holiday = True

    # 今日が休日なら道路で繋がっている明日が休日の都市に行ける
    for link in links:
        u, v = link
        for w in range(W):
            city_u_today = cities[u][w]
            city_v_tomorrow = cities[v][(w + 1) % W]
            if city_u_today.is_holiday and city_v_tomorrow.is_holiday:
                city_u_today.to_nodes.append(city_v_tomorrow)

            city_v_today = cities[v][w]
            city_u_tomorrow = cities[u][(w + 1) % W]
            if city_v_today.is_holiday and city_u_tomorrow.is_holiday:
                city_v_today.to_nodes.append(city_u_tomorrow)

    # 今日が休日で明日も休日なら同じ都市にとどまれる
    for i in range(N):
        for w in range(W):
            city_today = cities[i][w]
            city_tomorrow = cities[i][(w + 1) % W]

            if city_today.is_holiday and city_tomorrow.is_holiday:
                city_today.to_nodes.append(city_tomorrow)

    cities_list: list[Node] = []
    for i in range(N):
        for w in range(W):
            city = cities[i][w]
            cities_list.append(city)

    # サイクルが存在すればOK
    cycle = get_cycle(cities_list)
    if cycle is not None:
        print("Yes")
    else:
        print("No")
