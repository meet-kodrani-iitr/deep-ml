def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    m,n,o,p = len(a),len(a[0]),len(b),len(b[0])
    if n!=o:
        return -1
    c = []
    for i in range(m):
        a1 = []
        for k in range(p):
            b1 = 0
            for j in range(n):
                b1+=a[i][j]*b[j][k]
            a1.append(b1)
        c.append(a1)
    return c