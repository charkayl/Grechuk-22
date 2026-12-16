import Mathlib.Data.Rat.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Grechuk22.PellRoundThree

private def aa (t : ℚ) := 1+2*t-t^2
private def bb (t : ℚ) := 3*t^3-7*t^2-3*t-1

/-- The binary quadratic in m maps explicitly into the Mordell curve. -/
theorem slope_to_mordell (t m : ℚ) (h₁ : t-1 ≠ 0) (h₂ : 3*t+1 ≠ 0)
    (h : aa t*m^2+bb t*m+8*t^2=0) :
    let u := -4*t/((t-1)*(3*t+1))
    let v := (3*t^2+1)*(2*aa t*m+bb t)/((t-1)^3*(3*t+1)^2)
    v^2=u^3+1 := by
  dsimp only
  have hd : (2*aa t*m+bb t)^2=(t-1)^3*(3*t+1)*(3*t^2-6*t-1) := by
    unfold aa bb at *
    linear_combination 4*(1+2*t-t^2)*h
  rw [div_pow, mul_pow, hd]
  field_simp
  ring

private theorem square_ne_three (q : ℚ) : q^2 ≠ 3 := by
  intro h
  have hn : ¬ IsSquare (3 : ℚ) := by rw [Rat.isSquare_ofNat_iff]; decide +kernel
  exact hn ⟨q, by simpa [pow_two] using h.symm⟩

theorem twelfth_power_obstruction (b : ℚ) : 512*b^12 ≠ 27 := by
  intro h
  have hn : ¬ IsSquare (6 : ℚ) := by rw [Rat.isSquare_ofNat_iff]; decide +kernel
  apply hn
  refine ⟨32*b^6/3, ?_⟩
  linear_combination (-2/9 : ℚ)*h

/-- The rational point classification of the Mordell curve is an explicit
premise here. The human proof invokes the published classification. -/
theorem slope_cases
    (points : ∀ u v : ℚ, v^2=u^3+1 → u = -1 ∨ u = 0 ∨ u = 2)
    (t m : ℚ) (ht : t ≠ 0) (h : aa t*m^2+bb t*m+8*t^2=0) :
    t=1 ∨ 3*t+1=0 := by
  by_contra! bad
  have h₁ : t-1 ≠ 0 := sub_ne_zero.mpr bad.1
  have h₂ := bad.2
  have he := slope_to_mordell t m h₁ h₂ h
  rcases points _ _ he with hneg | hz | htwo
  · field_simp at hneg
    apply square_ne_three (3*(t-1)/2)
    linear_combination (-3/4 : ℚ)*hneg
  · field_simp at hz
  · field_simp at htwo
    apply square_ne_three (3*t)
    linear_combination (-3/2 : ℚ)*htwo

/-- After centering a monic quadratic square divisor and scaling by the
nonzero centered linear coefficient b, its four remainder equations
have no rational solution (conditional only on the stated classification). -/
theorem normalized_obstruction
    (points : ∀ u v : ℚ, v^2=u^3+1 → u = -1 ∨ u = 0 ∨ u = 2)
    (a b c m j : ℚ)
    (h₁ : 6*a*c=m-1)
    (h₂ : (m-1)*j=m^3-3*c^2)
    (h₃ : 6*m^2-2*j=12*(a*c^2+c-a*j))
    (h₄ : b^12*((m^2-j)^2-4*m^2*j-4*(c^3-3*c*j)) = -8) : False := by
  have hc : c ≠ 0 := by
    intro h
    subst c
    have hm : m = 1 := by linarith
    subst m
    norm_num at h₂
  have hf : 3*c^3-c^2*m^2-7*c^2*m+8*c^2+2*c*m^3-3*c*m^2+m^4-m^3=0 := by
    linear_combination (m-1)*c/2*h₃ + (m-1)*(c^2-j)*h₁ - (m-1-c)*h₂
  by_cases hm : m = 0
  · subst m
    have hfac : c^2*(3*c+8)=0 := by linear_combination hf
    have hv := (mul_eq_zero.mp hfac).resolve_left (pow_ne_zero 2 hc)
    have cval : c= -8/3 := by linarith
    subst c
    have jval : j=64/3 := by linarith
    subst j
    apply twelfth_power_obstruction b
    linear_combination (-27/8 : ℚ)*h₄
  · let t := c/m
    have ht : t ≠ 0 := div_ne_zero hc hm
    have he : aa t*m^2+bb t*m+8*t^2=0 := by
      dsimp [aa,bb,t]
      field_simp
      linear_combination m^9*hf
    rcases slope_cases points t m ht he with ht1 | ht3
    · rw [ht1] at he
      unfold aa bb at he
      have hm2 : m=2 := by nlinarith [sq_nonneg (m-2)]
      have hcm : c=m := (div_eq_one_iff_eq hm).mp ht1
      subst c
      subst m
      have hj : j= -4 := by linarith
      subst j
      norm_num at h₄
    · have htv : t= -1/3 := by linarith
      rw [htv] at he
      unfold aa bb at he
      have hm2 : m=2 := by nlinarith [sq_nonneg (m-2)]
      have hcm : c=(-1/3)*m := (div_eq_iff hm).mp htv
      subst m
      rw [hcm] at h₂ h₄
      have hj : j=20/3 := by linarith
      subst j
      apply twelfth_power_obstruction b
      linear_combination (-27/8 : ℚ)*h₄

#print axioms normalized_obstruction
#print axioms slope_to_mordell
#print axioms slope_cases
#print axioms twelfth_power_obstruction
end Grechuk22.PellRoundThree
