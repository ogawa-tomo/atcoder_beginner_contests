class Takahashi:
    def __init__(self, height: int, leave: int) -> None:
        self.height = height
        self.leave = leave

    def __repr__(self) -> str:
        return str((self.height, self.leave))


N = int(input())

takahashis: list[Takahashi] = []
for _ in range(N):
    h, l = map(int, input().split())
    takahashi = Takahashi(h, l)
    takahashis.append(takahashi)

takahashis.sort(key=lambda t: t.height)
Q = int(input())
T = list(map(int, input().split()))

sorted_T = sorted(T)
answer_by_t: dict[int, int] = dict()

for t in sorted_T:
    while takahashis[-1].leave <= t:
        takahashis.pop()
    # print(t, takahashis)
    # print(takahashis[-1].height)
    answer_by_t[t] = takahashis[-1].height

for t in T:
    print(answer_by_t[t])
