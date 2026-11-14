from collections import defaultdict


class Change:
    def __init__(self, a: int, d: int, b: int) -> None:
        self.a = a
        self.d = d
        self.b = b


N, M = map(int, input().split())

changes_by_day: dict[int, list[Change]] = defaultdict(list)
num_by_color: defaultdict[int, int] = defaultdict(int)
colors_num = 0
for _ in range(N):
    a, d, b = map(int, input().split())
    change = Change(a, d, b)
    changes_by_day[d].append(change)
    num_by_color[a] += 1
    if num_by_color[a] == 1:
        colors_num += 1


for day in range(1, M + 1):
    changes = changes_by_day[day]
    for change in changes:
        num_by_color[change.a] -= 1
        if num_by_color[change.a] == 0:
            colors_num -= 1
        num_by_color[change.b] += 1
        if num_by_color[change.b] == 1:
            colors_num += 1
    print(colors_num)
