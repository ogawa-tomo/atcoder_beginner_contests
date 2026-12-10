N = int(input())
S = list(input().split())

answer = ""
for s in S:
    match s[0]:
        case "a" | "b" | "c":
            answer += "2"
        case "d" | "e" | "f":
            answer += "3"
        case "g" | "h" | "i":
            answer += "4"
        case "j" | "k" | "l":
            answer += "5"
        case "m" | "n" | "o":
            answer += "6"
        case "p" | "q" | "r" | "s":
            answer += "7"
        case "t" | "u" | "v":
            answer += "8"
        case "w" | "x" | "y" | "z":
            answer += "9"

print(answer)
