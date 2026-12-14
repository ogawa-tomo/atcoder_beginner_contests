# AC
import heapq

X = int(input())
Q = int(input())

q1: list[int] = [X]  # 大きい半分
q2: list[int] = []  # 小さい半分、負の値を入れる

med = X
for _ in range(Q):
    a, b = map(int, input().split())

    if a >= med and b >= med:
        heapq.heappush(q1, a)
        heapq.heappush(q1, b)
        x = heapq.heappop(q1)
        heapq.heappush(q2, -x)
    elif a <= med and b <= med:
        heapq.heappush(q2, -a)
        heapq.heappush(q2, -b)
        x = heapq.heappop(q2)
        heapq.heappush(q1, -x)
    else:
        large = max(a, b)
        small = min(a, b)
        heapq.heappush(q1, large)
        heapq.heappush(q2, -small)

    med = q1[0]
    print(med)
