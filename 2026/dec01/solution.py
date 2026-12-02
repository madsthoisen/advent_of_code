from collections import Counter

with open('input') as f:
    lines = list(map(int, f.read().splitlines()))
    
c = sorted([(v, k) for k, v in Counter(lines).items()], reverse=True)

# part I
print(c[0][1] * c[1][1] * c[2][1])

# part II
print(c[-1][1] * c[-2][1] * c[-3][1])
