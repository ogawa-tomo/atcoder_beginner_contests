N, M = map(int, input().split())

combinations: set[tuple[int, int]] = set()
for _ in range(M):
    a, b = map(int, input().split())
    combination = (min(a, b), max(a, b))
    combinations.add(combination)

print(len(combinations))
