H, W = map(int, input().split())

grids: list[list[str]] = []
for h in range(H):
    row: list[str] = []
    for w in range(W):
        if h == 0 or h == H - 1 or w == 0 or w == W - 1:
            grid = "#"
        else:
            grid = "."
        row.append(grid)
    grids.append(row)

for row in grids:
    print("".join(row))
