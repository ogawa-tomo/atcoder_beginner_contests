# TLE
# 絶対合ってるのにわずかにTLE...
from typing import Callable


# 二分探索
def most_right_ok(min_i: int, max_i: int, ok_func: Callable[[int], bool]):
    ok = min_i - 1
    ng = max_i + 1
    while ng - ok > 1:
        mid = (ok + ng) // 2
        if ok_func(mid):
            ok = mid
        else:
            ng = mid
    if ok < min_i:
        return None
    return ok


# 二分探索
def most_left_ok(min_i: int, max_i: int, ok_func: Callable[[int], bool]):
    ok = max_i + 1
    ng = min_i - 1
    while ok - ng > 1:
        mid = (ok + ng) // 2
        if ok_func(mid):
            ok = mid
        else:
            ng = mid
    if ok > max_i:
        return None
    return ok


class CumulativeSum2D:
    def __init__(self, grids: list[list[int]]):
        self.grids = grids
        self.height = len(grids)
        self.width = len(grids[0])  # 正方形前提
        self.cum_sum_grids: list[list[int]] = []
        for i in range(len(grids)):
            row_cum_sum: list[int] = []
            total = 0
            for j in range(len(grids[i])):
                total += grids[i][j]
                row_cum_sum.append(total)
            self.cum_sum_grids.append(row_cum_sum)
        for i in range(len(grids)):
            if i == 0:
                continue
            for j in range(len(grids[i])):
                self.cum_sum_grids[i][j] += self.cum_sum_grids[i - 1][j]

    def range_sum(self, min_i, min_j, max_i, max_j):
        if (
            min_i < 0
            or min_j < 0
            or self.height <= max_i
            or self.width <= max_j
            or max_i < min_i
            or max_j < min_j
        ):
            raise
        if min_i == 0 and min_j == 0:
            return self.cum_sum_grids[max_i][max_j]
        elif min_i == 0 and min_j > 0:
            return (
                self.cum_sum_grids[max_i][max_j] - self.cum_sum_grids[max_i][min_j - 1]
            )
        elif min_i > 0 and min_j == 0:
            return (
                self.cum_sum_grids[max_i][max_j] - self.cum_sum_grids[min_i - 1][max_j]
            )
        else:
            return (
                self.cum_sum_grids[max_i][max_j]
                - self.cum_sum_grids[max_i][min_j - 1]
                - self.cum_sum_grids[min_i - 1][max_j]
                + self.cum_sum_grids[min_i - 1][min_j - 1]
            )


H, W, K = map(int, input().split())

grids: list[list[int]] = []
for _ in range(H):
    S = list(map(int, list(input())))
    grids.append(S)

cum_sum_2d = CumulativeSum2D(grids)

answer = 0
for h1 in range(H):
    for h2 in range(h1, H):
        for w1 in range(W):
            most_right_w = most_right_ok(
                w1, W - 1, lambda w: cum_sum_2d.range_sum(h1, w1, h2, w) <= K
            )
            if most_right_w is None:
                continue

            most_left_w = most_left_ok(
                w1, W - 1, lambda w: cum_sum_2d.range_sum(h1, w1, h2, w) >= K
            )
            if most_left_w is None:
                continue

            if most_left_w > most_right_w:
                continue

            answer += most_right_w - most_left_w + 1

print(answer)
