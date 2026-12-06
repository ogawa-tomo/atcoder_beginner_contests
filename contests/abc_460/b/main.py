T = int(input())

for _ in range(T):
    x1, y1, r1, x2, y2, r2 = map(int, input().split())
    dd = (x1 - x2) ** 2 + (y1 - y2) ** 2

    if (
        dd > (r1 + r2) ** 2
        or (r2 > r1 and dd < (r2 - r1) ** 2)
        or (r1 > r2 and dd < (r1 - r2) ** 2)
    ):
        print("No")
    else:
        print("Yes")
