X = int(input())
S = "HelloWorld"
answer: list[str] = []
for i in range(len(S)):
    if i == X - 1:
        continue
    answer.append(S[i])

print("".join(answer))
