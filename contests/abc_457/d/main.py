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


N, K = map(int, input().split())
A = list(map(int, input().split()))


# 最小値をxにすることが可能か
def is_ok(x: int):
    count = 0  # 操作回数
    for i in range(1, N + 1):
        a = A[i - 1]
        if a < x:
            q = (x - a) // i
            r = (x - a) % i
            count += q
            if r != 0:
                count += 1

            if count > K:
                return False

    return True


answer = most_right_ok(1, A[0] + K, is_ok)
print(answer)
