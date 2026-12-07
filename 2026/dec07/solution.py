import re

from z3 import Real, Solver

with open("input") as f:
    inp = [line.strip() for line in f]

s = Solver()
vars = {item: (Real(f"{item}_x"), Real(f"{item}_y")) for line in inp for item in re.findall("[A-Z]+", line)}

for line in inp:
    lcp = line.replace(',', ' ').split()
    if lcp[-2] == "and":
        x, u, v = lcp[0], lcp[-3], lcp[-1]
        s.add(vars[x][0] == (vars[u][0] + vars[v][0]) / 2)
        s.add(vars[x][1] == (vars[u][1] + vars[v][1]) / 2)
    elif lcp[2] == "at":
        x, a, b = lcp[0], lcp[-2], lcp[-1]
        s.add(vars[x][0] == int(a))
        s.add(vars[x][1] == int(b))
    elif lcp[-2] == "from":
        x, a, b, u = lcp[0], lcp[-4], lcp[-3], lcp[-1]
        s.add(vars[x][0] == vars[u][0] + int(a))
        s.add(vars[x][1] == vars[u][1] + int(b))
    else:
        assert False

result = s.check()
m = s.model()
for var in ["SHOVEL", "X"]:
    print(f"{var}: {m[vars[var][0]].as_long()},{m[vars[var][1]].as_long()}")
