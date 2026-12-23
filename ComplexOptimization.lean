import Lean
namespace CSGComplexOptimization
def bits := [0,1]
def absDiff (a b : Nat) := max a b - min a b
-- Scaled intensity table of phase labels 0=1, 1=i.
def one (a : Nat) := if a = 0 then 4 else 0
def coherent (a b : Nat) := if a=b then 2 else 0
def midErr (a b a' b' : Nat) :=
  absDiff (one a) (one a') + absDiff (one b) (one b') +
  absDiff (coherent a b) (coherent a' b')
def maxErr (keepA keepB : Bool) (u v : Nat) :=
  bits.foldl (fun acc a => bits.foldl
    (fun m b => max m (midErr a b (if keepA then a else u) (if keepB then b else v))) acc) 0
theorem both_frozen_fail :
  bits.all (fun u => bits.all (fun v => maxErr false false u v > 6)) = true := by native_decide
theorem one_frozen_pass :
  bits.all (fun z => maxErr true false 0 z == 6 && maxErr false true z 0 == 6) = true := by native_decide
theorem outer_freeze_fails :
  bits.all (fun z => bits.any (fun a => 3 * absDiff (one a) (one z) > 6)) = true := by native_decide
#eval "COMPLEX_OPTIMIZATION_FINITE_OK"
end CSGComplexOptimization
