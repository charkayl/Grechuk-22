import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.IntervalCases
import Mathlib.Data.Rat.Sqrt

namespace Grechuk22.PhaseIII

variable {R : Type*} [CommRing R]

def quotientT (r t : R) : R := -2*r+3*r^2*t+(2-r^3)*t^2
def quotientL (r t : R) : R := (1-r*t)^3+2*t^3

theorem quotientCubic (r t : R) :
    (quotientT r t)^3 - 2 + (r^3-2)*(quotientL r t)^2 +
    (-3*r^2*quotientT r t + r^3+4)*quotientL r t = 0 := by
  unfold quotientT quotientL
  ring

theorem squareCover (r t s k y : R) :
    k^3*((s*quotientL r t)^2+y^2*(s*quotientL r t)-2) +
        (k*quotientT r t-s*quotientL r t)^3 =
    quotientL r t * (k^3*s*y^2 -
        (k^3*((r^3-2)*quotientL r t-3*r^2*quotientT r t+r^3+4)
        +3*k^2*s*(quotientT r t)^2-3*k*s^2*quotientT r t*quotientL r t
        +s^3*(quotientL r t)^2-k^3*s^2*quotientL r t)) := by
  unfold quotientT quotientL
  ring

theorem cuspJet (l z x1 z1 x2 y2 z2 : R) :
    12*l^4*z^2*x2-12*l^2*z*x1^2+8*l^3*z^2*y2+
      z*(3*l*x1+l^3*z1)^2-4*l^3*z*(3*l*x1+l^3*z1)*z1+
      4*l^6*z^2*z2 =
    l^2*z*(-3*x1^2+12*l^2*z*x2+8*l*z*y2-6*l^2*x1*z1
      -3*l^4*z1^2+4*l^4*z*z2) := by ring

theorem unitComposition (d u v a b : R) :
    (a*u+d*b*v)^2-d*(b*u+a*v)^2=(a^2-d*b^2)*(u^2-d*v^2) := by ring

theorem factorShift (x u v n : R) (h : u*v=x^3-2) :
    u*(v+3*n*x^2+3*n^2*x*u+n^3*u^2)=(x+n*u)^3-2 := by
  calc
    _ = u*v + (3*n*x^2*u+3*n^2*x*u^2+n^3*u^3) := by ring
    _ = _ := by rw [h]; ring

#print axioms quotientCubic
#print axioms squareCover
#print axioms cuspJet
#print axioms unitComposition
#print axioms factorShift

theorem specialElimination (x z : R) :
    3*(2*x^3-9*x*z^2+4*z^2-4) -
      (4-9*x)*(3*z^2-6*x^2+2*x-2) = -2*((8*x+1)*(3*x^2-3*x+2)) := by ring

theorem specialFiberEmpty (x z : ℚ)
    (h₁ : 2*x^3-9*x*z^2+4*z^2-4=0)
    (h₂ : 3*z^2=6*x^2-2*x+2) : False := by
  have he := specialElimination x z
  have he₂ : 3*z^2-6*x^2+2*x-2=0 := by linarith only [h₂]
  rw [h₁, he₂] at he
  have hz : (8*x+1)*(3*x^2-3*x+2)=0 := by linarith only [he]
  have hpos : 0<3*x^2-3*x+2 := by nlinarith [sq_nonneg (2*x-1)]
  rcases mul_eq_zero.mp hz with hx | hb
  · have hv : x=-(1/8 : ℚ) := by linarith only [hx]
    rw [hv] at h₂
    have hs : IsSquare (2 : ℚ) := ⟨8*z/5, by nlinarith only [h₂]⟩
    obtain ⟨m, hm⟩ := (Rat.isSquare_natCast_iff (n := 2)).mp hs
    by_cases h : m ≤ 1
    · interval_cases m <;> contradiction
    · have hle : 2 ≤ m := by omega
      have hh := Nat.mul_le_mul hle hle
      omega
  · exact (ne_of_gt hpos) hb

#print axioms specialElimination
#print axioms specialFiberEmpty

end Grechuk22.PhaseIII
