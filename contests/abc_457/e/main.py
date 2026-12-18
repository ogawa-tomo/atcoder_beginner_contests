import sys
from collections import defaultdict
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


class Cover:
    def __init__(self, left: int, right: int):
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return str((self.left, self.right))


N, M = map(int, input().split())

covers_starts: defaultdict[int, list[Cover]] = defaultdict(list)
covers_ends: defaultdict[int, list[Cover]] = defaultdict(list)
for _ in range(M):
    l, r = map(int, input().split())
    l -= 1
    r -= 1
    cover = Cover(l, r)
    covers_starts[l].append(cover)
    covers_ends[r].append(cover)

for l in covers_starts:
    covers_starts[l].sort(key=lambda c: c.right)
for r in covers_ends:
    covers_ends[r].sort(key=lambda c: c.left)

# min_r_by_left[left]: 左端がleft以上であるような布の右端の最小値
min_r_by_left = [sys.maxsize] * N
if covers_starts[N - 1]:
    min_r_by_left[N - 1] = covers_starts[N - 1][0].right
for left in range(N - 2, -1, -1):
    if covers_starts[left]:
        min_r_by_left[left] = min(covers_starts[left][0].right, min_r_by_left[left + 1])
    else:
        min_r_by_left[left] = min_r_by_left[left + 1]


Q = int(input())
for _ in range(Q):
    s, t = map(int, input().split())
    s -= 1
    t -= 1

    covers_starts_s = covers_starts[s]
    if not covers_starts_s:
        print("No")
        continue

    left_length = len(covers_starts_s)
    left_index = most_right_ok(
        0, left_length - 1, lambda i: covers_starts_s[i].right <= t
    )
    if left_index is None:
        print("No")
        continue
    left = covers_starts_s[left_index]

    if left.right == t:
        if left_index > 0:
            print("Yes")
            continue
        if s <= N - 2 and min_r_by_left[s + 1] <= t:
            print("Yes")
            continue

    covers_ends_t = covers_ends[t]
    if not covers_ends_t:
        print("No")
        continue

    right_length = len(covers_ends_t)
    right_index = most_left_ok(
        0, right_length - 1, lambda i: covers_ends_t[i].left >= s
    )
    if right_index is None:
        print("No")
        continue
    right = covers_ends_t[right_index]

    # print(s, t)
    # print(left, right)
    if left != right and right.left <= left.right + 1:
        print("Yes")
    else:
        print("No")
