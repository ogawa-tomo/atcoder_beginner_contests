H, W = map(int, input().split())

grids: list[list[str]] = []
for h in range(H):
    s = list(input())
    grids.append(s)

answer = 0
for h1 in range(H):
    for h2 in range(h1, H):
        for w1 in range(W):
            for w2 in range(w1, W):
                ok = True
                h_len = h2 - h1 + 1
                w_len = w2 - w1 + 1
                for h in range(h1, h2 + 1):
                    o_h = h2 - (h - h1)
                    for w in range(w1, w2 + 1):
                        o_w = w2 - (w - w1)
                        if grids[h][w] != grids[o_h][o_w]:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    answer += 1

print(answer)
