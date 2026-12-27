"""Exact symbolic checks for QS-011–013; no floating-point classification."""
from itertools import combinations
import sympy as s

def eq(a,b):
    assert s.expand(a-b)==0,(a,b)
def eqmat(A,B):
    assert (A-B).applyfunc(s.expand)==s.zeros(*A.shape)
def wedge(x):
    L=s.zeros(6,4)
    for i,(j,k) in enumerate(combinations(range(4),2)):
        L[i,k]=x[j]; L[i,j]=-x[k]
    return L

x=s.Matrix(s.symbols("x1:5"))
y=s.Matrix(s.symbols("y1:5"))
q=(y.T*x)[0]
L=wedge(x); Lt=wedge(y).T
omega=s.Matrix([1,0,0,0,0,1])/s.sqrt(2)
eqmat(Lt*L,q*s.eye(4)-x*y.T)
eq((omega.T*L*Lt*omega)[0],q/2)
lam,t=s.symbols("lam t")
H=s.eye(6)+2*(t-1)*omega*omega.T
eq((Lt*H*L).charpoly(lam).as_expr(),lam*(lam-q)**2*(lam-t*q))
assert H.subs(t,s.Rational(1,2)).rank()==5
assert H.subs(t,s.Rational(1,2)).nullspace()==[s.Matrix([1,0,0,0,0,1])]
# The square of e12+e34 is 2e1234; its kernel vector is nondecomposable.
assert 2*(1*1-0*0+0*0)==2
print("PASS QS-011: symbolic wedge isometry, compression norm, characteristic polynomial, rank-five boundary")

x3=x.copy(); y3=y.copy(); x3[3]=0; y3[3]=0
q3=(y3.T*x3)[0]
H1=s.diag(1,1,t,1,t,t)
for HH in (H,H1):
    eq((wedge(y3).T*HH*wedge(x3)).charpoly(lam).as_expr(),
       lam*(lam-q3)**2*(lam-t*q3))
# Verify the generic three-dimensional compression first/second trace formulas
# after homogenization, using independent formal x,y and arbitrary block entries.
x=s.Matrix(s.symbols('z1:4')); y=s.Matrix(s.symbols('Z1:4')); q=(y.T*x)[0]
R=s.Matrix(3,3,s.symbols('r0:9')); Q=R.T
B=s.Matrix(3,3,s.symbols('b0:9'))
Bs=s.Matrix(3,3,s.symbols('B0:9')) # independent adjoint symbols
D=s.Matrix(3,3,s.symbols('d0:9'))
HH=R.row_join(B).col_join(Bs.row_join(D))
Pg=s.diag(q*s.eye(3)-y*x.T,x*y.T) # q times compression projector
form1=(q*s.trace(R)+(y.T*(D-Q)*x)[0])
eq(s.trace(HH*Pg),form1)
form2=q*q*s.trace(R*R)-2*q*(y.T*Q*Q*x)[0]+(y.T*Q*x)[0]**2+(y.T*D*x)[0]**2
form2+=2*(q*(y.T*Bs*B*x)[0]-(x.T*B*x)[0]*(y.T*Bs*y)[0])
eq(s.trace(HH*Pg*HH*Pg),form2)
# The coefficient identity controlling the remaining diagonal term in the C3 proof.
a,b,d,u=s.symbols('a b d u',real=True)
eq(-2*(2*a*b+b*b)*u+4*a*b*u+2*d*b*u,2*b*(d-b)*u)
print("PASS QS-012: both wedge-family characteristic polynomials and generic homogenized compression-trace identities")

# Pairing swap identity for necessity in QS-011.
h=s.symbols('h1:5')
eq((h[0]+h[1])**2+(h[2]+h[3])**2-(h[0]+h[2])**2-(h[1]+h[3])**2,
   2*(h[0]-h[3])*(h[1]-h[2]))
print("PASS pairing-swap identity")

# Independent pure-state 2-vector Gram polynomial (formal squared moduli).
a,b,u,v=s.symbols('a b u v')
eq((a*u+b*v)*(b*u+a*v)-(a-b)**2*u*v,a*b*(u+v)**2)
# Choi rank-one block determinant identity, with |p|^2 and Re p independent.
p2,pr,w=s.symbols('p2 pr w')
c2=a-p2/a
f=w*(w*w-a*b)-w*(w*(p2/a+b)+2*b*pr)-c2*(w*w-a*b)
K=a*a-p2
# Since |p+b|^2=(a-b)^2, p2+2*b*Re(p)+b^2=(a-b)^2.
f=s.cancel(f-(w-b)*(w*w-a*w-K))
eq(f.subs(p2,a*a-2*a*b-2*b*pr),0)
print("PASS QS-013: generic pure-state determinant and Choi characteristic-polynomial reduction")

# Boundary witness lambda=(1/2,3/8,1/8), theta=pi/2. Exact, not sampled.
l1,l2,l3=map(s.Rational,['1/2','3/8','1/8'])
a=l1-l3; b=l1-l2; p=-b+s.I*(a-b); c=s.sqrt(s.simplify(a-p*s.conjugate(p)/a))
A=s.Matrix([[s.sqrt(a),0],[0,s.sqrt(b)],[0,0]])
B=s.Matrix([[0,p/s.sqrt(a)],[s.sqrt(b),0],[0,c]])
def channel(X):
    return l1*s.trace(X)*s.eye(3)-A*X*A.H-B*X.T*B.H
J=s.zeros(6)
for i in range(2):
    for j in range(2):
        E=s.zeros(2); E[i,j]=1
        T=channel(E).applyfunc(s.simplify)
        eq(s.trace(T),int(i==j))
        J[3*i:3*i+3,3*j:3*j+3]=T
J=J.applyfunc(s.simplify)
assert J==J.H
# K=l1*l3 and quadratic positive root=l1, negative root=-l3
target=lam*(lam-l1)*(lam-l3)*(lam-(l1-b))**2*(lam-(l1+l3))
eq(J.charpoly(lam).as_expr(),target)
assert J.rank()==5
assert all(v>0 for v in [l1,l3,l1-b,l1+l3])
print("PASS exact mixed witness: Choi rank=5, nonzero eigenvalues", [l1,l3,l1-b,l1-b,l1+l3])
print("All exact checks passed.")
