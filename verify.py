from itertools import product
from math import comb
from collections import Counter
import sympy as S
# Exact binomial and adjacent-block identities; finite regression, not proof.
n=0
for r in range(2,25):
    for j,k in product(range(r-1),range(r)):
        h=comb(r-1,k); m=comb(r,k+1); p=comb(r,k)
        lhs=(j+1)*(j+2)*m+(r-j)*(r-j-1)*p-r*(r+1)*h
        assert lhs*(k+1)*(r-k)==h*r*(r+1)*(k-j)*(k-j-1)
        assert (lhs==0)==(k in (j,j+1)); n+=1
    for j in range(r):
        assert comb(r,j+1)==comb(r-1,j)+ (comb(r-1,j+1) if j+1<r else 0)
for l in range(2,101):
    mult=[gamma1+1 for gamma1 in range(l) for gamma2 in range(l-gamma1)]
    assert Counter(mult)==Counter({j:l-j+1 for j in range(1,l+1)})
    assert len(mult)==comb(l+1,2) and sum(mult)==comb(l+2,3)
    assert comb(l+2,2)==comb(l+1,2)+l+1
print(f'PASS {n} adjacent-binomial identities; 99 symmetric-power weight lists')
# Exact Clifford witness and Choi rank.
I=S.I; eye=S.eye; kron=S.kronecker_product
X=S.Matrix([[0,1],[1,0]]);Y=S.Matrix([[0,-I],[I,0]]);Z=S.diag(1,-1)
G=[kron(X,eye(2)),kron(Y,eye(2)),kron(Z,X),kron(Z,Y),kron(Z,Z)]
for i,j in product(range(5),repeat=2):
    assert G[i].H==G[i] and G[i]*G[j]+G[j]*G[i]==2*int(i==j)*eye(4)
W=S.Matrix.vstack(*(g.T for g in G)); assert W.H*W==5*eye(4)
J=S.eye(20)/4-W*W.H/20
assert J*J==J/4 and J.trace()==4 and J.rank()==16
x=S.Matrix(S.symbols('x0:4')); y=S.Matrix(S.symbols('y0:4')); q=(y.T*x)[0]
g=[(y.T*M*x)[0] for M in G]
assert S.expand(sum(a*a for a in g)-q*q)==0
print('PASS Clifford anticommutators, exact Choi rank 16 and polynomial norm identity')
