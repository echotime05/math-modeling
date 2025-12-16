from scipy.optimize import linprog
import numpy as np

c = [1, 1, 1, 1, 1, 1, 1]

demands = [28, 15, 24, 25, 19, 31, 28]

A = []
for i in range(7):
    row = []
    for j in range(7):
        if (i - j) % 7 < 5:
            row.append(1)
        else:
            row.append(0)
    A.append(row)

A_ub = [[-x for x in row] for row in A]
b_ub = [-x for x in demands]

res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=(0, None))

if res.success:
    ans = int(round(res.fun))
    print(ans)
else:
    print(0)
