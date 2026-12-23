import Lean
namespace CSGComplexOps
abbrev GI := Int × Int
def add (z w : GI) : GI := (z.1+w.1,z.2+w.2)
def normSq (z : GI) : Int := z.1*z.1+z.2*z.2
def probe (z r : GI) := normSq (add z r)
theorem probe0 (z : GI) : probe z (0,0) = normSq z := by simp [probe,add]
theorem probe1 (z : GI) : probe z (1,0) = normSq z + 2*z.1 + 1 := by
  rcases z with ⟨a,b⟩
  simp only [probe,add,normSq,Int.add_zero,Int.add_mul,Int.mul_add,Int.mul_one,Int.one_mul]
  omega
theorem probeI (z : GI) : probe z (0,1) = normSq z + 2*z.2 + 1 := by
  rcases z with ⟨a,b⟩
  simp only [probe,add,normSq,Int.add_zero,Int.add_mul,Int.mul_add,Int.mul_one,Int.one_mul]
  omega

theorem three_probes_injective (z w : GI)
    (h0 : probe z (0,0) = probe w (0,0))
    (h1 : probe z (1,0) = probe w (1,0))
    (hi : probe z (0,1) = probe w (0,1)) : z = w := by
  rw [probe0 z,probe0 w] at h0
  rw [probe1 z,probe1 w] at h1
  rw [probeI z,probeI w] at hi
  apply Prod.ext
  · omega
  · omega
theorem intensity_equivalence_not_additive :
  normSq (1,0) = normSq (-1,0) ∧
  probe (1,0) (1,0) ≠ probe (-1,0) (1,0) := by decide

#print axioms three_probes_injective
#eval "COMPLEX_OPERATIONS_OK"
end CSGComplexOps
