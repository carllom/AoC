from collections import Counter
from itertools import pairwise
input = open('day2-1.data', encoding='utf-8').read()


def mod_dist(row, col):
    return ('roygbv'.index(col) - 'roygbv'.index(row) - 1) % 6 + 1


print('Day2-1:', sum(mod_dist(a, b) for a, b in pairwise('r' + input)))

cc = dict(Counter(input))  # runs of same color gives best distance
last = 'r'
tot = cc['r'] * 6  # start with 'r'
del cc['r']  # do not use again
for c in reversed('roygbv'):  # get remaining in longest intra-color order
    if c in cc:
        tot += (cc[c]-1) * 6 + mod_dist(last, c)
        del cc[c]
        last = c

print('Day2-2:', tot)
