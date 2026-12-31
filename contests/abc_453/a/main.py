N = int(input())
S = list(input())

S.reverse()
while S and S[-1] == "o":
    S.pop()

S.reverse()
print("".join(S))
