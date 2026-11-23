class Band:
    def __init__(self, left: int, right: int) -> None:
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return str((self.left, self.right))


band_by_index: dict[int, Band] = dict()
N = int(input())
C = list(map(int, input().split()))

i = 0
while i < N:
    c = C[i]
    left = i
    while i < N - 1 and C[i + 1] == c:
        i += 1
    right = i
    band = Band(left, right)
    for i in range(left, right + 1):
        band_by_index[i] = band
    i += 1

# print(band_by_index)

answers: list[int] = []
for i in range(N):
    band = band_by_index[i]
    if band.left == 0:
        answer = band.right - i + 1
    elif band.right == N - 1:
        answer = i - band.left + 1
    else:
        answer = min(band.right - i + 1, i - band.left + 1)

    answers.append(answer)

print(*answers)
