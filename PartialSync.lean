import Lean
namespace PartialSync

def pairResponse {K U V : Type} (k : K) (u : U) (v : V) :
    (K × U) × (K × V) := ((k,u),(k,v))

theorem exact_partial_sync {K U V : Type} (a : K × U) (b : K × V) :
    (∃ k u v, pairResponse k u v = (a,b)) ↔ a.1 = b.1 := by
  constructor
  · intro h
    obtain ⟨k,u,v,h⟩ := h
    have h1 : k = a.1 := congrArg (fun p => p.1.1) h
    have h2 : k = b.1 := congrArg (fun p => p.2.1) h
    exact h1.symm.trans h2
  · intro h
    exact ⟨a.1,a.2,b.2,by cases a; cases b; simp_all [pairResponse]⟩

-- A shared label recoverable on both sides is constant on each connected
-- component of the bipartite support graph.
inductive Reach {X : Type} (edge : X → X → Prop) : X → X → Prop
  | refl (x : X) : Reach edge x x
  | step {x y z : X} : Reach edge x y → edge y z → Reach edge x z

theorem common_constant_on_paths {X K : Type} (edge : X → X → Prop) (k : X → K)
    (h : ∀ x y, edge x y → k x = k y) {x y : X} (p : Reach edge x y) :
    k x = k y := by
  induction p with
  | refl => rfl
  | step _ hy ih => exact ih.trans (h _ _ hy)

-- A diagonal partial synchronization preserves exactly the compatible pairs.
theorem mismatched_shared_labels_excluded {K U V : Type} (a : K × U) (b : K × V)
    (h : a.1 ≠ b.1) : ¬ ∃ k u v, pairResponse k u v = (a,b) :=
  fun p => h ((exact_partial_sync a b).1 p)

#print axioms exact_partial_sync
#print axioms common_constant_on_paths
#eval "PARTIAL_SYNC_OK"
end PartialSync
