# TLE
# 解法としては合ってるはずだが…
from typing import Callable


# 二分探索
def most_right_ok(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    ok = min_i - 1
    ng = max_i + 1
    while ng - ok > 1:
        mid = (ok + ng) // 2
        if is_ok(mid):
            ok = mid
        else:
            ng = mid
    if ok < min_i:
        return None
    return ok


# 二分探索
def most_left_ok(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    ok = max_i + 1
    ng = min_i - 1
    while ok - ng > 1:
        mid = (ok + ng) // 2
        if is_ok(mid):
            ok = mid
        else:
            ng = mid
    if ok > max_i:
        return None
    return ok


N, Q = map(int, input().split())
A = list(map(int, input().split()))
A.sort()

max_A = A[-1]

for _ in range(Q):
    x, y = map(int, input().split())

    min_i = most_left_ok(0, N - 1, lambda i: A[i] >= x)

    # 計算量減らすための小細工
    if min_i is None or x + y - 1 < A[min_i]:
        answer = x + y - 1
        print(answer)
        continue

    # x以上でb以下の整数のうち、リストに含まれないものの個数
    def count(b: int):
        if min_i is None:
            raise
        # リストに含まれるものを数える
        if b >= max_A:
            # 計算量減らすための小細工
            included_count = N - min_i
        else:
            max_i = most_right_ok(0, N - 1, lambda i: A[i] <= b)
            if max_i is None:
                included_count = 0
            else:
                included_count = max_i - min_i + 1

        return b - x + 1 - included_count

    answer = most_left_ok(x, 2 * 10**9, lambda i: count(i) >= y)
    print(answer)
