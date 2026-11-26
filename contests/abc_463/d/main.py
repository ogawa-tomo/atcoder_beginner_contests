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


class Interval:
    def __init__(self, left: int, right: int) -> None:
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return str((self.left, self.right))


N, K = map(int, input().split())

intervals: list[Interval] = []
for _ in range(N):
    l, r = map(int, input().split())
    interval = Interval(l, r)
    intervals.append(interval)

intervals.sort(key=lambda s: s.right)


# 間隔をx空けつつn個を選ぶ区間スケジューリングが可能か
def schedule_possible(n: int, x: int):
    count = 0
    prev_interval: Interval | None = None
    for interval in intervals:
        if prev_interval is None or prev_interval.right + x <= interval.left:
            prev_interval = interval
            count += 1
            if count == n:
                return True

    return False


# K個を選びつつ空けられる間隔xの最大値
answer = most_right_ok(1, 10**9, lambda x: schedule_possible(K, x))
if answer is not None:
    print(answer)
else:
    print(-1)
