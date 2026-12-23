import Lean
namespace SharingLaws
abbrev Rel (A B : Type) := A → B → Prop
def comp {A B C : Type} (R : Rel A B) (S : Rel B C) : Rel A C :=
  fun a c => ∃ b, R a b ∧ S b c
def union {A B : Type} (R S : Rel A B) : Rel A B := fun a b => R a b ∨ S a b
def inter {A B : Type} (R S : Rel A B) : Rel A B := fun a b => R a b ∧ S a b
def diag (A : Type) : Rel A A := Eq
def converse {A B : Type} (R : Rel A B) : Rel B A := fun b a => R a b
def projection {A B : Type} (R : Rel A B) (a : A) := ∃ b, R a b

theorem comp_assoc {A B C D : Type} (R : Rel A B) (S : Rel B C) (T : Rel C D) (a : A) (d : D) :
    comp (comp R S) T a d ↔ comp R (comp S T) a d := by
  constructor
  · intro h
    obtain ⟨c,⟨b,hr,hs⟩,ht⟩ := h
    exact ⟨b,hr,⟨c,hs,ht⟩⟩
  · intro h
    obtain ⟨b,hr,⟨c,hs,ht⟩⟩ := h
    exact ⟨c,⟨b,hr,hs⟩,ht⟩

theorem left_identity {A B : Type} (R : Rel A B) (a : A) (b : B) :
    comp (diag A) R a b ↔ R a b := by
  constructor
  · intro h
    obtain ⟨x,hx,hr⟩ := h
    exact hx ▸ hr
  · intro h
    exact ⟨a,rfl,h⟩

theorem right_identity {A B : Type} (R : Rel A B) (a : A) (b : B) :
    comp R (diag B) a b ↔ R a b := by
  constructor
  · intro h
    obtain ⟨x,hr,hx⟩ := h
    exact hx ▸ hr
  · intro h
    exact ⟨b,h,rfl⟩

theorem comp_union_left {A B C : Type} (R S : Rel A B) (T : Rel B C) (a : A) (c : C) :
    comp (union R S) T a c ↔ union (comp R T) (comp S T) a c := by
  constructor
  · intro h
    obtain ⟨b,hx,ht⟩ := h
    cases hx with
    | inl hr => exact Or.inl ⟨b,hr,ht⟩
    | inr hs => exact Or.inr ⟨b,hs,ht⟩
  · intro h
    cases h with
    | inl h => obtain ⟨b,hr,ht⟩ := h; exact ⟨b,Or.inl hr,ht⟩
    | inr h => obtain ⟨b,hs,ht⟩ := h; exact ⟨b,Or.inr hs,ht⟩

theorem comp_union_right {A B C : Type} (R : Rel A B) (S T : Rel B C) (a : A) (c : C) :
    comp R (union S T) a c ↔ union (comp R S) (comp R T) a c := by
  constructor
  · intro h
    obtain ⟨b,hr,hx⟩ := h
    cases hx with
    | inl hs => exact Or.inl ⟨b,hr,hs⟩
    | inr ht => exact Or.inr ⟨b,hr,ht⟩
  · intro h
    cases h with
    | inl h => obtain ⟨b,hr,hs⟩ := h; exact ⟨b,hr,Or.inl hs⟩
    | inr h => obtain ⟨b,hr,ht⟩ := h; exact ⟨b,hr,Or.inr ht⟩

theorem comp_inter_subset {A B C : Type} (R S : Rel A B) (T : Rel B C) (a : A) (c : C) :
    comp (inter R S) T a c → inter (comp R T) (comp S T) a c := by
  intro h
  obtain ⟨b,⟨hr,hs⟩,ht⟩ := h
  exact ⟨⟨b,hr,ht⟩,⟨b,hs,ht⟩⟩

theorem converse_reverse {A B C : Type} (R : Rel A B) (S : Rel B C) (a : A) (c : C) :
    converse (comp R S) c a ↔ comp (converse S) (converse R) c a := by
  constructor <;> intro h <;> obtain ⟨b,h1,h2⟩ := h <;> exact ⟨b,h2,h1⟩

theorem projection_union {A B : Type} (R S : Rel A B) (a : A) :
    projection (union R S) a ↔ projection R a ∨ projection S a := by
  constructor
  · intro h
    obtain ⟨b,h⟩ := h
    cases h with
    | inl hr => exact Or.inl ⟨b,hr⟩
    | inr hs => exact Or.inr ⟨b,hs⟩
  · intro h
    cases h with
    | inl h => obtain ⟨b,hr⟩ := h; exact ⟨b,Or.inl hr⟩
    | inr h => obtain ⟨b,hs⟩ := h; exact ⟨b,Or.inr hs⟩

def R0 : Rel Bool Bool := fun a b => a = false ∧ b = false
def R1 : Rel Bool Bool := fun a b => a = false ∧ b = true
theorem projection_inter_fails :
    (projection R0 false ∧ projection R1 false) ∧ ¬ projection (inter R0 R1) false := by
  constructor
  · exact ⟨⟨false,rfl,rfl⟩,⟨true,rfl,rfl⟩⟩
  · intro h
    obtain ⟨b,⟨_,h0⟩,_,h1⟩ := h
    cases b <;> simp_all

#print axioms comp_assoc
#print axioms comp_union_left
#print axioms projection_inter_fails
#eval "RELATIONAL_LAWS_OK"
end SharingLaws
