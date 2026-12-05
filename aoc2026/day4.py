from collections import Counter, defaultdict
data = Counter(open('day4-1.data', encoding='utf-8').read().splitlines())


def slots(bar):
    result = defaultdict(list)
    for i, c in enumerate(bar):
        if c == '?':
            continue  # matches any color
        result[c].append(i)
    return result


def fits(ind, plen):
    used = set()
    for colpos in ind.values():
        slots = {i % plen for i in colpos}  # all required positions in the pattern for this color
        if used & slots:  # overlapping color positions
            return False
        used.update(slots)
    return True


def dobar(bar):
    ind = slots(bar)
    for l in range(1, len(bar)+1):
        if fits(ind, l):
            return l
    return 0


print('Day4-1:', sum(data[bar] * dobar(bar) for bar in data))
print('Day4-2:', dobar(open('day4-1.data', encoding='utf-8').read().replace('\n', '')))
