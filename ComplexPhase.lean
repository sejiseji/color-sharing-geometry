import Lean
namespace CSGPhase
abbrev GI := Int × Int
def add (z w : GI) : GI := (z.1+w.1,z.2+w.2)
def conj (z : GI) : GI := (z.1,-z.2)
def normSq (z : GI) : Int := z.1*z.1+z.2*z.2
def dot (z w : GI) : Int := z.1*w.1+z.2*w.2
def rotate (z : GI) : GI := (-z.2,z.1)

theorem intensity_cross_term (z w : GI) :
    normSq (add z w) = normSq z + normSq w + 2*dot z w := by
  rcases z with ⟨a,b⟩
  rcases w with ⟨c,d⟩
  simp only [normSq,add,dot,Int.add_mul,Int.mul_add]
  rw [Int.mul_comm c a,Int.mul_comm d b]
  omega

theorem rotate_preserves_intensity (z : GI) : normSq (rotate z) = normSq z := by
  rcases z with ⟨a,b⟩
  simp [normSq,rotate,Int.add_comm,Int.neg_mul,Int.mul_neg]

theorem rotate_add (z w : GI) : rotate (add z w) = add (rotate z) (rotate w) := by
  rcases z with ⟨a,b⟩
  rcases w with ⟨c,d⟩
  simp [rotate,add,Int.neg_add]

theorem common_phase_intensity (z w : GI) :
    normSq (add (rotate z) (rotate w)) = normSq (add z w) := by
  rw [← rotate_add,rotate_preserves_intensity]

theorem individual_phase_not_invariant :
    normSq (add (1,0) (1,0)) = 4 ∧ normSq (add (1,0) (-1,0)) = 0 := by decide

theorem added_interior_distinguishes :
    normSq (add (0,1) (1,0)) = normSq (add (0,-1) (1,0)) ∧
    normSq (add (0,1) (0,1)) ≠ normSq (add (0,-1) (0,1)) := by decide

def quarterPhases : List GI := [(1,0),(0,1),(-1,0),(0,-1)]
def responseTable (refs : List GI) : List (List Int) :=
  quarterPhases.map (fun z => refs.map (fun r => normSq (add z r)))
theorem interior_refines_all :
    (responseTable [(1,0),(-1,0)]).eraseDups.length = 3 ∧
    (responseTable [(1,0),(-1,0),(0,1)]).eraseDups.length = 4 := by native_decide
theorem weighted_two_site_table :
    responseTable [(1,0),(-1,0)] = [[4,0],[2,2],[0,4],[2,2]] := by native_decide
#print axioms intensity_cross_term
#print axioms common_phase_intensity
#eval "COMPLEX_PHASE_OK"
end CSGPhase
