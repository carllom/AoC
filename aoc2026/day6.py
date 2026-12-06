from collections import defaultdict, deque
import numpy as np

grid = defaultdict(set)
for line in open('day6-1.data', encoding='utf-8').read().splitlines():
    a, neigh = line.split('-', 1)
    for n in neigh.split(','):
        grid[a].add(n)
        grid[n].add(a)

corners = [n for n, neigh in grid.items() if len(neigh) == 2]  # corners are the only ones with 2 neighbors


def calcdist(s):  # distance bfs
    dists = {s: 0}
    todo = deque([s])
    while todo:
        curr = todo.popleft()
        for neigh in grid[curr]:
            if neigh not in dists:
                dists[neigh] = dists[curr] + 1
                todo.append(neigh)
    return dists


c0 = corners[0]
c0d = calcdist(c0)
c1 = min(corners[1:], key=lambda corner: c0d[corner])  # pick an adjacent (close) corner
c1d = calcdist(c1)
cntd = c0d[c1]  # side is the same length as manhattan dist to center

print('Day6-1:', next(n for n in grid if c0d[n] == cntd and c1d[n] == cntd))

objcoords = []
for n in ['1', '2', '3', '2026']:  # 3 known nodes and the target
    d = c0d[n]
    x = (d - c1d[n] + cntd) // 2  # solve c0d - c1d for x
    objcoords.append((x, d - x, 1))  # 1 is the translation component

trans = np.linalg.solve(objcoords[:3], [(47, 30), (29, 59), (56, 35)])  # translation of obj -> world coords

print('Day6-2:', objcoords[-1] @ trans)
