from math import isqrt

seed, pwstart, pwlen = 'abcde', 60, 8  # example from task

targ, sidx, slen = seed, 0, 0
while len(targ) < pwstart + pwlen:
    targ += ''.join(reversed(targ[sidx: 1+slen+sidx]))
    sidx += 1
    slen += 1

print('Day8-1:', targ[pwstart-1: pwstart-1+pwlen])


def source_char(pos):  # find the position in the original seed that maps to the given position
    while pos >= len(seed):
        gen = (isqrt(8 * (pos - len(seed)) + 1) - 1) // 2  # solve root for generation in triangular number sequence (sum of first i integers) { i*(i+1)/2 }.
        genstart = len(seed) + gen * (gen + 1) // 2  # the triangular number sequence start for this generation
        pos = 2 * gen - (pos - genstart)  # where did pos come from in this generation? The source code block end - the offset (because of reversal)
    return seed[pos]


pwstart = pow(10, 14) + pwstart  # offset by a lot
print('Day8-2:', ''.join(source_char(i) for i in range(pwstart - 1, pwstart - 1 + pwlen)))
