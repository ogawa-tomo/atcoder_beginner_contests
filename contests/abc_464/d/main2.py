# AC
class Day:
    def __init__(self, is_sunny: bool, reverse_cost: int, joy: int) -> None:
        self.is_sunny = is_sunny
        self.reverse_cost = reverse_cost
        self.joy = joy


T = int(input())

for _ in range(T):
    N = int(input())
    S = input()
    X = list(map(int, input().split()))
    Y = list(map(int, input().split()))

    days: list[Day] = []
    for i in range(N):
        s = S[i]
        x = X[i]
        is_sunny = s == "S"
        if i == 0:
            y = 0
        else:
            y = Y[i - 1]

        day = Day(is_sunny, x, y)
        days.append(day)

    # dp_s[i]: i日目が晴れだったときの嬉しさの最大値
    dp_s = [0] * N
    # dp_r[i]: i日目が雨だったときの嬉しさの最大値
    dp_r = [0] * N

    for i in range(N):
        day = days[i]
        if i == 0:
            # 晴れで終わるときの喜びの最大値
            joy = 0
            if not day.is_sunny:
                joy -= day.reverse_cost
            dp_s[i] = joy

            # 雨で終わるときの喜びの最大値
            joy = 0
            if day.is_sunny:
                joy -= day.reverse_cost
            dp_r[i] = joy

            continue

        # 晴れで終わるときの喜びの最大値
        from_s_joy = dp_s[i - 1]
        from_r_joy = dp_r[i - 1] + day.joy
        joy = max(from_s_joy, from_r_joy)
        if not day.is_sunny:
            joy -= day.reverse_cost
        dp_s[i] = joy

        # 雨で終わるときの喜びの最大値
        from_s_joy = dp_s[i - 1]
        from_r_joy = dp_r[i - 1]
        joy = max(from_s_joy, from_r_joy)
        if day.is_sunny:
            joy -= day.reverse_cost
        dp_r[i] = joy

    print(max(dp_s[N - 1], dp_r[N - 1]))
