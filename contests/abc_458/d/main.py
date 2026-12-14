# AC
from collections import defaultdict


class Number:
    def __init__(self, value: int) -> None:
        self.value = value
        self.i = 0
        self.left: Number | None = None
        self.right: Number | None = None

    def __lt__(self, other):
        if not isinstance(other, Number):
            raise
        return self.value < other.value

    def __repr__(self) -> str:
        return str(self.value)


X = int(input())
Q = int(input())

numbers: list[Number] = [Number(X)]
# これをQueryクラスにしただけでTLE
queries: list[tuple[int, int]] = []
for _ in range(Q):
    a, b = map(int, input().split())
    queries.append((a, b))
    num_a = Number(a)
    num_b = Number(b)
    numbers.append(num_a)
    numbers.append(num_b)

numbers.sort()
# print(numbers)
N = len(numbers)

# indice_by_number[n]: 数字nがあるインデックスのリスト（昇順）
indice_by_number: defaultdict[int, list[int]] = defaultdict(list)
for i in range(N):
    number = numbers[i]
    number.i = i
    indice_by_number[number.value].append(i)
    if i > 0:
        left_number = numbers[i - 1]
        number.left = left_number
    if i < N - 1:
        right_number = numbers[i + 1]
        number.right = right_number

mid = N // 2
mid_number = numbers[mid]
queries.reverse()
answers: list[int] = []
for query in queries:
    if mid_number is None:
        raise
    answers.append(mid_number.value)

    number_a_index = indice_by_number[query[0]].pop()
    number_b_index = indice_by_number[query[1]].pop()
    for number_index in [number_a_index, number_b_index]:
        number = numbers[number_index]
        left = number.left
        right = number.right
        if left is not None:
            left.right = right
        if right is not None:
            right.left = left

    mid_i = mid_number.i
    if mid_i <= number_a_index and mid_i <= number_b_index:
        mid_number = mid_number.left
    elif mid_i >= number_a_index and mid_i >= number_b_index:
        mid_number = mid_number.right

answers.reverse()
for answer in answers:
    print(answer)
