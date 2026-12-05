from collections import defaultdict
import math


class Person:
    def __init__(self, left: int, right: int) -> None:
        self.left = left
        self.right = right


N, D = map(int, input().split())

people: list[Person] = []
# start_people_by_t[t]: 時刻tに館に入る人
# end_people_by_t[t]: 時刻tに館を出る人
start_people_by_t: defaultdict[int, list[Person]] = defaultdict(list)
end_people_by_t: defaultdict[int, list[Person]] = defaultdict(list)
for _ in range(N):
    s, t = map(int, input().split())
    person = Person(s, t)
    people.append(person)
    start_people_by_t[s].append(person)
    end_people_by_t[t].append(person)

# まず、1から1+Dにずっといる人を探す
current = 0
for person in people:
    if person.left <= 1 and 1 + D <= person.right:
        current += 1

answer = math.comb(current, 2)

for start in range(2, 2 * 10**6):
    end = start + D

    prev_start = start - 1
    prev_end = end - 1

    # 減る
    end_people = end_people_by_t[prev_end]
    for person in end_people:
        if person.left <= prev_start:
            current -= 1

    # 増える
    start_people = start_people_by_t[start]
    for person in start_people:
        if person.right >= end:
            current += 1

    answer += math.comb(current, 2)

print(answer)
