import Lean

namespace ColorSharing

-- X: sites, L: one factor's labels, T: all assignments of the other factors.
-- A common color type is sufficient; for site-specific alphabets use a tagged type.
def Signature {X L T A : Type} (C : X → L → T → A) (l : L) : X → T → A :=
  fun x t => C x l t

def Equivalent {X L T A : Type} (C : X → L → T → A) (a b : L) : Prop :=
  ∀ x t, C x a t = C x b t

theorem equivalent_iff_signature {X L T A : Type} (C : X → L → T → A) (a b : L) :
    Equivalent C a b ↔ Signature C a = Signature C b := by
  constructor
  · intro h
    funext x t
    exact h x t
  · intro h x t
    exact congrFun (congrFun h x) t

theorem equivalent_refl {X L T A : Type} (C : X → L → T → A) (a : L) :
    Equivalent C a a := fun _ _ => rfl
theorem equivalent_symm {X L T A : Type} (C : X → L → T → A) {a b : L}
    (h : Equivalent C a b) : Equivalent C b a :=
  fun x t => (h x t).symm
theorem equivalent_trans {X L T A : Type} (C : X → L → T → A) {a b c : L}
    (h : Equivalent C a b) (k : Equivalent C b c) : Equivalent C a c :=
  fun x t => (h x t).trans (k x t)

def Active {X L T A : Type} (C : X → L → T → A) (x : X) : Prop :=
  ∃ a b t, C x a t ≠ C x b t

