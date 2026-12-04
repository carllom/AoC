from collections import Counter, defaultdict
data = Counter(open('day4-1.data', encoding='utf-8').read().splitlines())


def slots(barc):
    result = dict()
    for i, c in enumerate(barc):
        if c == '?':
            continue
        if c not in result:
            result[c] = []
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


tot = 0
for barcode, count in data.items():
    ind = slots(barcode)
    for l in range(1, len(barcode)+1):
        if fits(ind, l):
            tot += count * l
            break

print('Day4-1:', tot)

bigbar = open('day4-1.data', encoding='utf-8').read().replace('\n', '')
ind = defaultdict(list)
for i, c in enumerate(bigbar):
    if c == '?':
        continue  # matches any color
    ind[c].append(i)

for l in range(1, len(bigbar)):
    if fits(ind, l):
        print('Day4-2:', l)
        break
