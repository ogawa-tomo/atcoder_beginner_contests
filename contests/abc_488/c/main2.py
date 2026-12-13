# AC
class CumulativeSum:
    def __init__(self, _list: list[int]):
        self._list = _list
        self.length = len(_list)
        total = 0
        self.cumulative_sum_list: list[int] = []
        for elem in self._list:
            total += elem
            self.cumulative_sum_list.append(total)

    def sum(self, index: int):
        if index == -1:
            return 0
        return self.cumulative_sum_list[index]

    def range_sum(self, left_index: int, right_index: int):
        if left_index < 0 or self.length <= right_index or right_index < left_index:
            raise
        return self.sum(right_index) - self.sum(left_index - 1)


N = int(input())
S = list(map(int, list(input())))

# print(S)
count = sum(S)

cum_sum = CumulativeSum(S)

answer = N
for left in range(N - count + 1):
    right = left + count - 1
    count0 = count - cum_sum.range_sum(left, right)
    # print(left, right, count0)
    answer = min(answer, count0)

print(answer)
