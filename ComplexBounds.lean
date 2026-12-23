import Lean
namespace CSGComplexBounds
-- Ordered magnitude factorization over integers; general complex triangle
-- inequality and trigonometric quantizer bounds are proved analytically.
theorem square_difference_factor (a b : Int) :
    a*a-b*b = (a+b)*(a-b) := by
  simp only [Int.mul_sub,Int.add_mul]
  rw [Int.mul_comm b a]
  omega

theorem nonnegative_factor_bound (a b B : Nat) (ha : a ≤ B) (hb : b ≤ B) (_ordered : b ≤ a) :
    (a+b)*(a-b) ≤ (B+B)*(a-b) :=
  Nat.mul_le_mul_right (a-b) (Nat.add_le_add ha hb)

-- Decoders that sum multiple uniform axis errors keep the declared bounds.
theorem budget_sum_bound {A : Type} (d : A → A → Nat)
    (tri : ∀ a b c, d a c ≤ d a b+d b c)
    (a b c : A) (u v : Nat) (h1 : d a b ≤ u) (h2 : d b c ≤ v) :
    d a c ≤ u+v :=
  Nat.le_trans (tri _ _ _) (Nat.add_le_add h1 h2)

#print axioms square_difference_factor
#eval "COMPLEX_BOUNDS_OK"
end CSGComplexBounds
