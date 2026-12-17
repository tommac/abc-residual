"""Exact seed and sample local calculations for the residual-conductor note."""
from math import gcd

if not __debug__:
    raise RuntimeError("Run without optimization.")


def valuation(n, p):
    assert n != 0
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def invariants(model):
    a1, a2, a3, a4, a6 = model
    b2, b4, b6 = a1*a1+4*a2, 2*a4+a1*a3, a3*a3+4*a6
    b8 = a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
    return b2*b2-24*b4, -b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6


def seed():
    assert invariants((1,-1,0,1,0)) == (-39,-55)
    assert 1+sum(
        (y*y+x*y-x*x*x+x*x-x) % 7 == 0
        for x in range(7) for y in range(7)
    ) == 8
    assert all((x*x+1) % 3 for x in range(3))
    print("Seed: Delta=-55, c4=-39, #E(F_7)=8, irreducible Frobenius polynomial mod 3.")


def gaussian_power(x, y, degree):
    real, imaginary = 1, 0
    for _ in range(degree):
        real, imaginary = real*y-imaginary*x, real*x+imaginary*y
    return imaginary, real


def p_factors(n):
    p = 2
    while p*p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        yield n


def check_factors():
    # Homogeneous identities of degree n are determined by n+1
    # distinct affine evaluations.
    for ell in (3, 5):
        for P in range(2*ell+1):
            ratio = sum((-P*P)**i for i in range(ell))
            assert P**(2*ell)+1 == (P*P+1)*ratio
    for d in (2, 4, 6, 8):
        for x in range(2*d+1):
            A,B = gaussian_power(x, 1, d)
            assert A*A+B*B == (x*x+1)**d
    for degree, cusps, genus in [(12*24,4*6,13),(60*48,12*10,181)]:
        assert 12*(genus-1)==degree-6*cusps
    print("Gaussian identities, residual factors and genus arithmetic passed.")


def check_samples():
    tested=0
    local=0
    for ell, torsion in [(3,8),(5,12)]:
        n=8
        for d in (2,4,6,8):
            for c in range(2,18):
                for a in range(1,c//2+1):
                    if gcd(a,c)!=1:
                        continue
                    x,y=a**n,c**n
                    P,Q=gaussian_power(x,y,d)
                    g=gcd(P,Q)
                    assert g==(1 if (x+y)%2 else 2**(d//2))
                    assert P>0 and Q>7*P
                    u,v=(P//g)**ell,(Q//g)**ell
                    if torsion==12:
                        a1=u**4+2*u**3*v-2*u*u*v*v+2*u*v**3-v**4
                        a2=v*u*u*(u-v)*(u*u+v*v)*(u*u-u*v+v*v)
                        a3=a2*u**3*(u+v)
                        c4,disc=invariants((a1,a2,a3,0,0))
                    else:
                        L,M=u*u-v*v,2*u*v
                        assert (L**4+M**4-1)%4==0 and (L**4*M**4)%16==0
                        c4,disc=invariants((1,(L**4+M**4-1)//4,0,L**4*M**4//16,0))
                    assert gcd(c4,disc)==1
                    for p in set(p_factors(a*(c-a)*c))|{ell}:
                        assert (u*v)%p==0
                        assert valuation(disc,p)==torsion*valuation(u*v,p)
                        assert valuation(disc,p)%ell==0
                        local+=1
                    tested+=1
    print(f"Checked {tested} model specializations and {local} exact input-prime or ell valuations.")


if __name__=="__main__":
    seed()
    check_factors()
    check_samples()
