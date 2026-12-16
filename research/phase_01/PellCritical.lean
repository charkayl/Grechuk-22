import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace Grechuk22.PellCritical

def normFactor (H v : ℚ) := H^2*(v+1)^3-24*H*v-40*H-32
def valueTerm (H v : ℚ) := H*v^2-H-16
def sextic (H C W v : ℚ) :=
  let F := normFactor H v
  let V := valueTerm H v
  (-normFactor H (-v))+12*H*C*V^2+48*H*C^2*V*F+64*H*C^3*F^2-64*W*C^2*(H-2)*F

theorem norm_identity (H v : ℚ) :
    normFactor H v * (-normFactor H (-v)) =
      H*(valueTerm H v)^3+128*(H-2)^3 := by
  unfold normFactor valueTerm
  ring

set_option maxHeartbeats 0 in
/-- Direct comparison with the original surface, also valid when F(v) = 0. -/
theorem normalized_surface (h K H C v y : ℚ) (hcube : h^3=H) (good : H-2 ≠ 0) :
    let F := normFactor H v
    let V := valueTerm H v
    let x := -h*(V+4*C*F)/(4*(H-2))
    let z := K*C*F/(H-2)
    64*(H-2)^3*(z^2+y^2*z+x^3-2) =
      F*(64*K*C*(H-2)^2*y^2-sextic H C (K^2) v) := by
  subst H
  dsimp [sextic, normFactor, valueTerm]
  field_simp
  ring

/-- Remainder modulo F of the numerator after all terms containing F are removed. -/
theorem pole_remainder (H C v : ℚ) :
    -normFactor H (-v)+12*H*C*(valueTerm H v)^2 -
      (12*C*H*v-36*C*H+1)*normFactor H v =
      6*H^2*(8*C*H-16*C-1)*v^2 + 96*C*H*(H-2)^2*v +
      2*(24*C*H^3-528*C*H^2+960*C*H-H^2+40*H+32) := by
  unfold normFactor valueTerm
  ring

theorem exceptional_fiber (v : ℚ) :
    sextic (-1) (-1/8) (-2/3) v=(v^2+4*v+15)^3/8 := by
  unfold sextic normFactor valueTerm
  ring

#print axioms norm_identity
#print axioms normalized_surface
#print axioms pole_remainder
#print axioms exceptional_fiber
end Grechuk22.PellCritical
