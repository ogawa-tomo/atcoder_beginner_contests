N, M = map(int, input().split())
F = list(map(int, input().split()))

count = set(F)

if len(count) == N:
    print("Yes")
else:
    print("No")

for i in range(1, M + 1):
    if i not in F:
        print("No")
        exit()
print("Yes")
