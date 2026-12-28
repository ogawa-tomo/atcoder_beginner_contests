from collections import defaultdict


class Data:
    def __init__(self, x: int, value: int) -> None:
        self.x = x
        self.value = value


N, K = map(int, input().split())
A = list(map(int, input().split()))

# d[x]: xを選んだとき消せる数
d: defaultdict[int, int] = defaultdict(int)
for a in A:
    d[a] += a

data_list: list[Data] = []
for x in d:
    value = d[x]
    data = Data(x, value)
    data_list.append(data)

data_list.sort(key=lambda d: d.value)

answer = sum(A)
for _ in range(K):
    if not data_list:
        break
    data = data_list.pop()
    answer -= data.value

print(answer)
