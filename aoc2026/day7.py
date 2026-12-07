import numpy as np

data = open('day7-1.data', encoding='utf-8').read().splitlines()

eqs = []
names = set()
for line in data:  # instructions can be expressed as k*name - sum(deps) = value
    ops = line.split()
    names.add(ops[0])
    if ' is at ' in line:
        eqs.append((ops[0], 1, (), tuple(map(int, ops[3].split(',')))))  # A = (x,y)
    elif ' is between ' in line:
        deps = (ops[3], ops[5])
        eqs.append((ops[0], 2, deps, (0, 0)))  # 2A - B - C = (0,0)
        names.update(deps)
    else:  # from
        deps = (ops[4],)
        eqs.append((ops[0], 1, deps, tuple(map(int, ops[2].split(',')))))  # A - B = (x,y)
        names.update(deps)


def solve_for(eqs, names, solve):
    index = {name: i for i, name in enumerate(sorted(names))}
    a = np.zeros((len(eqs), len(names)))  # equation coefficients
    b = np.zeros((len(eqs), 2))  # RHS vector (position)
    for row, (name, k, deps, value) in enumerate(eqs):
        a[row, index[name]] += k
        for dep in deps:
            a[row, index[dep]] -= 1
        b[row] = value

    return np.linalg.lstsq(a, b)[0][index[solve]]


print('Day7-1:', solve_for(eqs, names, 'SHOVEL'))
print('Day7-2:', solve_for(eqs, names, 'X'))
