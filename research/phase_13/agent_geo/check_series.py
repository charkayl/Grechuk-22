"""Independent Euler/kernel/Dirichlet-coefficient check of the singular series."""
from math import comb, factorial, isqrt
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
from flint import arb, arb_poly, ctx

ctx.dps = 85


def prime_list(bound):
    flags = bytearray(b"\1") * (bound + 1)
    flags[0:2] = b"\0\0"
    for p in range(2, isqrt(bound) + 1):
        if flags[p]:
            flags[p*p::p] = b"\0" * ((bound - p*p) // p + 1)
    return [p for p, flag in enumerate(flags) if flag]


def trace_mod_three(p):
    nonresidue = next(a for a in range(2, p) if pow(a, (p-1)//2, p) != 1)
    sqrt_minus_one = pow(nonresidue, (p-1)//4, p)
    a, b = p, sqrt_minus_one
    while b*b >= p:
        a, b = b, a % b
    a = isqrt(p-b*b)
    assert a*a + b*b == p
    if b & 1:
        a, b = b, a
    if (p+1+2*a) % 8:
        a = -a
    i = -a * pow(b, -1, p) % p
    assert i*i % p == p-1 and (p+1+2*a) % 8 == 0
    choices = (1, i, p-1, p-i)
    trace = -2 * (a, b, -a, -b)[choices.index(pow(2, (p-1)//4, p))]
    if p < 3200:
        # Hasse coefficient and one small-prime exact character sum.
        j = (p-1)//4
        residue = comb(2*j, j) * pow(-2, j, p) % p
        if p > 16:
            assert trace == min(residue, p-residue) * (1 if residue < p/2 else -1)
        else:
            trace2 = 0
            for x in range(p):
                legendre = pow((x*x*x-2*x) % p, (p-1)//2, p)
                trace2 -= -1 if legendre == p-1 else legendre
            assert trace == trace2
    return next(b for b in (-2, 0, 2) if (trace-b) % 3 == 0)


def local(p):
    d = 0 if p % 3 == 2 else 2 if pow(2, (p-1)//3, p) == 1 else -1
    f = (1, -d, 1 if d else -1)
    if p % 12 == 1:
        b = trace_mod_three(p)
        g = (1, -d*b, d+b*b, -d*b, 1)
    elif p % 12 == 5:
        g = (1, 0, 0, 0, 1)
    elif p % 12 == 7:
        g = (1, 0, d, 0, 1)
    else:
        g = (1, 0, -2, 0, 1)
    return d - g[1], f, g


def rev_horner(p, coeffs):
    return sum(a*p**(len(coeffs)-1-j) for j, a in enumerate(coeffs))


def euler(bound, cutoff):
    characters = {
        1: (1, 1, 1, 1),
        5: (1, 1, -1, -1),
        7: (1, -1, 1, -1),
        11: (1, -1, -1, 1),
    }  # trivial, chi_-4, chi_-3, chi_12
    pi2 = arb.pi()**2
    values = [
        pi2 / 9,
        (arb(2).zeta(arb(1)/4)-arb(2).zeta(arb(3)/4))*5/72,
        (arb(2).zeta(arb(1)/3)-arb(2).zeta(arb(2)/3))*5/36,
        pi2/(6*arb(3).sqrt()),
    ]
    facs = ({2: (1,), 3: (1,)}, {2: (1,), 3: (1,)})
    correction = arb(2)/3
    for p in prime_list(bound):
        if p < 5:
            continue
        a, f, g = local(p)
        if p <= cutoff:
            facs[0][p], facs[1][p] = f, g
        numerator = (p+a)*rev_horner(p, f)*rev_horner(p, g)
        correction *= arb(numerator) / p**7
        for j, character in enumerate(characters[p % 12]):
            values[j] *= 1 - arb(character)/(p*p)
    assert all(v>0 for v in values)
    logs = [v.log() for v in values]
    prime_classes = [sum(c*h for c,h in zip(characters[r], logs))/4 for r in (1,5,7,11)]
    assert all(v>0 for v in prime_classes)
    error = arb(36)/bound**2
    low = -sum(c*v for c,v in zip((21,1,1,3), prime_classes)) - error
    high = sum(c*v for c,v in zip((1,-1,-1,-3), prime_classes)) + error + arb(1)/bound**3
    return correction, low.union(high), facs


def dirichlet_coefficients(facs, end):
    # No in-place Euler convolution: separate the least prime power of each n.
    spf = [0]*(end+1)
    for p in range(2, end+1):
        if not spf[p]:
            for n in range(p, end+1, p):
                if not spf[n]:
                    spf[n] = p
    local_cache = {}
    a = [0]*(end+1)
    a[1] = 1
    for n in range(2, end+1):
        p, e, m = spf[n], 0, n
        while m % p == 0:
            e += 1
            m //= p
        if not a[m]:
            continue
        row = local_cache.setdefault(p, [1])
        f = facs[p]
        while len(row) <= e:
            k = len(row)
            row.append(-sum(f[j]*row[k-j] for j in range(1,min(k+1,len(f)))))
        a[n] = a[m]*row[e]
        assert abs(a[n]) <= n
    return a


def v0_series():
    g = arb.const_euler()
    H = arb(0)
    invfactor = arb(1)
    linear = [arb(0)]
    constant = [arb(0)]
    for j in range(1, 160):
        H += arb(1)/j
        invfactor /= j*j
        s = invfactor/j
        linear.append(s)
        constant.append(-s*(2*H-2*g+arb(1)/j))
    P, Q = arb_poly(constant), arb_poly(linear)
    first = arb(1200)**160/factorial(160)**2
    assert first*340/arb(".95") < arb("1e-70")

    def evaluate(x):
        assert arb(".005") < x < 1200
        z = x.log()
        return P(x)+Q(x)*z+(z+2*g)**2/2+arb.pi()**2/6+arb(0,"1e-70")
    return evaluate


def evaluate_L(facs, d, end):
    theta, value = arb(0), arb(0)
    scale = arb(108).sqrt()/(2*arb.pi()) if d == 1 else arb(6912)/(2*arb.pi())**2
    v0 = v0_series()
    for n,a in enumerate(dirichlet_coefficients(facs, end)):
        if not a:
            continue
        x = arb(n)/scale
        if d == 1:
            f = v1 = (-x).exp()
            vzero = x.expint(1)
        else:
            z = 2*x.sqrt()
            f = 2*z.bessel_k(0)
            v1 = z*z.bessel_k(1)
            vzero = v0(x)
        theta += a*f
        value += a*(v1/n+vzero/scale)
    if d == 1:
        q = (-1/scale).exp()
        tail = q**(end+1)*((end+1)/(1-q)+q/(1-q)**2)
    else:
        z = (end/scale).sqrt()
        tail = 4*scale**2*(-2*z).exp()*(z**3/2+3*z*z/4+3*z/4+arb(3)/8)
    theta += arb(0,tail.upper())
    value += arb(0,tail.upper())
    assert theta > 0
    print(f"d={d} tail< {tail.str(10)}; theta={theta.str(17)}; L(1)={value.str(17)}", flush=True)
    return value


if __name__ == "__main__":
    bound = int(sys.argv[1]) if len(sys.argv)>1 else 10_000_000
    assert bound >= 2_000_000
    cutoff = 140_000
    corr, err, (f, g) = euler(bound, cutoff)
    print("corrector", corr.str(21), "log-tail endpoints",
          err.lower().str(15), err.upper().str(15), flush=True)
    value = corr*evaluate_L(f,1,190)*evaluate_L(g,2,cutoff)
    # Previously independently certified archimedean bounds in DensityAudit.md.
    arch = arb("13.906526115834691358").union(arb("13.906526115836105323"))
    centre = value*arch
    certified = centre*err.exp()
    print("prefix-corrected model", centre.str(20))
    print("certified model interval", certified.lower().str(24), certified.upper().str(24))
