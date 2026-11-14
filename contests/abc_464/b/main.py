H, W = map(int, input().split())

grids: list[list[str]] = []
for _ in range(H):
    grids.append(list(input()))

while True:
    all_white = True
    for w in range(W):
        if grids[0][w] != ".":
            all_white = False

    if all_white:
        grids = grids[1:]
        H -= 1
        continue

    all_white = True
    for w in range(W):
        if grids[H - 1][w] != ".":
            all_white = False

    if all_white:
        grids = grids[: H - 1]
        H -= 1
        continue

    all_white = True
    for h in range(H):
        if grids[h][0] != ".":
            all_white = False
    if all_white:
        for h in range(H):
            grids[h] = grids[h][1:]
        W -= 1
        continue

    all_white = True
    for h in range(H):
        if grids[h][W - 1] != ".":
            all_white = False
    if all_white:
        for h in range(H):
            grids[h] = grids[h][: W - 1]
        W -= 1
        continue

    break

for row in grids:
    print("".join(row))
