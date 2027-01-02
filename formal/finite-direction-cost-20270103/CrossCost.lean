import Std

/- Finite rational directions may use separately cleared positive denominators.
   All theorem statements here are integer arithmetic on projected endpoints.
   No continuum averaging or tensor-runtime claim. -/
namespace CrossCost

def width (a b : Int) : Int := b-a
def hull (a b c d : Int) : Int := max b d - min a c
def overlap (a b c d : Int) : Int := max 0 (min b d - max a c)
def gap (a b c d : Int) : Int := max 0 (max a c - min b d)

theorem interval_split (a b c d : Int) (hab : a ≤ b) (hcd : c ≤ d) :
    hull a b c d = width a b + width c d - overlap a b c d + gap a b c d := by
  unfold hull width overlap gap
  omega

theorem overlap_gap_nonneg (a b c d : Int) :
    0 ≤ overlap a b c d ∧ 0 ≤ gap a b c d := by
  unfold overlap gap
  omega

theorem overlap_gap_exclusive (a b c d : Int) :
    overlap a b c d = 0 ∨ gap a b c d = 0 := by
  unfold overlap gap
  omega

theorem shared_point_zero_gap (a b c d x : Int)
    (ha : a ≤ x) (hb : x ≤ b) (hc : c ≤ x) (hd : x ≤ d) :
    gap a b c d = 0 := by
  unfold gap
  omega

-- Existing CSG Operations.lean inequality, recast as a corollary.
theorem overlap_shared_sites (a b c d e f : Int)
    (hab : a ≤ b) (hcd : c ≤ d) (hef : e ≤ f)
    (ha : a ≤ e) (hc : c ≤ e) (hb : f ≤ b) (hd : f ≤ d) :
    hull a b c d + width e f ≤ width a b + width c d := by
  have hs := interval_split a b c d hab hcd
  have hg := shared_point_zero_gap a b c d e ha (by omega) hc (by omega)
  unfold overlap width at *
  omega

def increment (a b x : Int) : Int :=
  max b x - min a x - width a b

theorem increment_split (a b x : Int) :
    increment a b x = max 0 (a-x) + max 0 (x-b) := by
  unfold increment width
  omega

theorem increment_nonneg (a b x : Int) : 0 ≤ increment a b x := by
  rw [increment_split]
  omega

theorem increment_zero_iff (a b x : Int) :
    increment a b x = 0 ↔ a ≤ x ∧ x ≤ b := by
  rw [increment_split]
  omega

-- Any interval containing all endpoints contains their convex combination,
-- with exact numerator / positive denominator. No division or rounding.
theorem segment_interior (a b x y m n : Int)
    (hx1 : a ≤ x) (hx2 : x ≤ b) (hy1 : a ≤ y) (hy2 : y ≤ b)
    (hm : 0 ≤ m) (hn : 0 ≤ n) :
    a*(m+n) ≤ m*x+n*y ∧ m*x+n*y ≤ b*(m+n) := by
  constructor
  · have h1 := Int.mul_le_mul_of_nonneg_left hx1 hm
    have h2 := Int.mul_le_mul_of_nonneg_left hy1 hn
    rw [Int.mul_add, Int.mul_comm a m, Int.mul_comm a n]
    omega
  · have h1 := Int.mul_le_mul_of_nonneg_left hx2 hm
    have h2 := Int.mul_le_mul_of_nonneg_left hy2 hn
    rw [Int.mul_add, Int.mul_comm b m, Int.mul_comm b n]
    omega

structure Direction where
  a : Int
  b : Int
  c : Int
  d : Int
  weight : Int

def valid (s : Direction) : Prop :=
  s.a ≤ s.b ∧ s.c ≤ s.d ∧ 0 ≤ s.weight

def total (f : Direction → Int) : List Direction → Int
  | [] => 0
  | s::ss => s.weight * f s + total f ss

def leftWidth (s : Direction) := width s.a s.b
def rightWidth (s : Direction) := width s.c s.d
def hullWidth (s : Direction) := hull s.a s.b s.c s.d
def overlapWidth (s : Direction) := overlap s.a s.b s.c s.d
def gapWidth (s : Direction) := gap s.a s.b s.c s.d

