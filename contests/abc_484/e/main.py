import sys
from typing import Callable


# 二分探索
def most_right_ok(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    ok = min_i - 1
    ng = max_i + 1
    while ng - ok > 1:
        mid = (ok + ng) // 2
        if is_ok(mid):
            ok = mid
        else:
            ng = mid
    if ok < min_i:
        return None
    return ok


# 二分探索
def most_left_ok(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    ok = max_i + 1
    ng = min_i - 1
    while ok - ng > 1:
        mid = (ok + ng) // 2
        if is_ok(mid):
            ok = mid
        else:
            ng = mid
    if ok > max_i:
        return None
    return ok


def left_ok_count(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    i = most_right_ok(min_i, max_i, is_ok)
    if i is None:
        return 0
    return i - min_i + 1


def right_ok_count(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    i = most_left_ok(min_i, max_i, is_ok)
    if i is None:
        return 0
    return max_i - i + 1


class Cell:
    def __init__(self, start_index: int, end_index: int) -> None:
        self.min_value = 0
        self.max_value = 0
        self.sum_value = 0
        self.start_index = start_index
        self.end_index = end_index
        self.lower_left_cell: Cell | None = None
        self.lower_right_cell: Cell | None = None
        self.upper_cell: Cell | None = None

    def __repr__(self) -> str:
        return str((self.start_index, self.end_index))


class Query:
    def __init__(self, start_index: int, end_index: int, cell: Cell, func: str) -> None:
        self.start_index = start_index
        self.end_index = end_index
        self.cell = cell
        self.func = func


# セグメント木
# スタックで管理するバージョン
class SegmentTree:
    def __init__(self, init_list: list[int]):
        self.length = len(init_list)
        self.cells: list[Cell] = []
        self.size = 1
        pow_num = 0
        while True:
            if 2**pow_num < self.length:
                pow_num += 1
            else:
                cells_length = 2**pow_num
                break
        while self.size < cells_length * 2:
            cells: list[Cell] = []
            for i in range(self.size):
                start_index = (cells_length // self.size) * i
                end_index = (cells_length // self.size) * (i + 1) - 1
                cells.append(Cell(start_index, end_index))
            self.cells.extend(cells)
            self.size *= 2
        self.size //= 2
        for i, cell in enumerate(self.cells):
            if i < self.size - 1:
                cell.lower_left_cell = self.cells[i * 2 + 1]
                cell.lower_right_cell = self.cells[i * 2 + 2]
            if i > 0:
                cell.upper_cell = self.cells[(i - 1) // 2]

        for i in range(self.length):
            self.update(i, init_list[i])

        self.answer = 0

    def __repr__(self):
        return str(self.cells)

    def find_cell(self, index: int):
        return self.cells[index + self.size - 1]

    def value(self, index):
        return self.find_cell(index).min_value

    def update(self, index: int, value: int):
        if index >= self.length:
            raise
        cell = self.find_cell(index)
        cell.max_value = value
        cell.min_value = value
        cell.sum_value = value
        while cell.upper_cell is not None:
            cell = cell.upper_cell
            lower_left_cell = cell.lower_left_cell
            lower_right_cell = cell.lower_right_cell
            if lower_left_cell is None or lower_right_cell is None:
                raise
            cell.max_value = max(lower_left_cell.max_value, lower_right_cell.max_value)
            cell.min_value = min(lower_left_cell.min_value, lower_right_cell.min_value)
            cell.sum_value = lower_left_cell.sum_value + lower_right_cell.sum_value

    def add(self, index: int, value: int):
        self.update(index, self.value(index) + value)

    def range_max(self, start_index: int, end_index: int):
        query = Query(start_index, end_index, self.cells[0], "max")
        return self.query(query)

    def range_min(self, start_index: int, end_index: int):
        query = Query(start_index, end_index, self.cells[0], "min")
        return self.query(query)

    def range_sum(self, start_index: int, end_index: int):
        query = Query(start_index, end_index, self.cells[0], "sum")
        return self.query(query)

    def query(self, first_query: Query) -> int:
        match first_query.func:
            case "max":
                self.answer = -sys.maxsize
            case "min":
                self.answer = sys.maxsize
            case "sum":
                self.answer = 0
            case _:
                raise

        def set_answer(value: int):
            match func:
                case "max":
                    self.answer = max(self.answer, value)
                case "min":
                    self.answer = min(self.answer, value)
                case "sum":
                    self.answer += value
                case _:
                    raise

        stack: list[Query] = []
        stack.append(first_query)
        while stack:
            query = stack.pop()
            start_index = query.start_index
            end_index = query.end_index
            cell = query.cell
            func = query.func

            if start_index < 0 or self.length <= end_index:
                raise

            if end_index < cell.start_index or cell.end_index < start_index:
                continue

            if cell.start_index == start_index and end_index == cell.end_index:
                match func:
                    case "max":
                        set_answer(cell.max_value)
                    case "min":
                        set_answer(cell.min_value)
                    case "sum":
                        set_answer(cell.sum_value)
                continue

            # 左下
            lower_left_cell = cell.lower_left_cell
            if lower_left_cell is not None and start_index <= lower_left_cell.end_index:
                query = Query(
                    start_index,
                    min(lower_left_cell.end_index, end_index),
                    lower_left_cell,
                    func,
                )
                stack.append(query)

            # 右下
            lower_right_cell = cell.lower_right_cell
            if (
                lower_right_cell is not None
                and lower_right_cell.start_index <= end_index
            ):
                query = Query(
                    max(start_index, lower_right_cell.start_index),
                    end_index,
                    lower_right_cell,
                    func,
                )
                stack.append(query)

        return self.answer


# 累積和
class CumulativeSum:
    def __init__(self, _list: list[int]):
        self._list = _list
        self.length = len(_list)
        total = 0
        self.cumulative_sum_list: list[int] = []
        for elem in self._list:
            total += elem
            self.cumulative_sum_list.append(total)

    def sum(self, index: int):
        if index == -1:
            return 0
        return self.cumulative_sum_list[index]

    def range_sum(self, left_index: int, right_index: int):
        if left_index < 0 or self.length <= right_index or right_index < left_index:
            raise
        return self.sum(right_index) - self.sum(left_index - 1)


# 座標圧縮
class Compress:
    def __init__(self, org_list: list[int]) -> None:
        self.compressed = sorted(list(set(org_list)))
        self.length = len(self.compressed)
        self.rank_by_value: dict[int, int] = dict()
        for i in range(len(self.compressed)):
            v = self.compressed[i]
            self.rank_by_value[v] = i

    # i位の値
    def from_rank(self, i):
        return self.compressed[i]

    # vの順位
    def to_rank(self, v):
        return self.rank_by_value[v]

    # 値がx以上になる最小の順位
    def min_rank_gte(self, x: int):
        return most_left_ok(0, self.length - 1, lambda i: self.compressed[i] >= x)

    # 値がx以下になる最大の順位
    def max_rank_lte(self, x: int):
        return most_right_ok(0, self.length - 1, lambda i: self.compressed[i] <= x)


N, L, R = map(int, input().split())
A = list(map(int, input().split()))

cum_sum = CumulativeSum(A)
S = cum_sum.cumulative_sum_list

cp = Compress(S)

# tree.value(x): 区間和としてx（座標圧縮後）が登場した回数
tree = SegmentTree([0] * cp.length)

answer = 0
for s in S:
    if L <= s <= R:
        answer += 1
    # これまでの総和s'の中で、s - R <= s' <= s - Lとなるものの数
    min_rank = cp.min_rank_gte(s - R)
    max_rank = cp.max_rank_lte(s - L)
    if min_rank is not None and max_rank is not None:
        answer += tree.range_sum(min_rank, max_rank)
    tree.add(cp.to_rank(s), 1)

print(answer)
