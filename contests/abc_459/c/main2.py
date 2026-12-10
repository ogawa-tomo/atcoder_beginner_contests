# AC
from collections import defaultdict


N, Q = map(int, input().split())

block_num_by_index: defaultdict[int, int] = defaultdict(int)

# grids_by_num[n]: ブロックがn個以上あるマスの数
grids_by_num: defaultdict[int, int] = defaultdict(int)

current = 0
for _ in range(Q):
    q = list(map(int, input().split()))

    if q[0] == 1:
        x = q[1]
        x -= 1
        block_num_by_index[x] += 1

        grids_by_num[block_num_by_index[x]] += 1

        if grids_by_num[current + 1] == N:
            current += 1

    elif q[0] == 2:
        y = q[1]
        y += current
        print(grids_by_num[y])
