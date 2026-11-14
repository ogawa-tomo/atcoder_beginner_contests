# WA
class Day:
    def __init__(self, i: int, x: int, y: int, sunny: bool) -> None:
        self.i = i
        self.x = x
        self.y = y
        self.sunny = sunny
        self.changeable = True  # 変更可能か
        self.profit = 0


T = int(input())

for _ in range(T):
    N = int(input())
    S = input()
    X = list(map(int, input().split()))
    Y = list(map(int, input().split()))

    days_list: list[Day] = []
    days_dict: dict[int, Day] = dict()
    for i in range(N):
        s = S[i]
        sunny = s == "S"
        x = X[i]

        if i == 0:
            y = 0
        else:
            y = Y[i - 1]

        day = Day(i, x, y, sunny)
        days_dict[i] = day
        days_list.append(day)

    for i in range(N):
        if i == 0:
            continue
        day = days_dict[i]
        before_day = days_dict[i - 1]

        # その日を晴れにすることの嬉しさ
        if day.sunny:
            if before_day.sunny:
                profit = day.y - before_day.x  # 前の日をひっくり返す
            else:
                profit = 0  # もともと嬉しさを得てる
        else:
            profit = day.y - day.x
            if before_day.sunny:
                profit -= before_day.x
            if i < N - 1 and days_dict[i + 1].sunny:
                # 次の日が晴れだと、その嬉しさが失われてしまう
                profit -= days_dict[i + 1].y

        day.profit = profit

    days_list.sort(key=lambda d: d.profit, reverse=True)

    # print([day.profit for day in days_dict.values()])

    joy = 0
    for day in days_list:
        if not day.changeable:
            continue
        if day.profit <= 0:
            break
        # print(day.profit)

        if not day.sunny:
            joy -= day.x
            day.sunny = True
        day.changeable = False
        if day.i > 0:
            before_day = days_dict[day.i - 1]
            before_day.changeable = False
            if before_day.sunny:
                joy -= before_day.x
                before_day.sunny = False
        if day.i < N - 1:
            next_day = days_dict[day.i + 1]
            next_day.changeable = False

    # print(joy)

    for i in range(N - 1):
        day = days_dict[i]
        next_day = days_dict[i + 1]

        if not day.sunny and next_day.sunny:
            joy += next_day.y

    print(joy)
