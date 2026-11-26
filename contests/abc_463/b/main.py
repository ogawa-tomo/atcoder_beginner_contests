N_, X = input().split()
N = int(N_)


d = {
    "A": 0,
    "B": 1,
    "C": 2,
    "D": 3,
    "E": 4,
}
for _ in range(N):
    S = input()
    if S[d[X]] == "o":
        print("Yes")
        exit()

print("No")
