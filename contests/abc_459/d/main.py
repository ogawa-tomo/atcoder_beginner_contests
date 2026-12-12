from collections import defaultdict


class String:
    def __init__(self, s: str, count: int) -> None:
        self.s = s
        self.count = count

    def __lt__(self, other):
        if not isinstance(other, String):
            raise
        return self.count < other.count

    def __repr__(self) -> str:
        return self.s


T = int(input())

for _ in range(T):
    S = input()

    count: defaultdict[str, int] = defaultdict(int)
    for s in S:
        count[s] += 1

    strings: list[String] = []
    for s in count:
        string = String(s, count[s])
        strings.append(string)

    max_count = max(strings).count

    if max_count > (len(S) + 1) // 2:
        print("No")
    else:
        answer = [""] * len(S)

        strings.sort(reverse=True)

        i = 0
        for s in strings:
            for _ in range(s.count):
                answer[i] = str(s)
                i += 2
                if i >= len(S):
                    i = 1

        print("Yes")
        print("".join(answer))
