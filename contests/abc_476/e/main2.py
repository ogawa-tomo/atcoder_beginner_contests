# スタック管理でもやっぱりTLEだが、若干マシかも
import sys


class Value:
    def __init__(self, i: int, value: int) -> None:
        self.i = i
        self.value = value

    def __lt__(self, other):
        if not isinstance(other, Value):
            raise
        return self.value < other.value


class Cell:
    def __init__(self, start_index: int, end_index: int) -> None:
        self.min_value = Value(0, 0)
        self.max_value = Value(0, 0)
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


# スタックで管理
class SegmentTree:
    def __init__(self, init_list: list[Value]):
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

        self.answer = Value(0, 0)

    def __repr__(self):
        return str(self.cells)

    def find_cell(self, index: int):
        return self.cells[index + self.size - 1]

    def value(self, index):
        return self.find_cell(index).min_value

    def update(self, index: int, value: Value):
        if index >= self.length:
            raise
        cell = self.find_cell(index)
        cell.max_value = value
        cell.min_value = value
        while cell.upper_cell is not None:
            cell = cell.upper_cell
            lower_left_cell = cell.lower_left_cell
            lower_right_cell = cell.lower_right_cell
            if lower_left_cell is None or lower_right_cell is None:
                raise
            cell.max_value = max(lower_left_cell.max_value, lower_right_cell.max_value)
            cell.min_value = min(lower_left_cell.min_value, lower_right_cell.min_value)

    def range_max(self, start_index: int, end_index: int):
        query = Query(start_index, end_index, self.cells[0], "max")
        return self.query(query)

    def range_min(self, start_index: int, end_index: int):
        query = Query(start_index, end_index, self.cells[0], "min")
        return self.query(query)

    def range_sum(self, start_index: int, end_index: int):
        query = Query(start_index, end_index, self.cells[0], "sum")
        return self.query(query)

    def query(self, first_query: Query) -> Value:
        match first_query.func:
            case "max":
                self.answer = Value(0, -sys.maxsize)
            case "min":
                self.answer = Value(0, sys.maxsize)
            case _:
                raise

        def set_answer(value: Value):
            match func:
                case "max":
                    self.answer = max(self.answer, value)
                case "min":
                    self.answer = min(self.answer, value)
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


N, M = map(int, input().split())
P = list(map(int, input().split()))

values: list[Value] = []
for i in range(N):
    p = P[i]
    value = Value(i, p)
    values.append(value)

tree = SegmentTree(values)

for _ in range(M):
    left, right = map(int, input().split())
    left -= 1
    right -= 1

    max_value = tree.range_max(left, right)
    min_value = tree.range_min(left, right)

    tree.update(min_value.i, Value(min_value.i, max_value.value))
    tree.update(max_value.i, Value(max_value.i, min_value.value))

answers: list[int] = []
for i in range(N):
    answers.append(tree.find_cell(i).min_value.value)
print(*answers)
