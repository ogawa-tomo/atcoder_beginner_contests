# WA
T = int(input())

for _ in range(T):
    A, B, X, Y = map(int, input().split())

    X = abs(X)
    Y = abs(Y)

    min_AB = min(A, B)

    min_XY = min(X, Y)

    answer = min_AB * min_XY * 2

    if min_XY == X:
        y_diff = abs(Y - min_XY)
        # 縦方向にy_diff移動
        # 縦なのでBはじまり
        answer += B * ((y_diff + 1) // 2)
        answer += A * (y_diff // 2)

    else:
        x_diff = abs(X - min_XY)
        answer += A * ((x_diff + 1) // 2)
        answer += B * (x_diff // 2)

    print(answer)
