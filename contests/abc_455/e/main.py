from collections import defaultdict
import math


def get_cumulative_sum_list(_list: list[int]):
    result: list[int] = []
    total = 0
    for elem in _list:
        total += elem
        result.append(total)
    return result


N = int(input())
S = input()

A: list[int] = []
B: list[int] = []
C: list[int] = []
for i in range(N):
    s = S[i]
    a = 0
    b = 0
    c = 0
    if s == "A":
        a = 1
    elif s == "B":
        b = 1
    elif s == "C":
        c = 1
    A.append(a)
    B.append(b)
    C.append(c)

sumA = [0]
sumA.extend(get_cumulative_sum_list(A))
sumB = [0]
sumB.extend(get_cumulative_sum_list(B))
sumC = [0]
sumC.extend(get_cumulative_sum_list(C))


# 2つ文字の累積和を受け取り、2つの文字の出現回数が等しい区間の数を返す
def f(sum_list1: list[int], sum_list2: list[int]):
    diff_dict: defaultdict[int, int] = defaultdict(int)
    for i in range(N + 1):
        diff = sum_list1[i] - sum_list2[i]
        diff_dict[diff] += 1

    result = 0
    for diff in diff_dict:
        result += math.comb(diff_dict[diff], 2)

    return result


# AとBとCの出現回数が等しい区間の数を返す
diff_tuple_dict: defaultdict[tuple[int, int], int] = defaultdict(int)
for i in range(N + 1):
    ab_diff = sumA[i] - sumB[i]
    ac_diff = sumA[i] - sumC[i]
    diff_tuple = (ab_diff, ac_diff)
    diff_tuple_dict[diff_tuple] += 1
ABC = 0
for diff_tuple in diff_tuple_dict:
    ABC += math.comb(diff_tuple_dict[diff_tuple], 2)

answer = N * (N + 1) // 2
answer -= f(sumA, sumB)
answer -= f(sumB, sumC)
answer -= f(sumC, sumA)
answer += 2 * ABC
print(answer)
