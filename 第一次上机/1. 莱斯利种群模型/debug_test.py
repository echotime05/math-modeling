import numpy as np

def test():
    n0 = np.array([67, 61, 60, 58, 54, 52, 37, 33, 28, 16, 6], dtype=float)
    f_rate = np.array([0, 0, 0, 23.4, 40.9, 61.8, 39.8, 19.7, 10.2, 0, 0]) / 100.0
    d_rate = np.array([9.5, 3.2, 3.7, 3.2, 3.9, 4.8, 6.3, 15.6, 26.2, 31.5, 100]) / 100.0
    s_rate = 1 - d_rate

    L = np.zeros((11, 11))
    L[0, :] = f_rate
    for i in range(10):
        L[i+1, i] = s_rate[i]

    t = 1
    
    # Method 1: Direct Multiplication (Ground Truth)
    nt_direct = L @ n0
    print("Direct t=1:", nt_direct)
    
    # Method 3: Schur Decomposition
    import scipy.linalg
    T, Z = scipy.linalg.schur(L, output='complex')
    
    # L^t = Z * T^t * Z^H
    # Use binary exponentiation for T^t (matrix_power)
    T_t = np.linalg.matrix_power(T, t)
    
    nt_schur = Z @ T_t @ Z.conj().T @ n0
    print("Schur t=1:", np.real(nt_schur))

if __name__ == "__main__":
    test()
