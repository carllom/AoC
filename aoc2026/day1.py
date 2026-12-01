from collections import defaultdict
from math import prod

grp = defaultdict(int)
for val in list(open('day1-1.data', encoding='utf-8').read().splitlines()):
    grp[val] += 1

sgrp = list(map(lambda v: v[0], sorted(grp.items(), key=lambda k: k[1], reverse=True)))

print('Day1-1:', prod(map(int, sgrp[:3])))
print('Day1-2:', prod(map(int, sgrp[-3:])))
