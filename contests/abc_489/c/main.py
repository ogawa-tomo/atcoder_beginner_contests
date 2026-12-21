# 方針がそもそも間違ってる
class Cover:
    def __init__(self, left: int, right: int):
        self.left = left
        self.right = right


# 累積和の応用
# 座標ごとに覆われている数のリストを返す
def get_covered_list(covers: list[Cover], length: int):
    # 出席者数の前日比
    x = [0] * (length + 1)
    for cover in covers:
        x[cover.left] += 1
        x[cover.right + 1] -= 1

    # 累積和
    covered_list: list[int] = []
    total = 0
    for i in range(length):
        total += x[i]
        covered_list.append(total)

    return covered_list


# 座標圧縮
class Compress:
    def __init__(self, org_list: list[int]) -> None:
        self.org_list = org_list

        self.duplicate_removed_list = org_list.copy()
        self.duplicate_removed_list = list(set(self.duplicate_removed_list))
        self.duplicate_removed_list.sort()

        # もとの数列の値を与えたとき、何番目に大きい値かを返す辞書
        self.rank_by_num: dict[int, int] = dict()
        for i in range(len(self.duplicate_removed_list)):
            v = self.duplicate_removed_list[i]
            self.rank_by_num[v] = i

        # selc.compressed[i]: もとの数列のi番目が、何番目に大きい値か
        self.compressed: list[int] = []
        for v in self.org_list:
            self.compressed.append(self.rank_by_num[v])


def get_duplicate_removed(org_list: list[int]):
    return Compress(org_list).duplicate_removed_list


def get_compressed(org_list: list[int]):
    return Compress(org_list).compressed


def get_rank_by_num(org_list: list[int]):
    return Compress(org_list).rank_by_num


N, Q = map(int, input().split())

times: list[int] = []
covers: list[Cover] = []
for _ in range(N):
    l, r = map(int, input().split())
    r -= 1
    cover = Cover(l, r)
    covers.append(cover)
    times.append(l)
    times.append(r)

questions: list[tuple[int, int]] = []
for _ in range(Q):
    s, e = map(int, input().split())
    e -= 1
    questions.append((s, e))
    times.append(s)
    times.append(e)

compressed_times = get_rank_by_num(times)

min_time = min(times) - 2
max_time = max(times) + 2

# 空いている時間
covers2: list[Cover] = []
for cover in covers:
    # 使われる前に空いている時間
    left = min_time
    right = cover.left - 1
