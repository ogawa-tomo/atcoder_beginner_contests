# やりかけ
A, B, K = map(int, input().split())
MOD = 998244353

n = 0
amaris: list[tuple[int, int]] = []
ok_indice: list[int] = []
for i in range(1, 10):
    n = n * 10 + 9
    a_amari = n % A
    b_amari = n % B
    amari = (n % A, n % B)
    if i > 1 and amari == amaris[0]:
        break
    if amari[0] == 0 and amari[1] != 0:
        ok_indice.append(i)
    amaris.append(amari)
    # print(i, n, a_amari, b_amari)
print(amaris)
print(ok_indice)

if not ok_indice:
    print(-1)
    exit()

length = len(amaris)

# shuuki_num周期目の
shuuki_num = K // len(ok_indice)
num_index = K % len(ok_indice)
# print(length, shuuki_num, num_index)

# 9がk_num個
k_num = length * shuuki_num + num_index + 1
print(int("9" * k_num) % MOD)
# print(k_num)
