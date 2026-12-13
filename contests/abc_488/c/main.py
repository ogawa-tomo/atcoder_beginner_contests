# AC
# コンテスト提出
N = int(input())
S = list(map(int, list(input())))

# print(S)
count = 0
for s in S:
    count += s

count0 = 0
for i in range(count):
    if S[i] == 0:
        count0 += 1

answer = count0
# print(count0)
for i in range(1, N - count + 1):
    left = i
    right = i + count - 1
    if S[left - 1] == 0:
        count0 -= 1
    if S[right] == 0:
        count0 += 1
    # print(left, right, count0)
    answer = min(answer, count0)

print(answer)
