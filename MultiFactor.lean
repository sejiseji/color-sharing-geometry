import Lean
namespace MultiFactor
def bits := [0,1]
def absDiff (a b : Nat) := max a b - min a b
def maxErr (keepA keepB : Bool) (fixA fixB : Nat) :=
  bits.foldl (fun acc a => bits.foldl
    (fun m b => max m (absDiff a (if keepA then a else fixA) +
                       absDiff b (if keepB then b else fixB))) acc) 0
theorem bothFrozenFails :
  bits.all (fun a => bits.all (fun b => maxErr false false a b > 1)) = true := by native_decide
theorem oneRemainingPasses :
  bits.all (fun k => maxErr true false 0 k == 1 && maxErr false true k 0 == 1) = true := by native_decide
theorem outerFrozenFails :
  bits.all (fun k => bits.any (fun a => absDiff (2*a) (2*k) > 1)) = true := by native_decide
theorem costFlip : (1 : Nat) < 10 ∧ (10 : Nat) > 1 := by decide
#eval "MULTIFACTOR_FINITE_WITNESS_OK"
end MultiFactor
