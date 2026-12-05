# AC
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
        left_w = 0
        right_w = 0
        for w1 in range(W):
            left_w = max(left_w, w1)
            right_w = max(right_w, w1)

            while left_w < W - 1 and cum_sum_2d.range_sum(h1, w1, h2, left_w + 1) < K:
                left_w += 1
            while (
                right_w < W - 1 and cum_sum_2d.range_sum(h1, w1, h2, right_w + 1) <= K
            ):
                right_w += 1

            if cum_sum_2d.range_sum(h1, w1, h2, left_w) == K:
                answer += right_w - left_w + 1
            else:
                if left_w >= W - 1:
                    continue
                left_value = cum_sum_2d.range_sum(h1, w1, h2, left_w + 1)
                if left_value != K:
                    continue
                right_value = cum_sum_2d.range_sum(h1, w1, h2, right_w)
                if right_value != K:
                    continue

                answer += right_w - left_w

print(answer)
