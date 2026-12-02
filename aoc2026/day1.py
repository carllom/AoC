from collections import Counter
from math import prod

grp = Counter(open('day1-1.data', encoding='utf-8').read().splitlines())

sgrp = list(map(lambda v: v[0], sorted(grp.items(), key=lambda k: k[1], reverse=True)))

print('Day1-1:', prod(map(int, sgrp[:3])))
print('Day1-2:', prod(map(int, sgrp[-3:])))
