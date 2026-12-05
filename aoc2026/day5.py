from itertools import product


def insop(disp, op): return disp*10 + op  # [op]
def mulop(disp, op): return disp*op  # [*op]
def divop(disp, op): return disp//op  # [/op]
def exop(disp, op1, op2): return int(str(disp).replace(str(op1), str(op2)))  # [op1->op2]
def octop(disp): return int(format(disp, 'o'))  # [oct]
def delop(disp): return disp//10  # [bksp]


buttons = [(insop, [9]), (mulop, [9]), (divop, [2]), (exop, [1, 9]), (octop, []), (delop, [])]  # the example input
displays = set()

for sequence in product(buttons, repeat=3):
    disp = 0
    for fn, args in sequence:
        disp = fn(disp, *args)
    displays.add(disp)

print('Day5-1:', sum(displays))

displays = {0}  # unique displays
todo = [0]  # "breadth-first" queue
while todo:
    disp = todo.pop()
    for fn, args in buttons:
        next = fn(disp, *args)
        if next < 10000 and next not in displays:  # new display value
            displays.add(next)
            todo.append(next)

print('Day5-2:', sum(displays))
