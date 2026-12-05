N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

for i in range(N):
    ax = A[i] - 1
    kikori = B[ax] - 1
    if i != kikori:
        print("No")
        exit()

print("Yes")
