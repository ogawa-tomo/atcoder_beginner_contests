from collections import defaultdict


class Point:
    def __init__(self, r: int, c: int) -> None:
        self.r = r
        self.c = c
        self.ok = False  # 黒く塗られたか

    def __eq__(self, other) -> bool:
        if not isinstance(other, Point):
            raise
        return self.r == other.r and self.c == other.c

    def __hash__(self) -> int:
        return hash((self.r, self.c))

    def __lt__(self, other) -> bool:
        if not isinstance(other, Point):
            raise
        if self.r == other.r:
            return self.c < other.c
        return self.r < other.r


N, M = map(int, input().split())


S: list[Point] = []
for _ in range(N):
    sr, sc = map(int, input().split())
    s = Point(sr, sc)
    S.append(s)

S.sort()

# V1: 一番左上のSからのベクトル
V1: list[Point] = []
s = S[0]
for i in range(1, N):
    st = S[i]
    v = Point(st.r - s.r, st.c - s.c)
    V1.append(v)
# V2: 一番右下のSからのベクトル
V2: list[Point] = []
s = S[N - 1]
for i in range(N - 1):
    st = S[i]
    v = Point(st.r - s.r, st.c - s.c)
    V2.append(v)


T: list[Point] = []
T_set: set[Point] = set()
for _ in range(M):
    tr, tc = map(int, input().split())
    t = Point(tr, tc)
    T.append(t)
    T_set.add(t)

T.sort()
# 黒く塗られたか
ok_by_t: defaultdict[Point, bool] = defaultdict(bool)


ok_count = 0
# 一番左上から埋めていく
t = T[0]  # 一番左上
first = t
ok_by_t[t] = True
for v1 in V1:
    to_point = Point(t.r + v1.r, t.c + v1.c)
    if to_point not in T_set:
        print(-1)
        exit()
    ok_by_t[to_point] = True

# 一番右下からも埋める
t = T[M - 1]
second = t
ok_by_t[t] = True
for v2 in V2:
    to_point = Point(t.r + v2.r, t.c + v2.c)
    if to_point not in T_set:
        print(-1)
        exit()
    ok_by_t[to_point] = True

for t in T:
    if not ok_by_t[t]:
        print(-1)
        exit()
print(2)
print(first.r - S[0].r, first.c - S[0].c)
print(second.r - S[N - 1].r, second.c - S[N - 1].c)
