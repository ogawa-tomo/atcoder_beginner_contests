# AC
# コンテスト時提出コード
from collections import defaultdict


N, K = map(int, input().split())
S = list(input())

# d[k]: Kで割った余りがkのインデックスのうち、点灯しているもの
d: defaultdict[int, list[int]] = defaultdict(list)

for i in range(N):
    k = i % K
    s = S[i]
    if s == "o":
        d[k].append(i)

# print(d)

answer = 0
for k in range(K):
    indice = d[k]
    prev: int | None = None
    for i in indice:
        if prev is None or prev != i - K:
            answer += 1
        prev = i
print(answer)
