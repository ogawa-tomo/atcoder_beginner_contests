def erace(S: str):
    s_list = list(S)
    s_list.reverse()
    result: list[str] = []
    while s_list:
        result.append(s_list.pop())
        if (
            len(result) >= 4
            and result[-1] == ")"
            and result[-2] == "x"
            and result[-3] == "x"
            and result[-4] == "("
        ):
            for _ in range(4):
                result.pop()
            for _ in range(2):
                result.append("x")

    return "".join(result)


T = int(input())

for _ in range(T):
    A = input()
    B = input()
    if A == B:
        print("Yes")
        continue
    a = erace(A)
    b = erace(B)
    # print(a)
    # print(b)
    if a == b:
        print("Yes")
    else:
        print("No")
