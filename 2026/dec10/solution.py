from collections import defaultdict

with open("input") as f:
    grid = [line.strip() for line in f]

h, w = len(grid), len(grid[0])
_height, _width = h, w
gg = defaultdict(lambda: '#')
for r in range(h):
    for c in range(w):
        gg[(r, c)] = grid[r][c]

bl_up = {'#', 'L', 'J', '-'}
bl_down = {'#', '7', 'F', '-'}
bl_left = {'#', '7', 'J', '|'}
bl_right = {'#', 'L', 'F', '|'}
op_up = {'F', '7', '|'}
op_down = {'J', 'L', '|'}
op_left = {'F', 'L', '-'}
op_right = {'J', '7', '-'}

# part I
def fix_grid(gg, verbose=False):
    undetermined = sum(1 for x in gg.values() if x == '.')
    while True:
        for r in range(w):
            for c in range(h):
                val = gg[(r, c)]
                left, right = gg[(r, c - 1)], gg[(r, c + 1)]
                up, down = gg[(r - 1, c)], gg[(r + 1, c)]
                if val == '.':
                    if up in bl_up and left in bl_left:
                        gg[(r, c)] = 'F'
                    if up in bl_up and right in bl_right:
                        gg[(r, c)] = '7'
                    if down in bl_down and left in bl_left:
                        gg[(r, c)] = 'L'
                    if down in bl_down and right in bl_right:
                        gg[(r, c)] = 'J'
                    if left in bl_left and right in bl_right:
                        gg[(r, c)] = '|'
                    if up in bl_up and down in bl_down:
                        gg[(r, c)] = '-'

                    if left in op_left and right in op_right:
                        gg[(r, c)] = '-'
                    if up in op_up and down in op_down:
                        gg[(r, c)] = '|'
                    if left in op_left and down in op_down:
                        gg[(r, c)] = '7'
                    if left in op_left and up in op_up:
                        gg[(r, c)] = 'J'
                    if up in op_up and right in op_right:
                        gg[(r, c)] = 'L'
                    if down in op_down and right in op_right:
                        gg[(r, c)] = 'F'

                    if left in bl_left and right in bl_right and (up in op_up or down in op_down):
                        gg[(r, c)] = '|'
                    if up in bl_up and down in bl_down and (left in op_left or right in op_right):
                        gg[(r, c)] = '-'
        new_undetermined = sum(1 for x in gg.values() if x == '.')
        if new_undetermined == undetermined:
            return gg
        undetermined = new_undetermined
        if verbose:
            for r in range(h):
                for c in range(w):
                    print(gg[(r, c)], end='')
                print()
            print()

def time(gr):
    tt = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    return sum(tt[gr[(r, c)]] * (1 + r + 1000*c) for (r, c) in gr if gr[(r, c)] not in {'#', '.'})

gg = fix_grid(gg, False)
print(time(gg))

# part II
left, right, up, down = (0, -1), (0, 1), (-1, 0), (1, 0)
moves = {'-': {left: left, right: right},
         '|': {up: up, down: down},
         '7': {up: left, right: down},
         'L': {down: right, left: up},
         'F': {up: right, left: down},
         'J': {down: left, right: up}}

def sm(ggc, x, _pr, _pc):
    _ggc = dict(ggc)
    _ggc[(_pr, _pc)] = x
    return _ggc#fix_grid(_ggc)

def printg(ggg):
    for r in range(_height):
        for c in range(_width):
            print(ggg[(r, c)], end='')
        print()


q = [(gg, [(0, 0)], (0, 0), down, gg[(0, 0)])]
mmm = 0
while q:
    _g, visited, (pr, pc), (dr, dc), curr = q.pop(-1)
    _g = fix_grid(_g)

    pr, pc = pr + dr, pc + dc
    val = _g[(pr, pc)]
    visited.append((pr, pc))

    while val in moves and (dr, dc) in moves[val]:
        dr, dc = moves[val][(dr, dc)]
        pr, pc = pr + dr, pc + dc
        val = _g[(pr, pc)]
        if (pr, pc) in visited:
            val = "#"
            break
        visited.append((pr, pc))

    if len(set(visited)) > mmm:
        mmm = len(set(visited))
        print(mmm, sum(x != '#' for x in gg.values()))
    if len(set(visited)) >= sum(x != '#' for x in gg.values()) :
        print("***SOLVED***")
        print(time(_g))
        break

    for eq, bl in [(left, bl_left), (right, bl_right), (up, bl_up), (down, bl_down)]:
        if (dr, dc) == eq and val in bl:
            continue
    if val == '#':
        continue
    elif val == '.':
        if (dr, dc) == left:
            q.append((sm(_g, '-', pr, pc), visited + [(pr, pc)], (pr, pc), left, '-'))
            q.append((sm(_g, 'F', pr, pc), visited + [(pr, pc)], (pr, pc), down, 'F'))
            q.append((sm(_g, 'L', pr, pc), visited + [(pr, pc)], (pr, pc), up, 'L'))
        elif (dr, dc) == right:
            q.append((sm(_g, '-', pr, pc), visited + [(pr, pc)], (pr, pc), right, '-'))
            q.append((sm(_g, 'J', pr, pc), visited + [(pr, pc)], (pr, pc), up, 'J'))
            q.append((sm(_g, '7', pr, pc), visited + [(pr, pc)], (pr, pc), down, '7'))
        elif (dr, dc) == up:
            q.append((sm(_g, '|', pr, pc), visited + [(pr, pc)], (pr, pc), up, '|'))
            q.append((sm(_g, 'F', pr, pc), visited + [(pr, pc)], (pr, pc), right, 'F'))
            q.append((sm(_g, '7', pr, pc), visited + [(pr, pc)], (pr, pc), left, '7'))
        elif (dr, dc) == down:
            q.append((sm(_g, '|', pr, pc), visited + [(pr, pc)], (pr, pc), down, '|'))
            q.append((sm(_g, 'J', pr, pc), visited + [(pr, pc)], (pr, pc), left, 'J'))
            q.append((sm(_g, 'L', pr, pc), visited + [(pr, pc)], (pr, pc), right, 'L'))
