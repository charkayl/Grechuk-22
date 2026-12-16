import Mathlib.Data.Finite.Prod
import Mathlib.Data.Int.Interval
import Mathlib.Data.Set.Finite.Lattice
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Partial results on Grechuk's size-22 equation. The infinitude question is open here. -/
namespace Grechuk22

def Solves (x y z : ℤ) : Prop := z^2 + y^2*z + x^3 - 2 = 0

def solutions : Set (ℤ × ℤ × ℤ) := {p | Solves p.1 p.2.1 p.2.2}

/-- The requested proposition, recorded without assuming or asserting it. -/
def InfinitudeQuestion : Prop := solutions.Infinite

theorem factor_iff (x y z : ℤ) :
    Solves x y z ↔ z * (z + y^2) = 2 - x^3 := by
  unfold Solves
  constructor <;> intro h <;> linear_combination h

theorem vieta (x y z : ℤ) : Solves x y (-y^2-z) ↔ Solves x y z := by
  unfold Solves
  ring_nf

private theorem sq_mod_two (t : ℤ) : t^2 % 2 = t % 2 := by
  rw [pow_two, Int.mul_emod]
  have ht : t % 2 = 0 ∨ t % 2 = 1 := by omega
  rcases ht with h | h <;> simp [h]

theorem discriminant_iff (x y : ℤ) :
    (∃ z, Solves x y z) ↔ ∃ w : ℤ, w^2 = y^4 - 4*x^3 + 8 := by
  constructor
  · rintro ⟨z, hz⟩
    exact ⟨2*z+y^2, by unfold Solves at hz; linear_combination 4*hz⟩
  · rintro ⟨w, hw⟩
    have hd : w^2 - (y^2)^2 = 2*(4-2*x^3) := by linear_combination hw
    have hp : w^2 % 2 = (y^2)^2 % 2 := by omega
    rw [sq_mod_two, sq_mod_two] at hp
    let z := (w-y^2)/2
    have he : w = 2*z+y^2 := by dsimp [z]; omega
    refine ⟨z, ?_⟩
    rw [he] at hw
    unfold Solves
    nlinarith only [hw]

private theorem two_sub_cube_ne_zero (x : ℤ) : 2 - x^3 ≠ 0 := by
  by_cases h : x ≤ 1
  · by_cases hn : x ≤ 0
    · nlinarith [mul_nonpos_of_nonneg_of_nonpos (sq_nonneg x) hn]
    · interval_cases x
      decide
  · have h' : 2 ≤ x := by omega
    have hc := pow_le_pow_left₀ (show 0 ≤ (2:ℤ) by decide) h' 3
    norm_num at hc
    omega

private theorem divisor_bounds {d n : ℤ} (hd : d ∣ n) (hn : n ≠ 0) :
    -(n.natAbs : ℤ) ≤ d ∧ d ≤ (n.natAbs : ℤ) := by
  have h := Int.natAbs_le_of_dvd_ne_zero hd hn
  rcases Int.natAbs_eq d with hh | hh <;> omega

def fiber (x : ℤ) : Set (ℤ × ℤ × ℤ) := {p | p.1 = x ∧ p ∈ solutions}

theorem finite_fiber (x : ℤ) : (fiber x).Finite := by
  let M : ℤ := (2-x^3).natAbs
  apply ((Set.finite_singleton x).prod
    ((Set.finite_Icc (-2*M-1) (2*M+1)).prod (Set.finite_Icc (-M) M))).subset
  rintro ⟨u,y,z⟩ ⟨rfl, h⟩
  have hf := (factor_iff u y z).mp h
  have hn := two_sub_cube_ne_zero u
  have hz := divisor_bounds (show z ∣ 2-u^3 from ⟨_, hf.symm⟩) hn
  have hk := divisor_bounds (show z+y^2 ∣ 2-u^3 from ⟨z, by rw [← hf, mul_comm]⟩) hn
  refine ⟨rfl, ⟨?_, ?_⟩, hz⟩ <;> dsimp [M] <;>
    nlinarith [sq_nonneg (2*y-1), sq_nonneg (2*y+1)]

/-- Abscissas admitting a signed factor pair whose difference is an integer square. -/
def admissibleX : Set ℤ :=
  {x | ∃ d e y : ℤ, d*e = 2-x^3 ∧ e-d = y^2}

theorem abscissas_eq : Prod.fst '' solutions = admissibleX := by
  ext x
  constructor
  · rintro ⟨⟨u,y,z⟩, hs, rfl⟩
    exact ⟨z, z+y^2, y, (factor_iff u y z).mp hs, by ring⟩
  · rintro ⟨d,e,y,hp,hd⟩
    refine ⟨(x,y,d), (factor_iff x y d).mpr ?_, rfl⟩
    have he : d+y^2 = e := by omega
    rwa [he]

theorem infinitude_iff_factor_pairs : solutions.Infinite ↔ admissibleX.Infinite := by
  constructor
  · intro hs hx
    have hu := hx.biUnion (t := fiber) (fun x _ => finite_fiber x)
    apply hs
    apply hu.subset
    intro p hp
    have hx' : p.1 ∈ admissibleX := abscissas_eq ▸ ⟨p, hp, rfl⟩
    exact Set.mem_iUnion.2 ⟨p.1, Set.mem_iUnion.2 ⟨hx', rfl, hp⟩⟩
  · intro hx hs
    apply hx
    rw [← abscissas_eq]
    exact hs.image Prod.fst

