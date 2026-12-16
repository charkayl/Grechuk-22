import Proof
import Mathlib.Data.ZMod.Defs

/-! Certificates for the second research round. -/
namespace Grechuk22.RoundTwo

private def kCoeff {A : Type*} [CommRing A] (W B : A) := 3*W^4-256*B^8
private def cCoeff {A : Type*} [CommRing A] (R B W : A) :=
  2*R*(kCoeff W B-4*(R^4-8*B^4)*W^2)

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
private theorem residueTable :
    ∀ R B W : Fin 13, R ≠ 0 ∨ B ≠ 0 → W^2 = R^4+8*B^4 →
      B*kCoeff W B = 0 ∧ ∀ v : Fin 13, v^3 ≠ cCoeff R B W := by decide

/-- The necessary cube equation for a point off the osculation center fails
for every rational center in primitive coordinates. -/
theorem osculation_obstruction (R B W y v : ℤ)
    (primitive : (R : Fin 13) ≠ 0 ∨ (B : Fin 13) ≠ 0)
    (center : W^2 = R^4+8*B^4) :
    v^3 ≠ -2*B*(3*W^4-256*B^8)*y +
      2*R*((3*W^4-256*B^8)-4*(R^4-8*B^4)*W^2) := by
  intro candidate
  have hc := congrArg (fun n : ℤ => (n : Fin 13)) center
  have hv := congrArg (fun n : ℤ => (n : Fin 13)) candidate
  dsimp only at hc hv
  push_cast at hc hv
  obtain ⟨hz, hn⟩ := residueTable R B W primitive hc
  apply hn v
  calc
    (v : Fin 13)^3 = -2*((B : Fin 13)*kCoeff (W : Fin 13) B)*y
        + cCoeff (R : Fin 13) B W := by
          simp only [kCoeff, cCoeff, show (256 : Fin 13) = 9 by decide]
          linear_combination hv
    _ = _ := by rw [hz]; ring

/-- Exact polynomial parametrization centered at (0,1,1).
The parameter denotes the integral multiple 9x/(y-1) on the regular branch. -/
theorem osculating_identity (y : ℚ) :
    2 - ((-y^2-16*y+44)/27)*(( -y^2-16*y+44)/27+y^2) =
      (y-1)^3*(26*y+478)/729 := by ring

/-- The points (X/13, Y/13, Z/169) lie on the original affine surface. -/
theorem localized_family (n : ℤ) :
    let X := 72*n^4-168*n
    let Y := 108*n^3-239
    let Z := 676-27*(4*n^3-5)^2
    Z^2+Y^2*Z+13*X^3-2*13^4 = 0 := by dsimp; ring

/-- Algebraic certificate for a repeated root in the cubic factor construction.
The critical equation is written with s=t². -/
theorem critical_square (h s : ℚ)
    (critical : -6*h^2*s^2 + 12*(h^3+4)^2*s
      -6*h^10+288*h^7-1728*h^4-1536*h = 0) :
    (-12*h^2*s + 12*(h^3+4)^2)^2 =
      (96*(h^3-2))^2*(h^3+1) := by
  linear_combination (-24*h^2)*critical

#print axioms osculation_obstruction
#print axioms osculating_identity
#print axioms localized_family
#print axioms critical_square

end Grechuk22.RoundTwo
