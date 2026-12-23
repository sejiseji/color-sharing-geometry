import Lean

/- Finite evidence for the toy construction; not a proof of ATG
   or of perceptual color equivalence. -/
def labels : List Nat := List.range 4
def shared : List (Nat × Nat × Nat) :=
  labels.flatMap fun a => List.replicate 16 (a,a,a)
def independent : List (Nat × Nat × Nat) :=
  labels.flatMap fun a => labels.flatMap fun b => labels.map fun c => (a,b,c)
def first (t : Nat × Nat × Nat) := t.1
def second (t : Nat × Nat × Nat) := t.2.1
def third (t : Nat × Nat × Nat) := t.2.2
def hist (f : (Nat × Nat × Nat) → Nat) (s : List (Nat × Nat × Nat)) :=
  labels.map fun a => s.countP (fun t => f t == a)
def jointly (s : List (Nat × Nat × Nat)) :=
  labels.flatMap fun a => labels.map fun b =>
    s.countP (fun t => first t == a && second t == b)
theorem sameMarginals :
    hist first shared = hist first independent ∧
    hist second shared = hist second independent ∧
    hist third shared = hist third independent := by native_decide
theorem sharedPairs : jointly shared = [16,0,0,0,0,16,0,0,0,0,16,0,0,0,0,16] := by native_decide
theorem independentPairs : jointly independent = List.replicate 16 4 := by native_decide
def ringKeys : List (Nat × Nat) := labels.flatMap fun a => labels.map fun b => (a,b)
def reversibleCode (ab : Nat × Nat) := ((ab.1+ab.2)%4,ab.2)
def lossyCode (ab : Nat × Nat) := ((4*ab.1)%4,(6*ab.2)%4)
theorem reversibleDistinct : (ringKeys.map reversibleCode).eraseDups.length = 16 := by native_decide
theorem lossyDistinct : (ringKeys.map lossyCode).eraseDups.length = 2 := by native_decide
-- Reject confusing the two joint distributions or claiming that lossy is lossless.
theorem jointDistinguishable : jointly shared ≠ jointly independent := by native_decide
theorem finiteEncodingLoss : (ringKeys.map lossyCode).eraseDups.length ≠ 16 := by native_decide
#eval "COLOR_FINITE_CHECKS_OK"
