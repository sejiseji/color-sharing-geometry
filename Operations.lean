import Lean

namespace ColorSharingOperations

-- Projection intervals of two nonempty supports, with a nonempty intersection.
-- a,b are endpoints of the first interval; c,d of the second.
-- e,f bound the projection of the actual shared sites.
-- Every shared site lies in both intervals.
theorem overlapping_width_submodular (a b c d e f : Int)
    (_ha : a ≤ b) (_hc : c ≤ d) (_he : e ≤ f)
    (h1 : a ≤ e) (h2 : c ≤ e) (h3 : f ≤ b) (h4 : f ≤ d) :
    max b d - min a c + (f-e) ≤ (b-a)+(d-c) := by
  omega

-- Diagonal synchronization at the color-map level, with other factors represented by T.
def synchronize {X L T A : Type} (C : X → L → L → T → A) :
    X → L → T → A :=
  fun x z t => C x z z t

theorem diagonal_exact {X L T A : Type} (C : X → L → L → T → A)
    (x : X) (z : L) (t : T) : synchronize C x z t = C x z z t := rfl

-- Two different labels that are independently selectable cannot both be represented
-- by one shared label while preserving an injective pair of color observations.
theorem diagonal_cannot_preserve_distinct_pair {L : Type} {a b : L} (h : a ≠ b) :
    ¬ ∃ z : L, (z,z) = (a,b) := by
  intro hz
  obtain ⟨z,hz⟩ := hz
  apply h
  have h1 : z = a := congrArg Prod.fst hz
  have h2 : z = b := congrArg Prod.snd hz
  exact h1.symm.trans h2

-- One shared label; repeated synchronization is associative on the diagonal.
theorem three_factor_sync {L A : Type} (C : L → L → L → A) (z : L) :
    (fun a b => C a a b) z z = (fun a b => C a b b) z z := rfl

#print axioms overlapping_width_submodular
#print axioms diagonal_cannot_preserve_distinct_pair
#eval "OPERATIONS_OK"
end ColorSharingOperations
