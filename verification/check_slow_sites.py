from math import exp
for n in [100,10000,10**6]:
    u=n**.49
    A=n-1+u
    B=(n-1+u*u)**.5
    a=1/B
    cells=(n-1)/(1+a)+u/(1+a*u)
    assert 0<=cells-A+a*B*B<=a*a*u*B*B+1e-8
    assert 1-exp(-2*(n*n/2+n-.5)/(n*n))<.65
print('Variable-grid expansion and slow-sender obstruction OK')
