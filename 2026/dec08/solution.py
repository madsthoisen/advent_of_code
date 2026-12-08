with open("input") as f:
    inp = [line.strip().split(': ') for line in f]

seed, pwd_s, pwd_l = inp[0][1], int(inp[1][1]), int(inp[2][1])


def add(s, i):
    return s[i: 2*i + 1][::-1]

def solve(s, start, length):
    len_s = len(s)
    i = 0
    while True:
        if len_s <= 3*10**7:
            s += add(s, i)
        if len_s + i + 1 > start + length:
            idx = start - len_s - 1
            return add(s, i)[idx: idx + length]
        len_s += i + 1
        i += 1


# part I
print(solve(seed, pwd_s, pwd_l))

# part II
print(solve(seed, pwd_s + 10**14, pwd_l))
