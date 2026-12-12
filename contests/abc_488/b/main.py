S = input()

answer: set[str] = set()
for s in S:
    answer.add(s)
print("".join(list(answer)))