/-- The cubic-field factorization used in the attempted Pell construction. -/
theorem norm_identity (t : ℤ) :
    (t^3 + 27*t^2 + 171*t - 383)*(t^3 - 27*t^2 + 171*t + 383)
      = 2000000 - (129-t^2)^3 := by ring

/-- Both choices of sign on the tangent at (3,5) fail to give an integer solution. -/
theorem excluded_tangent (x y z : ℤ) (hs : Solves x y z) :
    5*y^2 ≠ 31-27*x ∧ 5*y^2 ≠ 27*x-31 := by
  constructor
  · intro h
    have hm := Int.mul_emod y y 3
    have hr : y%3 = 0 ∨ y%3 = 1 ∨ y%3 = 2 := by omega
    rw [← pow_two] at hm
    rcases hr with hr | hr | hr <;> rw [hr] at hm <;> norm_num at hm <;> omega
  · intro h
    have hD := ((discriminant_iff x y).mp ⟨z, hs⟩)
    obtain ⟨w,hw⟩ := hD
    have hi : 25*w^2 = (x-3)^2*(129-100*x) := by
      linear_combination 25*hw + (5*y^2 + 27*x-31)*h
    have hx : 2 ≤ x := by nlinarith [sq_nonneg y]
    have hh : x = 3 := by
      by_contra hne
      have hpos : 0 < (x-3)^2 := sq_pos_of_ne_zero (by omega)
      have hneg : (x-3)^2*(129-100*x) < 0 := mul_neg_of_pos_of_neg hpos (by omega)
      nlinarith [sq_nonneg w]
    subst x
    have hy : y^2 = 10 := by omega
    have hbounds : -3 ≤ y ∧ y ≤ 3 := by
      constructor
      · by_contra hh
        nlinarith [mul_nonneg (show 0 ≤ -y-4 by omega) (show 0 ≤ -y+4 by omega)]
      · by_contra hh
        nlinarith [mul_nonneg (show 0 ≤ y-4 by omega) (show 0 ≤ y+4 by omega)]
    obtain ⟨_,_⟩ := hbounds
    interval_cases y <;> norm_num at hy

theorem sample_solutions :
    Solves (-2212) 301 68169 ∧ Solves 4557 890 (-146603) := by
  unfold Solves
  decide

/-- Denominators of rational Mordell points in the tangent construction. -/
theorem tangent_denominator (U V W r s x y e : ℤ) (hpos : 0 < W)
    (hbez : r*U+s*W = 1)
    (ht : U^3+4*W^6-3*U^2*W^2*x = e*V*W^3*y^2) : W = 1 := by
  have hU : U^3 = W*(e*V*W^2*y^2-4*W^5+3*U^2*W*x) := by linear_combination ht
  have hd : W ∣ (1:ℤ) := by
    refine ⟨r^3*(e*V*W^2*y^2-4*W^5+3*U^2*W*x)
      + 3*(r*U)^2*s + 3*r*U*s^2*W + s^3*W^2, ?_⟩
    calc
      1 = (r*U+s*W)^3 := by rw [hbez]; norm_num
      _ = r^3*U^3 + W*(3*(r*U)^2*s + 3*r*U*s^2*W + s^3*W^2) := by ring
      _ = _ := by rw [hU]; ring
  have hb := (divisor_bounds hd (by decide)).2
  norm_num at hb
  omega

/-- Coefficients of degrees 8, 10 and 12 in w²+4x³-y⁴-8, reduced mod 11.
The coefficients of degrees 2, 4 and 6 have already been solved for u, v, w. -/
def coefficientSystem (q a b p : ℤ) : Prop :=
  let u := -3*b
  let v := (3*(q^4-12*a-21*b^2)) % 11
  let w := (3*(4*q^3*p-24*a*b-4*b^3-2*u*v)) % 11
  (v^2+2*u*w+12*a^2+12*a*b^2-6*q^2*p^2)%11 = 0 ∧
  (2*v*w+12*a^2*b-4*q*p^3)%11 = 0 ∧ (w^2+4*a^3-p^4)%11 = 0

instance (q a b p : ℤ) : Decidable (coefficientSystem q a b p) := by
  unfold coefficientSystem
  infer_instance

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
theorem coefficient_obstruction_mod11 :
    (∀ a b p : Fin 11, ¬ coefficientSystem 1 a.val b.val p.val) ∧
    (∀ a b p : Fin 11, coefficientSystem 0 a.val b.val p.val →
      a = 0 ∧ b = 0 ∧ p = 0) := by decide

#print InfinitudeQuestion
#check infinitude_iff_factor_pairs
#print axioms factor_iff
#print axioms vieta
#print axioms discriminant_iff
#print axioms finite_fiber
#print axioms abscissas_eq
#print axioms infinitude_iff_factor_pairs
#print axioms norm_identity
#print axioms excluded_tangent
#print axioms sample_solutions
#print axioms tangent_denominator
#print axioms coefficient_obstruction_mod11

end Grechuk22
