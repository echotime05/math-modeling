from scipy.optimize import linprog

c = [2, -2]

A = [
    [-1, 2],
    [1, 0],
    [-1, -1]
]
b = [1, 2, -1]

res = linprog(c, A_ub=A, b_ub=b, bounds=(None, None))

if res.success:
    print(f"{res.fun:.4f}")
else:
    print("No Solution")
