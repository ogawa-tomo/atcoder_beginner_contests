A, B = map(int, input().split())

if B >= 2 * A:
    print(-1)
else:
    v = 0
    i = 0
    while True:
        v += A * ((1 / 2) ** i)
        i += 1
        if v >= B:
            break
    print(i)
