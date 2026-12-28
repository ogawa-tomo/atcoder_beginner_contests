class Card:
    def __init__(self, num: int) -> None:
        self.num = num
        self.below: Card | None = None
        self.above: Card | None = None


N, Q = map(int, input().split())

cards = [Card(n) for n in range(N)]
for _ in range(Q):
    c, p = map(int, input().split())
    c -= 1
    p -= 1
    card_c = cards[c]
    card_p = cards[p]

    below_card = card_c.below
    if below_card:
        below_card.above = None
    card_c.below = card_p
    card_p.above = card_c


answers: list[int] = [0] * N
for card in cards:
    if card.below is not None:
        continue

    count = 1
    above_card = card.above
    while above_card:
        count += 1
        above_card = above_card.above

    answers[card.num] = count

print(*answers)
