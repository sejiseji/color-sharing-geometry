import Lean
namespace SharingOptimization

-- For a given site, a valid fixed representative is one covering every label.
def CanFreeze {X L : Type} (d : X → L → L → Nat) (eps : Nat) (x : X) :=
  ∃ b, ∀ a, d x a b ≤ eps

def Mandatory {X L : Type} (d : X → L → L → Nat) (eps : Nat) (x : X) :=
  ¬ CanFreeze d eps x

-- Every feasible plan must retain every mandatory site.
theorem mandatory_must_keep {X L : Type} (d : X → L → L → Nat) (eps : Nat)
    (kept : X → Prop)
    (feasible : ∀ x, ¬ kept x → CanFreeze d eps x) (x : X)
    (mandatory : Mandatory d eps x) : kept x := by
  apply Classical.byContradiction
  intro h
  exact mandatory (feasible x h)

-- Removing sites cannot violate a uniform cover constraint.
def Covers {X L : Type} (d : X → L → L → Nat) (eps : Nat)
    (sites : X → Prop) (centers : L → Prop) :=
  ∀ a, ∃ b, centers b ∧ ∀ x, sites x → d x a b ≤ eps

theorem cover_monotone {X L : Type} (d : X → L → L → Nat) (eps : Nat)
    (S T : X → Prop) (Q : L → Prop) (incl : ∀ x, S x → T x)
    (h : Covers d eps T Q) : Covers d eps S Q := by
  intro a
  obtain ⟨b,hb,hall⟩ := h a
  exact ⟨b,hb,fun x hx => hall x (incl x hx)⟩

theorem every_feasible_cover_covers_mandatory {X L : Type}
    (d : X → L → L → Nat) (eps : Nat) (kept : X → Prop) (Q : L → Prop)
    (freeze : ∀ x, ¬ kept x → CanFreeze d eps x)
    (cover : Covers d eps kept Q) : Covers d eps (Mandatory d eps) Q :=
  cover_monotone d eps _ kept Q (fun x h => mandatory_must_keep d eps kept freeze x h) cover

#print axioms cover_monotone
#print axioms every_feasible_cover_covers_mandatory
#eval "OPTIMIZATION_STRUCTURE_OK"
end SharingOptimization
