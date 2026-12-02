N = int(input())
S = input()

d = {
    "A": "Alpha",
    "B": "Bravo",
    "C": "Charlie",
}

answer: list[str] = []
for s in S:
    answer.append(d[s])

print(*answer)
