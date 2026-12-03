grid = open('day3-1.data', encoding='utf-8').read().splitlines()
size = len(grid)
nrects, rrects = 0, 0

for r0 in range(size):
    for c0 in range(size):
        if grid[r0][c0] != '#':  # start corner
            continue
        for dx in range(1, min(size-c0, size-r0)):  # safe square size
            nrects += 0 if grid[r0][c0+dx] != '#' or grid[r0+dx][c0] != '#' or grid[r0+dx][c0+dx] != '#' else 1  # other corners
            for dy in range(1, min(size - r0 - dx, c0 + 1)):  # part 2: scan downwards as well (within grid bounds)
                rrects += 0 if grid[r0+dy][c0+dx] != '#' or grid[r0+dx+dy][c0+dx-dy] != '#' or grid[r0+dx][c0-dy] != '#' else 1  # other corners

print('Day3-1:', nrects)
print('Day3-2:', nrects + rrects)
