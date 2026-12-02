with open("input") as f:
    prog = f.read()

# part I 
dic = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
count = 0
c = "r"
for n in prog:
    dist = dic[n] - dic[c]
    if dist <= 0:
        dist += 6
    count += dist
    c = n

print(count)

# part II
print(len(prog)*6 - 5)
