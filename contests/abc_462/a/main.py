S = input()

numbers: list[str] = []
for i in range(10):
    numbers.append(str(i))
answer = ""
for s in S:
    if s in numbers:
        answer += s

print(answer)
