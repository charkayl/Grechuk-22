"""Integer check extracted from Zero_Series_Audit.md. Run with assertions."""
if not __debug__:
    raise SystemExit("Enable Python assertions")

from math import prod

ds = (2, 5, 6, 8, 9, 12)
B = 10**6
flags = bytearray([1]) * (B+1)
scale = 10**25
lo = hi = scale
for p in range(2, B+1):
    if not flags[p]:
        continue
    if p*p <= B:
        flags[p*p::p] = bytes(1 + (B-p*p)//p)
    a, b = (p+6)*(p-1)**6, p**7
    lo = lo*a//b
    hi = (hi*a+b-1)//b
den = 720 * prod(ds)
assert lo*(B-21)*10**15 > 108091*B*scale*den
assert hi*10**15 < 108094*scale*den
print(lo, hi, den)

for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
    m = prev = 1
    k = 0
    while m*p <= 2048:
        k += 1
        m *= p
        cnt = [0]*m
        for x in range(m):
            cnt[(-x**3) % m] += 1
        nz = sum(cnt[z*(z+y*y) % m] for y in range(m) for z in range(m))
        j, d0 = divmod(k-1, 12)
        target = (p-1)*p**(2*k-2-j) if d0+1 in ds else 0
        assert nz-p*p*prev == target, (p, k)
        prev = nz
