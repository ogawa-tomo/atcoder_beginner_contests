# AC
# なんでTLEしないかちゃんと説明できないけど
from collections import defaultdict


N, Q = map(int, input().split())

block_num_by_index: defaultdict[int, int] = defaultdict(int)

# grids_by_num[n]: ブロックがn個あるマスの数
grids_by_num: defaultdict[int, int] = defaultdict(int)
grids_by_num[0] = N
# 積まれているブロックの個数が存在するか
nums: set[int] = set()
nums.add(0)

current = 0
for _ in range(Q):
    q = list(map(int, input().split()))

    if q[0] == 1:
        x = q[1]
        x -= 1
        before = block_num_by_index[x]
        block_num_by_index[x] += 1
        after = block_num_by_index[x]

        grids_by_num[before] -= 1
        if grids_by_num[before] == 0:
            nums.remove(before)
        grids_by_num[after] += 1
        if grids_by_num[after] == 1:
            nums.add(after)
        if grids_by_num[current] == 0:
            current += 1

    elif q[0] == 2:
        y = q[1]
        y += current

        # print(block_num_by_index)
        # print(blocks_by_num)
        answer = 0
        for n in nums:
            if n >= y:
                answer += grids_by_num[n]
        print(answer)
