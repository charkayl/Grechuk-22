from flint import fmpz_poly
z=fmpz_poly([0,1]);dd=32*z**3+12*z+1
tt=64*z**4-96*z**3-4*z
assert dd.gcd(tt).degree()==0
g=18*z*dd
T=18*z*tt
# q=8/9*(z^2+t v^2-(3+t)z-(1+3t)v+3+3t), v=-1/(8z)
# Q=q*g = 16*z*dd* bracket
Q=16*z*dd*(z*z-3*z+3)+16*z*tt*(3-z)+2*dd+6*tt
# t*v^2 contribution tt/(4z), tt divisible by 4z.
qv,r=divmod(tt,4*z);assert not r
Q+=qv
C=3*g+3*T-Q
E0=(3*g+T)**2-4*g*C
E1=-2*(3*g+T)*(g+3*T)+4*Q*C
E2=(g+3*T)**2-4*T*C
disc=E1**2-4*E0*E2
print('disc',disc.factor())
print('E2',E2.factor())
H=(4*z-1)*(2*z+1)*(32*z**3+72*z**2+12*z+1)*(16*z**3-24*z**2+18*z-1)
print('H gcd Hprime',H.gcd(H.derivative()))
print('cubics factors', (128*z**3+24*z**2+1).factor(), (8*z**2-16*z-1).factor())
