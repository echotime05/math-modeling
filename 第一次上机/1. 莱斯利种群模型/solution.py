import numpy as np
import scipy.linalg

n0 = np.array([67, 61, 60, 58, 54, 52, 37, 33, 28, 16, 6], dtype=float)
f_rate = np.array([0, 0, 0, 23.4, 40.9, 61.8, 39.8, 19.7, 10.2, 0, 0]) / 100.0
d_rate = np.array([9.5, 3.2, 3.7, 3.2, 3.9, 4.8, 6.3, 15.6, 26.2, 31.5, 100]) / 100.0
s_rate = 1 - d_rate

L = np.zeros((11, 11))
L[0, :] = f_rate
for i in range(10):
    L[i+1, i] = s_rate[i]

try:
    line = input().strip()
    t = int(line)
except:
    t = 0

# Use Schur Decomposition to handle defective matrix (Jordan blocks at 0)
T, Z = scipy.linalg.schur(L, output='complex')
T_t = np.linalg.matrix_power(T, t)
nt = Z @ T_t @ Z.conj().T @ n0

res = np.real(nt)

print(*(f"{x:.4f}" for x in res))
