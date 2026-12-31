class Query:
    def __init__(self, a: int, b: int) -> None:
        self.a = a
        self.b = b


N = int(input())

queries: list[Query] = []
for _ in range(N):
    a, b = map(int, input().split())
    query = Query(a, b - 1)
    queries.append(query)

M = int(input())

# (5, 3, r) 5文字で、3文字目がr
strings: set[tuple[int, int, str]] = set()
S: list[str] = []
for _ in range(M):
    s = input()
    S.append(s)
    for i in range(len(s)):
        strings.add((len(s), i, s[i]))

for s in S:
    if len(s) != N:
        print("No")
        continue
    ok = True
    for i in range(N):
        # i本目の肋骨
        q = queries[i]
        if (q.a, q.b, s[i]) not in strings:
            ok = False
            break
    if ok:
        print("Yes")
    else:
        print("No")
