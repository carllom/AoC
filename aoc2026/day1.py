from collections import Counter
from math import prod

sgrp = [v for v, _ in Counter(open('day1-1.data', encoding='utf-8').read().splitlines()).most_common()]

print('Day1-1:', prod(map(int, sgrp[:3])))
print('Day1-2:', prod(map(int, sgrp[-3:])))
