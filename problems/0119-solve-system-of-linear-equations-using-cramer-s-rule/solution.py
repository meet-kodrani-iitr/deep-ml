import numpy as np
import copy
def cramers_rule(A, b):
    # Your code here
    det_A = np.linalg.det(A)
    if det_A == 0: return -1
    x, m, n = [], len(A), len(A[0])
    for i in range(n):
        A_1 = copy.deepcopy(A)
        for j in range(m):
            A_1[j][i] = b[j]
        x_i = np.linalg.det(A_1)/det_A
        x.append(x_i)
    return x