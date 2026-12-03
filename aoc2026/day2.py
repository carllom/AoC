from collections import Counter
input = list(open('day2-1.data', encoding='utf-8').read())


def mod_dist(row, col):
    return ('roygbv'.index(col) - 'roygbv'.index(row) - 1) % 6 + 1


last = 'r'
tot = 0
for c in input:
    tot += mod_dist(last, c)
    last = c
print('Day2-1:', tot)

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