theorem total_split (ss : List Direction) (hv : ∀ s ∈ ss, valid s) :
    total hullWidth ss =
      total leftWidth ss + total rightWidth ss - total overlapWidth ss + total gapWidth ss := by
  induction ss with
  | nil => rfl
  | cons s ss ih =>
    have h := hv s (by simp)
    have hs := interval_split s.a s.b s.c s.d h.1 h.2.1
    change hullWidth s = leftWidth s + rightWidth s - overlapWidth s + gapWidth s at hs
    have ht := ih (by intro x hx; exact hv x (by simp [hx]))
    simp only [total, hs, Int.mul_add, Int.mul_sub, ht]
    omega

theorem merge_budget_iff (ss : List Direction) (hv : ∀ s ∈ ss, valid s) :
    total hullWidth ss ≤ total leftWidth ss + total rightWidth ss ↔
      total gapWidth ss ≤ total overlapWidth ss := by
  rw [total_split ss hv]
  omega

theorem shared_point_directional_total (ss : List Direction)
    (hv : ∀ s ∈ ss, valid s)
    (hc : ∀ s ∈ ss, ∃ x, s.a ≤ x ∧ x ≤ s.b ∧ s.c ≤ x ∧ x ≤ s.d) :
    total hullWidth ss ≤ total leftWidth ss + total rightWidth ss := by
  rw [merge_budget_iff ss hv]
  have aux : total gapWidth ss = 0 ∧ 0 ≤ total overlapWidth ss := by
    induction ss with
    | nil => decide
    | cons s ss ih =>
      have h := hv s (by simp)
      obtain ⟨x,ha,hb,hc',hd⟩ := hc s (by simp)
      have hg : gapWidth s = 0 := shared_point_zero_gap s.a s.b s.c s.d x ha hb hc' hd
      have ho : 0 ≤ overlapWidth s := (overlap_gap_nonneg s.a s.b s.c s.d).1
      have ht := ih (by intro x hx; exact hv x (by simp [hx]))
                    (by intro x hx; exact hc x (by simp [hx]))
      have hm := Int.mul_nonneg h.2.2 ho
      constructor
      · change s.weight * gapWidth s + total gapWidth ss = 0
        rw [hg, ht.1]; simp
      · change 0 ≤ s.weight * overlapWidth s + total overlapWidth ss
        omega
  omega

structure Sample where
  lo : Int
  hi : Int
  point : Int
  weight : Int

def sampledIncrement : List Sample → Int
  | [] => 0
  | s::ss => s.weight * increment s.lo s.hi s.point + sampledIncrement ss

theorem sampled_nonneg (ss : List Sample) (hw : ∀ s ∈ ss, 0 ≤ s.weight) :
    0 ≤ sampledIncrement ss := by
  induction ss with
  | nil => decide
  | cons s ss ih =>
    have h := Int.mul_nonneg (hw s (by simp)) (increment_nonneg s.lo s.hi s.point)
    have ht := ih (by intro x hx; exact hw x (by simp [hx]))
    simp only [sampledIncrement]
    omega

theorem sampled_zero_iff (ss : List Sample) (hw : ∀ s ∈ ss, 0 < s.weight) :
    sampledIncrement ss = 0 ↔ ∀ s ∈ ss, s.lo ≤ s.point ∧ s.point ≤ s.hi := by
  induction ss with
  | nil => simp [sampledIncrement]
  | cons s ss ih =>
    have h := hw s (by simp)
    have hi := increment_nonneg s.lo s.hi s.point
    have hm := Int.mul_nonneg (by omega : 0 ≤ s.weight) hi
    have hw' : ∀ x ∈ ss, 0 < x.weight := by intro x hx; exact hw x (by simp [hx])
    have ht := sampled_nonneg ss (by intro x hx; have := hw' x hx; omega)
    rw [sampledIncrement]
    constructor
    · intro hz x hx
      have hprod : s.weight * increment s.lo s.hi s.point = 0 := by omega
      have hzero : increment s.lo s.hi s.point = 0 := by
        rcases Int.mul_eq_zero.mp hprod with hp | hp
        · omega
        · exact hp
      have htail : sampledIncrement ss = 0 := by omega
      simp only [List.mem_cons] at hx
      rcases hx with heq | hmem
      · subst x; exact (increment_zero_iff s.lo s.hi s.point).mp hzero
      · exact (ih hw').mp htail x hmem
    · intro hz
      have hzero := (increment_zero_iff s.lo s.hi s.point).mpr (hz s (by simp))
      have htail := (ih hw').mpr (by intro x hx; exact hz x (by simp [hx]))
      simp [hzero, htail]

-- Two distinct singleton sites: no positive cost individually; merge raises width.
theorem disjoint_singletons : hull 0 0 5 5 > width 0 0 + width 5 5 := by decide

end CrossCost
