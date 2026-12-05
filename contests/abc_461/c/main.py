class Gem:
    def __init__(self, color: int, value: int) -> None:
        self.color = color
        self.value = value
        self.selected = False

    def __repr__(self) -> str:
        return str((self.color, self.value))


N, K, M = map(int, input().split())

gems: list[Gem] = []
for _ in range(N):
    c, v = map(int, input().split())
    gem = Gem(c, v)
    gems.append(gem)

gems.sort(key=lambda g: g.value, reverse=True)

answer = 0
selected_gems_num = 0
selected_colors: set[int] = set()
for gem in gems:
    if len(selected_colors) >= M:
        break
    if gem.color in selected_colors:
        continue
    gem.selected = True
    selected_colors.add(gem.color)
    selected_gems_num += 1
    answer += gem.value

for gem in gems:
    if selected_gems_num >= K:
        break
    if gem.selected:
        continue
    gem.selected = True
    selected_gems_num += 1
    answer += gem.value

print(answer)
