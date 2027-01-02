import Lean
namespace SharingColorCertifiedThreshold

-- Integer channel intervals, e.g. an 8-bit channel in a fixed-width bin.
def gap (a b : Int) : Nat := Int.natAbs (a - b)
def low (x y : Int) (r : Nat) : Nat := gap x y - r
def high (x y : Int) (r : Nat) : Nat := gap x y + r

theorem channel_bound (a b x y : Int) (r : Nat)
    (ha : x ≤ a ∧ a ≤ x + (r : Int))
    (hb : y ≤ b ∧ b ≤ y + (r : Int)) :
    low x y r ≤ gap a b ∧ gap a b ≤ high x y r := by
  unfold low high gap
  omega

theorem square_monotone (a lo hi : Nat) (h : lo ≤ a ∧ a ≤ hi) :
    lo * lo ≤ a * a ∧ a * a ≤ hi * hi := by
  exact ⟨Nat.mul_le_mul h.1 h.1, Nat.mul_le_mul h.2 h.2⟩

-- Squared Euclidean distance on three *integer* channels.
def dist2 (a b : Int × Int × Int) : Nat :=
    gap a.1 b.1 * gap a.1 b.1 +
    gap a.2.1 b.2.1 * gap a.2.1 b.2.1 +
    gap a.2.2 b.2.2 * gap a.2.2 b.2.2

def lo2 (x y : Int × Int × Int) (r : Nat) : Nat :=
    low x.1 y.1 r * low x.1 y.1 r +
    low x.2.1 y.2.1 r * low x.2.1 y.2.1 r +
    low x.2.2 y.2.2 r * low x.2.2 y.2.2 r

def hi2 (x y : Int × Int × Int) (r : Nat) : Nat :=
    high x.1 y.1 r * high x.1 y.1 r +
    high x.2.1 y.2.1 r * high x.2.1 y.2.1 r +
    high x.2.2 y.2.2 r * high x.2.2 y.2.2 r

def InBin (a x : Int × Int × Int) (r : Nat) : Prop :=
    (x.1 ≤ a.1 ∧ a.1 ≤ x.1 + (r : Int)) ∧
    (x.2.1 ≤ a.2.1 ∧ a.2.1 ≤ x.2.1 + (r : Int)) ∧
    (x.2.2 ≤ a.2.2 ∧ a.2.2 ≤ x.2.2 + (r : Int))

theorem rgb_box_bound (a b x y : Int × Int × Int) (r : Nat)
    (ha : InBin a x r) (hb : InBin b y r) :
    lo2 x y r ≤ dist2 a b ∧ dist2 a b ≤ hi2 x y r := by
  have h1 := square_monotone _ _ _ (channel_bound a.1 b.1 x.1 y.1 r ha.1 hb.1)
  have h2 := square_monotone _ _ _ (channel_bound a.2.1 b.2.1 x.2.1 y.2.1 r ha.2.1 hb.2.1)
  have h3 := square_monotone _ _ _ (channel_bound a.2.2 b.2.2 x.2.2 y.2.2 r ha.2.2 hb.2.2)
  unfold lo2 hi2 dist2
  exact ⟨Nat.add_le_add (Nat.add_le_add h1.1 h2.1) h3.1,
         Nat.add_le_add (Nat.add_le_add h1.2 h2.2) h3.2⟩

-- The actual exact distance is evaluated only in the ambiguous interval.
def certified (lo hi radius2 : Nat) (exact : Unit → Nat) : Bool :=
  if hi ≤ radius2 then true else if radius2 < lo then false else decide (exact () ≤ radius2)

theorem certified_same (lo hi radius2 d : Nat) (h : lo ≤ d ∧ d ≤ hi) :
    certified lo hi radius2 (fun _ => d) = decide (d ≤ radius2) := by
  unfold certified
  split <;> rename_i h1
  · simp [show d ≤ radius2 by omega]
  · split <;> rename_i h2
    · simp [show ¬ d ≤ radius2 by omega]
    · rfl

theorem rgb_certified_same (a b x y : Int × Int × Int) (r threshold : Nat)
    (ha : InBin a x r) (hb : InBin b y r) :
    certified (lo2 x y r) (hi2 x y r) threshold (fun _ => dist2 a b) =
    decide (dist2 a b ≤ threshold) :=
  certified_same _ _ _ _ (rgb_box_bound a b x y r ha hb)

-- The implementation's floor-bin representative really obeys the interval.
theorem floor_bin (a s : Nat) (hs : 0 < s) :
    (s * (a / s) : Nat) ≤ a ∧ a ≤ s * (a / s) + (s - 1) := by
  have h := Nat.div_add_mod a s
  have hm := Nat.mod_lt a hs
  omega

def asInt (a : Nat × Nat × Nat) : Int × Int × Int :=
  ((a.1 : Int), (a.2.1 : Int), (a.2.2 : Int))
def bucketRGB (a : Nat × Nat × Nat) (s : Nat) : Int × Int × Int :=
  asInt (s * (a.1 / s), s * (a.2.1 / s), s * (a.2.2 / s))

theorem actual_bucket (a : Nat × Nat × Nat) (s : Nat) (hs : 0 < s) :
    InBin (asInt a) (bucketRGB a s) (s-1) := by
  have h1 := floor_bin a.1 s hs
  have h2 := floor_bin a.2.1 s hs
  have h3 := floor_bin a.2.2 s hs
  unfold InBin bucketRGB asInt
  simp only
  omega

theorem floor_rgb_certified_same (a b : Nat × Nat × Nat) (s threshold : Nat)
    (hs : 0 < s) :
    certified (lo2 (bucketRGB a s) (bucketRGB b s) (s-1))
      (hi2 (bucketRGB a s) (bucketRGB b s) (s-1)) threshold
      (fun _ => dist2 (asInt a) (asInt b)) =
    decide (dist2 (asInt a) (asInt b) ≤ threshold) :=
  rgb_certified_same _ _ _ _ _ _ (actual_bucket a s hs) (actual_bucket b s hs)

-- Every sitewise decision identical => all-site feasibility identical.
theorem all_sites_same {X : Type} (D C : X → Bool) (h : ∀ x, C x = D x) :
    (∀ x, C x = true) ↔ (∀ x, D x = true) := by
  constructor
  · intro hC x; rw [← h x]; exact hC x
  · intro hD x; rw [h x]; exact hD x

-- Equal buckets do not imply exact equality. Naive representative comparison fails.
theorem same_bucket_false_accept :
    dist2 (0, 0, 0) (7, 7, 7) = 147 ∧ dist2 (0, 0, 0) (0, 0, 0) = 0 := by decide

#print axioms channel_bound
#print axioms rgb_box_bound
#print axioms rgb_certified_same
#print axioms all_sites_same
#print axioms floor_rgb_certified_same
#eval "CERTIFIED_THRESHOLD_OK"
end SharingColorCertifiedThreshold
