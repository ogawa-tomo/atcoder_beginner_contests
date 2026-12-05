class Point:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y


N = int(input())

points: list[Point] = []
for _ in range(N):
    x, y = map(int, input().split())
    point = Point(x, y)
    points.append(point)

points.sort(key=lambda p: p.x)

answer = 0
current_y: int | None = None
for point in points:
    if current_y is None or point.y < current_y:
        current_y = point.y
        answer += 1

print(answer)
