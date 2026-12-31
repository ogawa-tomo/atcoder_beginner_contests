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


alphabets = "abcdefghijklmnopqrstuvwxyz"
# indice_by_s[s]: sが登場するインデックス
indice_by_s: defaultdict[str, list[int]] = defaultdict(list)

S = input()
T = input()
N = len(S)

for i in range(N):
    s = S[i]
    indice_by_s[s].append(i)
# print(indice_by_s)

# Tを含む部分文字列の数
count = 0
for i in range(N):
    # Sのi文字目からはじまる部分文字列を調べる
    min_i = i - 1
    ok = True
    for t in T:
        indice = indice_by_s[t]
        length = len(indice)
        ii = most_left_ok(0, length - 1, lambda i: indice[i] > min_i)
        if ii is None:
            ok = False
            break
        # print(t, ii, indice)
        min_i = indice[ii]

    if ok:
        # print(i, min_i)
        count += N - min_i

answer = N * (N + 1) // 2
answer -= count
print(answer)
