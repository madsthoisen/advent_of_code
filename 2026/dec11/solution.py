with open("input") as f:
    lines = [line.strip().split(' = ')[1].split(" if ") for line in f.readlines()]

# part I
acc = 2026
for line in lines:
    if len(line) == 2:
        _, cp, c = line[1].split(' ')
        if (cp == '>' and acc <= int(c)) or (cp == '<' and acc >= int(c)):
            continue
    a, op, b = line[0].split(' ')
    acc = acc + int(b) if op == '+' else int(a) - acc
print(acc)

# part II
def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged

def convert(s):
    try:
        return int(s)
    except ValueError:
        return a

acc = [(2026, 2026)]
for lineno, line in enumerate(lines[::-1]):
    a, op, b = line[0].split(' ')
    a, b = convert(a), convert(b)
    if len(line) == 1:
        new_acc = [(x - b, y - b) if op == '+' else (a - x, a - y) for x, y in acc]
    elif len(line) == 2:
        new_acc = []
        _, cp, c = line[1].split(' ')
        c = int(c)
        for x, y in acc:
            if cp == '>':
                if x <= c:
                    new_acc.append((x, min(c, y)))
                if op == '+' and y > b + c:
                    new_acc.append((max(x - b, c + 1), y - b))
                if op == '-' and x < a - c:
                    new_acc.append((max(a - y, c + 1), a - x))
            if cp == '<':
                if y >= c:
                    new_acc.append((max(c, x), y))
                if op == '+' and x < b + c:
                    new_acc.append((x - b, min(y - b, c - 1)))
                if op == '-' and y > a - c:
                    new_acc.append((a - y, min(a - x, c - 1)))
    acc = merge_intervals([sorted(x) for x in new_acc])

print(sum(b - a + 1 for a, b in acc))
