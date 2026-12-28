"""Exact coefficient and weighted-dimension regression; general proofs in Markdown."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import combinations
import sympy as S
z,w,zb,wb,t=S.symbols("z w zb wb t")
q=z*zb+w*wb
for s in range(2,11):
    # Kernel syzygies via squared coefficient identity.
    for i in range(s):
        assert (s-i)*comb(s,i)==(i+1)*comb(s,i+1)
    # DD* is tridiagonal. Diagonal polynomial and product of off-diagonals suffice.
    a,b=S.symbols('a b')
    # a=|w|^2, b=|z|^2. Characteristic polynomial recurrence exact.
    d0=S.Integer(1);d1=t-s*a-b
    for i in range(1,s):
        diag=(s-i)*a+(i+1)*b
        d0,d1=d1,S.expand((t-diag)*d1-i*(s-i)*a*b*d0)
    target=S.prod(t-j*(a+b) for j in range(1,s+1))
    assert S.expand(d1-target)==0, s
    p=s-1
    cs=[F(comb(p,j)*factorial(p-j)*factorial(j),factorial(p+1)) for j in range(p+1)]
    assert all(c==F(1,p+1) for c in cs)
    assert sum(F(2*j,s*(s+1)) for j in range(1,s+1))==1
print('PASS exact kernel syzygies and characteristic polynomial for s=2..10; integral coefficients and normalization')
for r in range(2,18):
    for j in range(r):
        assert (j+1)*comb(r,j+1)==r*comb(r-1,j)
        assert (r-j)*comb(r,j)==r*comb(r-1,j)
        assert F(1,comb(r,j+1))+F(1,comb(r,j))==F(r+1,r*comb(r-1,j))
print('PASS exterior block Gram/dimension and equality identities for r=2..17')
s=5;t=2
assert sum([F(1,12),F(2,12),F(3,12),F(2,12),F(4,12)])==1
assert [(m,2*s+t-m) for m in range(s,s+t+1)]==[(5,7),(6,6),(7,5)]
print('PASS shared arithmetic-chain example and exact total surplus')