def ResponseImage {X L T A : Type} (C : X → L → T → A) :=
  { r : X → T → A // ∃ l, Signature C l = r }

def encode {X L T A : Type} (C : X → L → T → A) (l : L) : ResponseImage C :=
  ⟨Signature C l, ⟨l, rfl⟩⟩
def decode {X L T A : Type} {C : X → L → T → A}
    (r : ResponseImage C) (x : X) (t : T) : A := r.val x t

-- Unlike a finite numerical test, this is universal over every C and input.
theorem exact_reconstruction {X L T A : Type} (C : X → L → T → A)
    (l : L) (x : X) (t : T) : decode (encode C l) x t = C x l t := rfl

theorem same_code_iff {X L T A : Type} (C : X → L → T → A) (a b : L) :
    encode C a = encode C b ↔ Equivalent C a b := by
  constructor
  · intro h
    apply (equivalent_iff_signature C a b).2
    exact congrArg Subtype.val h
  · intro h
    apply Subtype.ext
    exact (equivalent_iff_signature C a b).1 h

-- Any exact recoding of the original single axis must separate distinct responses.
theorem exact_code_separates {X L T A Q : Type} (C : X → L → T → A)
    (h : L → Q) (D : X → Q → T → A)
    (lossless : ∀ x l t, D x (h l) t = C x l t)
    {a b : L} (diff : ¬ Equivalent C a b) : h a ≠ h b := by
  intro same
  apply diff
  intro x t
  rw [← lossless x a t, ← lossless x b t, same]

-- Omitting a truly active site is impossible while preserving individual outputs.
theorem inactive_can_fix {X L T A : Type} (C : X → L → T → A)
    (x : X) (inactive : ¬ Active C x) (a b : L) (t : T) :
    C x a t = C x b t := by
  apply Classical.byContradiction
  intro h
  exact inactive ⟨a, b, t, h⟩

theorem omitted_site_inactive {X L T A : Type} (C : X → L → T → A)
    (x : X) (D : T → A) (lossless : ∀ l t, D t = C x l t) :
    ¬ Active C x := by
  intro h
  obtain ⟨a,b,t,diff⟩ := h
  apply diff
  rw [← lossless a t, ← lossless b t]

-- Observing fewer sites never distinguishes previously equivalent labels.
theorem restriction_preserves_equivalence {X Y L T A : Type}
    (C : X → L → T → A) (i : Y → X) {a b : L}
    (h : Equivalent C a b) :
    Equivalent (fun y l t => C (i y) l t) a b :=
  fun y t => h (i y) t

-- Four equiprobable original labels but only two distinguishable color responses.
def exampleColor (x : Fin 3) (l : Fin 4) : Nat :=
  if x.val == 2 then 7 else (if l.val == 3 then 1 else 0)
def distribution : List Nat := (List.range 4).map fun l => if l == 3 then 1 else 0
theorem unequalClasses : distribution.count 0 = 3 ∧ distribution.count 1 = 1 := by decide
theorem uniformQuotientWrong :
    distribution.count 0 ≠ distribution.count 1 := by decide

-- Same marginal histograms under each label; different conditional responses.
def xorResponse (label context : Nat) := (label + context) % 2
theorem marginalCannotEraseXor :
    ([0,1].map (xorResponse 0)).count 0 = ([0,1].map (xorResponse 1)).count 0 ∧
    xorResponse 0 0 ≠ xorResponse 1 0 := by decide

#eval "RESPONSE_DEFINITIONS_AND_THEOREMS_OK"
#print axioms exact_reconstruction
#print axioms exact_code_separates
#print axioms omitted_site_inactive


-- A color-coordinate map cannot split exactly equivalent response classes.
theorem color_map_coarsens {X L T A B : Type} (C : X → L → T → A)
    (g : X → A → B) {a b : L} (h : Equivalent C a b) :
    Equivalent (fun x l t => g x (C x l t)) a b :=
  fun x t => congrArg (g x) (h x t)

theorem injective_color_map_equivalence {X L T A B : Type}
    (C : X → L → T → A) (g : X → A → B)
    (inj : ∀ x u v, g x u = g x v → u = v) (a b : L) :
    Equivalent (fun x l t => g x (C x l t)) a b ↔ Equivalent C a b := by
  constructor
  · intro h x t
    exact inj x _ _ (h x t)
  · exact color_map_coarsens C g

theorem color_map_active_subset {X L T A B : Type} (C : X → L → T → A)
    (g : X → A → B) (x : X)
    (h : Active (fun x l t => g x (C x l t)) x) : Active C x := by
  obtain ⟨a,b,t,diff⟩ := h
  exact ⟨a,b,t,fun same => diff (congrArg (g x) same)⟩

theorem injective_color_map_active {X L T A B : Type} (C : X → L → T → A)
    (g : X → A → B) (inj : ∀ x u v, g x u = g x v → u = v)
    (x : X) : Active (fun x l t => g x (C x l t)) x ↔ Active C x := by
  constructor
  · exact color_map_active_subset C g x
  · intro h
    obtain ⟨a,b,t,diff⟩ := h
    exact ⟨a,b,t,fun same => diff (inj x _ _ same)⟩

-- Two independent axis recodings commute at the displayed-color level.
theorem two_axes_reconstruction {L M A : Type} (C : L → M → A)
    (r : L → L) (s : M → M)
    (hr : ∀ l m, C (r l) m = C l m)
    (hs : ∀ l m, C l (s m) = C l m) (l : L) (m : M) :
    C (r l) (s m) = C l m := by
  rw [hr, hs]

-- Error accumulation by a triangle inequality, here formalized for a
-- natural-number-valued distance; real metric version is in the manuscript.
theorem two_axis_error_bound {L M A : Type} (C : L → M → A)
    (d : A → A → Nat) (triangle : ∀ a b c, d a c ≤ d a b + d b c)
    (r : L → L) (s : M → M) (u v : Nat)
    (hr : ∀ l m, d (C l m) (C (r l) m) ≤ u)
    (hs : ∀ l m, d (C l m) (C l (s m)) ≤ v) (l : L) (m : M) :
    d (C l m) (C (r l) (s m)) ≤ u + v := by
  exact Nat.le_trans (triangle _ (C (r l) m) _) (Nat.add_le_add (hr l m) (hs (r l) m))

#print axioms injective_color_map_equivalence
#print axioms injective_color_map_active
#print axioms two_axis_error_bound
end ColorSharing
