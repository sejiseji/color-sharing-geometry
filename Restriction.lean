import Lean

namespace ColorSharingRestriction
def SameOn {X L T A : Type} (C : X → L → T → A)
    (S : X → Prop) (a b : L) : Prop :=
  ∀ x, S x → ∀ t, C x a t = C x b t

-- Equivalence of responses on two regions is exactly equivalence on their union.
theorem union_equivalence {X L T A : Type} (C : X → L → T → A)
    (S U : X → Prop) (a b : L) :
    SameOn C (fun x => S x ∨ U x) a b ↔ SameOn C S a b ∧ SameOn C U a b := by
  constructor
  · intro h
    exact ⟨fun x hx t => h x (Or.inl hx) t,
           fun x hx t => h x (Or.inr hx) t⟩
  · intro h x hx t
    cases hx with
    | inl hs => exact h.1 x hs t
    | inr hu => exact h.2 x hu t

theorem smaller_region_coarsens {X L T A : Type} (C : X → L → T → A)
    (S U : X → Prop) (inc : ∀ x, S x → U x) (a b : L)
    (h : SameOn C U a b) : SameOn C S a b :=
  fun x hx t => h x (inc x hx) t

-- Observation-site restriction and state restriction commute exactly.
theorem restrictions_commute {X Y L M T A : Type}
    (C : X → L → T → A) (i : Y → X) (j : M → L) (x : Y) (a : M) (t : T) :
    (fun x a t => C x (j a) t) (i x) a t =
      (fun x a t => C (i x) a t) x (j a) t := rfl

-- On a covering partition, the combined responses uniquely determine
-- the global response, without claiming that the underlying label is identifiable.
theorem cover_determines_global {X L T A : Type} (C : X → L → T → A)
    (S U : X → Prop) (cover : ∀ x, S x ∨ U x) (a b : L)
    (hS : SameOn C S a b) (hU : SameOn C U a b) :
    ∀ x t, C x a t = C x b t := by
  intro x t
  exact (union_equivalence C S U a b).2 ⟨hS,hU⟩ x (cover x) t

def FeasiblePair {L A B : Type} (r : L → A) (s : L → B) (a : A) (b : B) : Prop :=
  ∃ z, r z = a ∧ s z = b

def IndividuallyFeasible {L A B : Type} (r : L → A) (s : L → B)
    (a : A) (b : B) : Prop :=
  (∃ z, r z = a) ∧ (∃ z, s z = b)

theorem original_subset_of_split {L A B : Type} (r : L → A) (s : L → B)
    (a : A) (b : B) (h : FeasiblePair r s a b) :
    IndividuallyFeasible r s a b := by
  obtain ⟨z,hr,hs⟩ := h
  exact ⟨⟨z,hr⟩,⟨z,hs⟩⟩

-- A pair absent from the original but feasible independently is an obstruction
-- to exact preservation of the response-image by an independent split.
theorem incompatible_pair_obstructs_split {L A B : Type} (r : L → A) (s : L → B)
    (a : A) (b : B) (h : IndividuallyFeasible r s a b)
    (absent : ¬ FeasiblePair r s a b) :
    ¬ ∀ x y, IndividuallyFeasible r s x y → FeasiblePair r s x y := by
  intro stays
  exact absent (stays a b h)

-- No color-pattern choice with a common binary label can independently choose 0 and 1.
theorem shared_binary_obstruction :
    ¬ FeasiblePair (fun (z : Bool) => z) (fun z => z) false true := by
  intro h
  obtain ⟨z,h1,h2⟩ := h
  cases z <;> simp_all

-- Two independent components packed into a single product label can be split exactly.
theorem product_label_split {A B : Type} (a : A) (b : B) :
    FeasiblePair (fun (z : A × B) => z.1) (fun z => z.2) a b :=
  ⟨(a,b),rfl,rfl⟩

#print axioms union_equivalence
#print axioms cover_determines_global
#print axioms product_label_split
#eval "RESTRICTION_OK"
end ColorSharingRestriction
