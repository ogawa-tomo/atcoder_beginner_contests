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
S = list(input())

A_emerged = False
B_emerged = False
C_emerged = False
# print(S)
while S and ((not A_emerged) or (not B_emerged) or (not C_emerged)):
    s = S.pop()
    if s == "A":
        A_emerged = True
    elif s == "B":
        B_emerged = True
    elif s == "C":
        C_emerged = True

# print(S)
S.reverse()
A_emerged = False
B_emerged = False
C_emerged = False
while S and ((not A_emerged) or (not B_emerged) or (not C_emerged)):
    s = S.pop()
    if s == "A":
        A_emerged = True
    elif s == "B":
        B_emerged = True
    elif s == "C":
        C_emerged = True
S.reverse()
# print(S)

if not S:
    print(0)
    exit()

A_list: list[int] = []
B_list: list[int] = []
C_list: list[int] = []

for s in S:
    if s == "A":
        a = 1
        b = 0
        c = 0

    elif s == "B":
        a = 0
        b = 1
        c = 0
    elif s == "C":
        a = 0
        b = 0
        c = 1
    else:
        raise
    A_list.append(a)
    B_list.append(b)
    C_list.append(c)

# print(A_list)
# print(B_list)
# print(C_list)


cum_sum_A = CumulativeSum(A_list)
cum_sum_B = CumulativeSum(B_list)
cum_sum_C = CumulativeSum(C_list)
answer = 0
length = len(S)

for i in range(length):
    most_left_A = most_left_ok(i, length - 1, lambda k: cum_sum_A.range_sum(i, k) > 0)
    most_left_B = most_left_ok(i, length - 1, lambda k: cum_sum_B.range_sum(i, k) > 0)
    most_left_C = most_left_ok(i, length - 1, lambda k: cum_sum_C.range_sum(i, k) > 0)
    # print(i, most_left_A, most_left_B, most_left_C)

    if most_left_A is None or most_left_B is None or most_left_C is None:
        break
    most_left = max(most_left_A, most_left_B, most_left_C)

    answer += length - most_left

print(answer)
