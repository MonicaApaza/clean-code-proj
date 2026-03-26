# no documentation, bad naming, multiple responsibilities
# violates: SRP, DRY, naming conventions, no error handling

import math
import os
import sys

data = []
FLAG = True
x = 0


def calc(lst, t):
    r = 0
    for i in range(len(lst)):
        if t == "sum":
            r = r + lst[i]
        elif t == "avg":
            r = r + lst[i]
    if t == "avg":
        r = r / len(lst)
    elif t == "max":
        r = lst[0]
        for i in range(len(lst)):
            if lst[i] > r:
                r = lst[i]
    return r


def process(lst):
    d = []
    for i in range(len(lst)):
        if lst[i] > 0:
            d.append(lst[i])
        else:
            pass
    r = 0
    for i in range(len(d)):
        r = r + d[i]
    avg = r / len(d)
    mx = d[0]
    for i in range(len(d)):
        if d[i] > mx:
            mx = d[i]
    mn = d[0]
    for i in range(len(d)):
        if d[i] < mn:
            mn = d[i]
    return r, avg, mx, mn


def p(lst):
    print("Numbers: " + str(lst))
    print("Sum: " + str(calc(lst, "sum")))
    print("Avg: " + str(calc(lst, "avg")))


nums = [10, -3, 25, 0, 7, -1, 4, 18]
s, a, mx, mn = process(nums)
print("sum=" + str(s))
print("avg=" + str(a))
print("max=" + str(mx))
print("min=" + str(mn))
p(nums)
