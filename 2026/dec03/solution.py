from itertools import combinations

with open("input") as f:
    prog = [[i for i, val in enumerate(line.strip()) if val == "#"] for line in f.readlines()]


# part I
dic = {i : set(combinations(row, 2)) for i, row in enumerate(prog)}
print(sum(row + e - b in dic and (b, e) in dic[row + e - b] for row, lines in dic.items() for b, e in lines))

# part II
pts = [(i, j) for i, row in enumerate(prog) for j in row]
line_segments = {(pts[i], pts[j]) for i in range(len(pts)) for j in range(i + 1, len(pts)) if pts[j][0] >= pts[i][0] and pts[j][1] >= pts[i][1]}
count = 0
for (pr, pc), (qr, qc) in line_segments:
    dc = qc - pc
    dr = qr - pr
    r1 = (pr + dc, pc - dr)
    r2 = (qr + dc, qc - dr)
    if (r1, r2) in line_segments:
        if pr == qr or pc == qc:
            count += 0.5
        else:
            count += 1
print(int(count))
