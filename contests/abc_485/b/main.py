N, M = map(int, input().split())

S: list[str] = []
for _ in range(N):
    s = input()
    S.append(s)

for i in range(N):
    s = S[i]
    all_ng = True
    for ss in s:
        if ss != "x":
            all_ng = False
            break
    if all_ng:
        print("Faucet", i + 1)
        exit()

s = S[0]
for i in range(M):
    ss = s[i]
    if ss == "x":
        print("Drain", i + 1)
        exit()

raise
