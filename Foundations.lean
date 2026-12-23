import Lean

-- Equal one- and two-site marginals do not imply the same color tensor.
def bits : List Nat := [0, 1]
abbrev Triple := Nat × Nat × Nat
def parity : List Triple :=
  bits.flatMap fun u => bits.flatMap fun v =>
    List.replicate 2 (u, v, (u+v)%2)
def independent3 : List Triple :=
  bits.flatMap fun u => bits.flatMap fun v => bits.map fun w => (u,v,w)
def firstF (t : Triple) := t.1
def secondF (t : Triple) := t.2.1
def thirdF (t : Triple) := t.2.2
def pairHist (f g : Triple → Nat) (xs : List Triple) :=
  bits.flatMap fun x => bits.map fun y =>
    xs.countP (fun t => f t == x && g t == y)
theorem allPairMarginalsEqual :
    pairHist firstF secondF parity = pairHist firstF secondF independent3 ∧
    pairHist firstF thirdF parity = pairHist firstF thirdF independent3 ∧
    pairHist secondF thirdF parity = pairHist secondF thirdF independent3 := by native_decide
theorem distributionsDiffer :
    parity.eraseDups.length = 4 ∧ independent3.eraseDups.length = 8 := by native_decide
def allShared : List Triple := (List.range 4).flatMap fun z =>
  let u := z / 2
  let v := z % 2
  List.replicate 2 (u,v,(u+v)%2)
theorem identicalColorDistribution : parity = allShared := by native_decide
-- Exact cost arithmetic for provided 3-4-5 triangle lengths.
-- Does not formalize Euclidean geometry or minimal cost.
theorem differentDeclaredCost : (4+5 : Nat) = 9 ∧ ((3+4+5)*2/2 : Nat) = 12 ∧ (9:Nat) < 12 := by decide
#eval "FOUNDATIONS_FINITE_CHECKS_OK"
