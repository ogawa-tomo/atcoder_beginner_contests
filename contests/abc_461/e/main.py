# 最終的に塗られているマスの個数を数えただけ
class BlackQuery:
    def __init__(self, row: int) -> None:
        self.row = row


class WhiteQuery:
    def __init__(self, column: int) -> None:
        self.column = column


N, Q = map(int, input().split())

queries: list[BlackQuery | WhiteQuery] = []
for _ in range(Q):
    q = list(map(int, input().split()))
    if q[0] == 1:
        r = q[1]
        r -= 1
        query = BlackQuery(r)
        queries.append(query)

    elif q[0] == 2:
        c = q[1]
        c -= 1
        query = WhiteQuery(c)
        queries.append(query)

queries.reverse()

answer = 0
black_rows: set[int] = set()
white_columns: set[int] = set()
for query in queries:
    if isinstance(query, BlackQuery):
        row = query.row
        if row in black_rows:
            continue
        black_rows.add(row)
        answer += N - len(white_columns)
    else:
        column = query.column
        white_columns.add(column)

print(answer)
