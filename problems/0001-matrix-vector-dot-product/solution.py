def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    m = len(a)
    n = len(a[0])
    l = len(b)
    if n!=l:
        return -1
    else:
        ans = []
        for i in range(m):
            c = 0
            for j in range(n):
                c+=a[i][j]*b[j]
            ans.append(c)
        return ans