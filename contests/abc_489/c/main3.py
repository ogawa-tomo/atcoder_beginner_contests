# AC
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


def left_ok_count(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    i = most_right_ok(min_i, max_i, is_ok)
    if i is None:
        return 0
    return i - min_i + 1


def right_ok_count(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    i = most_left_ok(min_i, max_i, is_ok)
    if i is None:
        return 0
    return max_i - i + 1


class Room:
    def __init__(self, left: int, right: int) -> None:
        self.left = left
        self.right = right


N, Q = map(int, input().split())

rooms: list[Room] = []
rooms2: list[Room] = []
for _ in range(N):
    l, r = map(int, input().split())
    r -= 1
    room = Room(l, r)
    rooms.append(room)
    rooms2.append(room)


rooms.sort(key=lambda r: r.left)  # 開始がはやい順
rooms2.sort(key=lambda r: r.right)  # 終了がはやい順
for _ in range(Q):
    s, e = map(int, input().split())
    e -= 1

    # sまでに終了している部屋の数
    answer1 = left_ok_count(0, N - 1, lambda i: rooms2[i].right < s)
    # eよりあとに開始している部屋の数
    answer2 = right_ok_count(0, N - 1, lambda i: e < rooms[i].left)

    print(answer1 + answer2)
