#!/usr/bin/env python3
"""Exact regression checks; general claims are proved analytically."""
import sympy as S
from itertools import product
I=S.I
def flip(r):
    M=S.zeros(r*r)
    for i,j in product(range(r),repeat=2): M[j*r+i,i*r+j]=1
    return M
def skew(r):
    J=S.zeros(r)
    for i in range(0,r,2): J[i,i+1]=-1; J[i+1,i]=1
    return J
def vec(U):
    return S.Matrix([U[j,i] for i in range(U.cols) for j in range(U.rows)])
def verify_char(M,values):
    z=S.Symbol('z')
    assert S.Poly(M.charpoly(z).as_expr(),z)==S.Poly(S.prod((z-v)**k for v,k in values),z)
# determinant reduction, exact complex and symbolic t.
t=S.Symbol('t')
A=S.Matrix([[2,I],[1+I,3]])
D=S.Matrix([[1,2,I],[3,I,1]])
E=S.Matrix([[1,I],[2+I,3],[0,2]])
M=A.row_join(D).col_join(E.row_join(S.zeros(3,3)))
B=E.H*E; C=D*D.H
Q=(S.eye(2)+t*C).row_join(-t*A).col_join(A.H.row_join(S.eye(2)+t*B))
assert S.expand((S.eye(5)+t*M*M.H).det(method='berkowitz')-Q.det(method='berkowitz'))==0
print('Gram determinant identity: exact complex fixture passed')
# simple known pencil: lambda 1/3, 2/3, rank pair (0,1).
x,y,xb,yb=S.symbols('x y xb yb')
M=S.Matrix([[S.sqrt(S.Rational(2,3))*x,-S.sqrt(S.Rational(1,3))*y,0],[0,S.sqrt(S.Rational(1,3))*x,-S.sqrt(S.Rational(2,3))*y]])
Mb=M.xreplace({x:xb,y:yb}).T
assert S.expand((S.eye(2)+t*M*Mb).det()-(1+t*(x*xb+y*yb)+S.Rational(2,9)*t*t*(x*xb+y*yb)**2))==0
print('Gram feasibility: two-coordinate pencil polynomial passed')
for r in (3,4,5,6,7,8):
    P=r*(r+1)//2; B=r*(r-1)//2
    b=S.Rational(1,2*r)
    a=b*S.Rational(r-2,r) if r%2==0 else b*S.Rational(r-1,r+1)
    c=1-a-(r-2)*b
    F=flip(r); V=S.eye(r).col_join(S.zeros(1,r))
    # Direct block ordering: antisymmetric tensor sector followed by r last-output entries.
    D=S.diag(b*(S.eye(r*r)-F), (c if r%2==0 else b)*S.eye(r))
    J=skew(r if r%2==0 else r-1)
    U=J if r%2==0 else S.diag(J,0)
    u_last=S.zeros(r,1)
    if r%2:u_last[r-1]=1
    w=vec(U).col_join(u_last)
    assert w.H*w==S.Matrix([[r]])
    M=D+(a-b)*w*w.H
    assert M.rank()==P-1
    if r%2==0:
        verify_char(M,[(0,P+1),(2*b,B-1),(c,r)])
        Jt=S.kronecker_product(S.eye(r),J)
        w0=vec(S.eye(r))
        # compare with predicted spectrum in an independent normalized positive case
        a0=S.Rational(2,r+2); b0=S.Rational(1,r+2); c0=a0
        N=b0*S.eye(r*r)+(a0-b0)*w0*w0.H+(c0-b0)*Jt*F*Jt.H
        verify_char(N,[(c0,P),(2*b0-c0,B-1),(2*b0-c0+r*(a0-b0),1)])
    else:
        # rank-one update changes one eigenvalue in the two-dimensional span
        verify_char(M,[(0,P+1),(2*b,B-1),(b,r-1),(2*b+(r-1)*(a-b)+a,1)])
    print('Choi boundary r=%d: exact rank and characteristic polynomial passed'%r)
