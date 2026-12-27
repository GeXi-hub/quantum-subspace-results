"""Independent exact Pauli-block checks for QS-014."""
import sympy as s
I=s.I
sigma=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
id2=s.eye(2)
for i,A in enumerate(sigma):
    assert A*A==id2
    for j,B in enumerate(sigma):
        if i!=j: assert A*B+B*A==s.zeros(2)
D=sum((s.kronecker_product(A.T,A) for A in sigma),s.zeros(4))
F=sum((s.kronecker_product(A.T,B) for A,B in zip(sigma,[sigma[0],-sigma[1],sigma[2]])),s.zeros(4))
z=s.symbols('z')
assert s.factor(D.charpoly(z).as_expr())==(z-3)*(z+1)**3
assert s.factor(F.charpoly(z).as_expr())==(z-1)**3*(z+3)
# Four-dimensional output block: characteristic polynomial in independent
# square-root parameters, then impose t+(1-t)=1.
p,q=s.symbols("p q")
M=(p*D).row_join(q*s.eye(4)).col_join((q*s.eye(4)).row_join(-p*D))
target=(z*z-9*p*p-q*q)*(z*z-p*p-q*q)**3
assert s.expand(M.charpoly(z).as_expr()-target)==0
# Pauli identities in full 4-dimensional block
H0=s.zeros(2).row_join(id2).col_join(id2.row_join(s.zeros(2)))
G=[s.diag(A,-A) for A in sigma]
for A in G: assert A*H0+H0*A==s.zeros(4)
assert H0*H0==s.eye(4)
# Two explicit singular-block choices: kappa=2, kappa=3.
assert ((s.Rational(3,2)*s.eye(4)+s.Rational(1,2)*F).rank())==3
p0=s.sqrt(s.Rational(3,8)); q0=s.sqrt(s.Rational(5,8))
M0=M.subs({p:p0,q:q0})
assert (2*s.eye(8)+M0).rank()==7
# Exact ratio solution in the variable kappa; positive at kappa>2,
# t=[((k+1)/(k-1))^2-1]/8 = k/(2*(k-1)^2).
k=s.symbols('k',positive=True)
assert s.simplify((((k+1)/(k-1))**2-1)/8-k/(2*(k-1)**2))==0
print("PASS Pauli two-orientation spectra, four-dimensional Choi block polynomial and anticommutation")
print("PASS singular block ranks 3/4 at weight-ratio 2 and 7/8 at weight-ratio 3")
print("PASS exact ratio threshold identity t=kappa/(2*(kappa-1)^2)")
