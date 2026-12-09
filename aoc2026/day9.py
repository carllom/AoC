from ortools.sat.python import cp_model
data = open('day9-1.data', encoding='utf-8').read().splitlines()
h, w = len(data), len(data[0])

conns = {
    '|': ((0, 2), 2),  # first element is direction (0=up, 1=right, 2=down, 3=left)
    '-': ((1, 3), 3),  # last element is "production cost"
    'F': ((1, 2), 5),
    '7': ((2, 3), 7),
    'L': ((0, 1), 11),
    'J': ((0, 3), 13),
    '#': ((), 0)
}
symbyconn = {**{conns[s][0]: s for s in conns if s != '#'}, **  # lookup symbol by its connector set
             {(conns[s][0][1], conns[s][0][0]): s for s in conns if s != '#'}}  # list both directions (1,3) _and_ (3,1)
directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]  # up, right, down, left

added = True
while added:
    added = False
    for y in range(len(data)):
        for x in range(len(data[y])):
            if data[y][x] == '.':
                neighbors = []
                for i, (dx, dy) in enumerate(directions):  # up, right, down, left
                    nx, ny = x + dx, y + dy
                    if not (0 <= nx < len(data[y]) and 0 <= ny < len(data)) or data[ny][nx] == '#':
                        neighbors.append((0, 0))  # outside neighbor or '#' mandates 0 connections in that direction
                        continue
                    neigh = data[ny][nx]
                    if neigh == '.':
                        neighbors.append((0, 1))  # unknown neighbor, min 0 or max 1 connection possible
                    else:
                        connection = int((i + 2) % 4 in conns[neigh][0])  # opposite
                        neighbors.append((connection, connection))

                valid = []
                for symbol, (connections, _) in conns.items():
                    if symbol == '#':
                        continue
                    if all(n[0] <= int(d in connections) <= n[1] for d, n in enumerate(neighbors)):
                        valid.append(symbol)

                if len(valid) == 1:
                    data[y] = data[y][:x] + valid[0] + data[y][x + 1:]
                    added = True

print('Day9-1:', sum(conns[data[y][x]][1] * (1 + y + 1000 * x) for y in range(h) for x in range(w) if data[y][x] != '#' and data[y][x] != '.'))

cells = [(x, y, tile) for y, row in enumerate(data) for x, tile in enumerate(row) if tile != '#']
index = {(x, y): i for i, (x, y, _) in enumerate(cells)}
model = cp_model.CpModel()
indir = [model.new_int_var(0, 3, f'in_{i}') for i in range(len(cells))]  # incoming directions 0=up, 1=right, 2=down, 3=left
outdir = [model.new_int_var(0, 3, f'out_{i}') for i in range(len(cells))]  # outgoing for the same
inarcs = [[] for _ in cells]  # incoming connections for each cell
outarcs = [[] for _ in cells]  # outgoing connections for each cell
arcs = []

for i, (x, y, tile) in enumerate(cells):  # create arcs for each cell and its neighbors
    for d, (dx, dy) in enumerate(directions):
        neighbor = index.get((x + dx, y + dy))
        if neighbor is None:
            continue  # outside the board or a '#' cell
        other = cells[neighbor][2]
        opposite = (d + 2) % 4
        if tile != '.' and d not in conns[tile][0]:  # tile is defined and has no connection in this direction
            continue
        if other != '.' and opposite not in conns[other][0]:  # neighbor is defined but cannot connect back
            continue
        arc = model.new_bool_var(f'a_{i}_{neighbor}')
        arcs.append((i, neighbor, arc))
        outarcs[i].append((d, arc))
        inarcs[neighbor].append((opposite, arc))

model.add_circuit(arcs)
for i, (_, _, tile) in enumerate(cells):
    model.add(outdir[i] == sum(d * arc for d, arc in outarcs[i]))
    model.add(indir[i] == sum(d * arc for d, arc in inarcs[i]))
    if tile == '.':
        pairs = [(a, b) for a in range(4) for b in range(4) if a != b]
    else:
        ports = conns[tile][0]
        pairs = [(ports[0], ports[1]), (ports[1], ports[0])]
    model.add_allowed_assignments([indir[i], outdir[i]], pairs)

cps = cp_model.CpSolver()
cps.parameters.num_search_workers = 4
cps.solve(model)

result = [list(row) for row in data]
for i, (x, y, _) in enumerate(cells):
    result[y][x] = symbyconn[(cps.value(indir[i]), cps.value(outdir[i]))]

print('Day9-2:', sum(conns[result[y][x]][1] * (1 + y + 1000 * x) for y in range(h) for x in range(w) if result[y][x] != '#'))
