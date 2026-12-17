"""Exact resultant for the moving branch-point third-intersection criterion."""
from pathlib import Path
import sys

from flint import fmpz_mpoly_ctx


ring = fmpz_mpoly_ctx.get(("y", "z", "t"))
y, z, t = ring.gens()
a, b, c = 2 * y * z, y**2 + 2 * z, z**2 - 6
Y, Z, W = b * t, -a * t - c, b
F = Z * (Y**2 + Z * W) - 2 * W**3
H = Z**2 + 2 * y * Y * Z + z * Y**2 - y**2 * Z * W - 2 * y * z * Y * W - z**2 * W**2
u, v = -z, y**2 + z
small = 3 * (u**2 + v**2) - u**4
large = 7 * u**4 - 18 * u**2 + 18 * v**2 + 36 * u * v + 108
P = 48 * small**2 - large**2
binary = F.resultant(H, 2)
assert binary == -z * (y**2 * z + z**2 - 2)**2 * b**6 * P
flex = (3 * t**4 - 12 * t**2 - 4).resultant(4 * v - 12 * t - 6 * u * t**2 - u**2 * t**3, 2)
assert flex == 64 * P
print("P =", P)
print("binary resultant = -z*(y^2*z+z^2-2)^2*(y^2+2*z)^6*P")
print("flex resultant = 64*P")
