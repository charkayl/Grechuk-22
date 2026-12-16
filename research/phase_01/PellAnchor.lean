import Mathlib.Tactic.LinearCombination

namespace Grechuk22.PellAnchor

/-- The anchored sextic agrees with the original factor equation after
clearing denominators. F and G are the two cubic norm factors. -/
theorem anchored_sextic {A : Type*} [CommRing A] (B S L V F G z : A)
    (norm : F*G=V^3-2*B^3) :
    F*(-S^3*G+3*S^2*L*V^2-3*S*L^2*V*F+L^3*F^2-z^2*B^3*S*F) =
      2*B^3*S^3-(S*V-L*F)^3-z^2*B^3*S*F^2 := by
  linear_combination (-S^3)*norm

private def horner {p : ℕ} [NeZero p] (t : Fin p) (xs : List ℕ) : Fin p :=
  xs.foldl (fun (a : Fin p) (n : ℕ) => a*t+⟨n%p,Nat.mod_lt n (NeZero.pos p)⟩) 0

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
/-- The two residue polynomials in the exact resultant log have no roots.
Their coefficients are listed in descending order. -/
theorem anchor_residue_obstructions :
    (∀ t : Fin 19, horner t [12,16,2,3,4,7,7,0,0,8,11,14,9,11,18,14,5,15,5] ≠ 0) ∧
    (∀ t : Fin 79, horner t [53,13,63,63,68,13,24,32,7,11,71,55,29,48,8,0,59,44,49,78,
      6,65,37,30,35,47,43,13,69,64,54,39,44,29,51,44,30,10,63,6,8,18,62,51,24,33,
      28,23,63,69,74,49,2,30,54,67,27,45,62,3,74] ≠ 0) := by decide +kernel

#print axioms anchored_sextic
#print axioms anchor_residue_obstructions

end Grechuk22.PellAnchor
