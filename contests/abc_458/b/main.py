H, W = map(int, input().split())

answer: list[list[int]] = []
for h in range(H):
    row: list[int] = []
    for w in range(W):
        dhs = [1, 0, -1, 0]
        dws = [0, 1, 0, -1]
        count = 0
        for k in range(4):
            dh = dhs[k]
            dw = dws[k]
            hh = h + dh
            ww = w + dw
            if 0 <= hh < H and 0 <= ww < W:
                count += 1

        row.append(count)
    answer.append(row)

for row in answer:
    print(*row)
