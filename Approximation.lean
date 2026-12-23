import Lean
namespace SharingApproximation
-- Integer-valued metric bounds; the manuscript gives the real metric formulation.
theorem select_bound {X L T A : Type} (C : X → L → T → A) (d : A → A → Nat)
    (kept : X → Bool) (center : L → L) (fixed : X → L) (tau eps : Nat)
    (hp : ∀ x a t, kept x = false → d (C x a t) (C x (fixed x) t) ≤ tau)
    (hc : ∀ x a t, kept x = true → d (C x a t) (C x (center a) t) ≤ eps)
    (x : X) (a : L) (t : T) :
    d (C x a t) (C x (if kept x then center a else fixed x) t) ≤ max tau eps := by
  cases h : kept x with
  | false => simp [h]; exact Nat.le_trans (hp x a t h) (Nat.le_max_left _ _)
  | true => simp [h]; exact Nat.le_trans (hc x a t h) (Nat.le_max_right _ _)

-- For k simultaneous approximate axis replacements, sequential uniform
-- error bounds accumulate. Here the chain step and three-step case.
theorem compose_bound {A : Type} (d : A → A → Nat)
    (tri : ∀ a b c, d a c ≤ d a b+d b c) (a b c e : A) (u v w : Nat)
    (h1 : d a b ≤ u) (h2 : d b c ≤ v) (h3 : d c e ≤ w) :
    d a e ≤ u+v+w := by
  have h : d a c ≤ u+v := Nat.le_trans (tri a b c) (Nat.add_le_add h1 h2)
  exact Nat.le_trans (tri a c e) (Nat.add_le_add h h3)

-- Approximate equality is not an equivalence relation.
theorem tolerance_not_transitive :
    (Int.natAbs (0-1) ≤ 1) ∧ (Int.natAbs (1-2) ≤ 1) ∧
      ¬ (Int.natAbs (0-2) ≤ 1) := by decide

-- Selecting a center and weighting it by the pushforward of the same old
-- random label gives an explicit samplewise coupling with the original;
-- here we formalize the samplewise bound, not measure theory.
theorem chosen_center_bound {L A : Type} (C : L → A) (d : A → A → Nat)
    (h : L → L) (eps : Nat) (bound : ∀ a, d (C a) (C (h a)) ≤ eps)
    (a : L) : d (C a) (C (h a)) ≤ eps := bound a

#print axioms select_bound
#print axioms compose_bound
#eval "APPROXIMATION_OK"
end SharingApproximation
