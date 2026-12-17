"""Exact rational checks of the two Hermite bounds in FourierMoments.md."""
from fractions import Fraction as F

def dimensions(n_max):
    """Return f^lambda for all partitions of n <= n_max with at most 4 rows."""
    levels = [{(0, 0, 0, 0): 1}]
    for _ in range(n_max):
        new = {}
        for shape, ways in levels[-1].items():
            for i in range(4):
                if i and shape[i] == shape[i-1]:
                    continue
                v = list(shape)
                v[i] += 1
                v = tuple(v)
                new[v] = new.get(v, 0) + ways
        levels.append(new)
    return levels

def hermite(radii, power):
    """Match x^(power/2) at radii^2 in value and first derivative."""
    n = 2 * len(radii)
    matrix = []
    for numerator in radii:
        r = F(numerator,1000)
        x = r*r
        matrix.append([x**j for j in range(n)] + [r**power])
        matrix.append([j*x**(j-1) for j in range(n)] + [F(power,2)*r**(power-2)])
    original = [row[:] for row in matrix]
    for j in range(n):
        i = next(i for i in range(j,n) if matrix[i][j])
        matrix[j],matrix[i] = matrix[i],matrix[j]
        t = matrix[j][j]
        matrix[j] = [x/t for x in matrix[j]]
        for i in range(n):
            if i != j:
                t = matrix[i][j]
                matrix[i] = [a-t*b for a,b in zip(matrix[i],matrix[j])]
    values = [row[-1] for row in matrix]
    assert all(sum(a*b for a,b in zip(row,values)) == row[-1] for row in original)
    return values

def dot(left,right):
    assert len(left)==len(right)
    return sum(a*b for a,b in zip(left,right))

def main():
    U = hermite([315,731,1147,1557,1971,2378,2758,3104,3409,3672],1)
    L = hermite([1330,1813,2268,2682,3052,3377,3655],-11)
    f = dimensions(12+len(L)-1)
    M = [sum(a*a for a in t.values()) for t in f]
    C = [sum(a*f[j+12][tuple(v+3 for v in shape)] for shape,a in f[j].items())
         for j in range(len(L))]
    assert M[:8] == [1,1,2,6,24,119,694,4582]
    assert C[:4] == [462,3432,27027,224224]
    u = dot(U,M[:len(U)])
    l = dot(L,M[6:6+len(L)])
    c = dot(L,C)
    print('M[0:20]',M[:len(U)])
    print('C',C)
    for name,v in [('upper',u),('lower',l),('imbalance',c),('net lower',l-abs(c))]:
        print(name,float(v))
    assert u < F(8875,10000)
    assert l-abs(c) > F(44,100)
    # The twelfth-root mean factor is (sqrt(6)+sqrt(2))/6.
    # Its square is (2+sqrt(3))/9.
    rational_upper=F(644,1000)
    assert 9*rational_upper**2>2 and (9*rational_upper**2-2)**2 > 3
    budget=rational_upper*(F(8875,10000)-F(44,100)/144)
    assert budget<F(57,100)
    print('coefficient upper',budget,float(budget))
    print('strict gain over 0.43',F(57,100)-budget)
if __name__=="__main__":
    main()
