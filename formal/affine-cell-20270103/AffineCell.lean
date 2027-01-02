import Std
namespace ColorCell
-- Integer numerators on a common scale. Nonnegative weights are normalized
-- only after dividing by D = sum weights > 0.
abbrev Terms := List (Int×Int)
def den : Terms→Int
  | [] => 0
  | (w,_)::xs => w+den xs

def mix : Terms→Int
  | [] => 0
  | (w,v)::xs => w*v+mix xs

def mapValue (f : Int→Int) : Terms→Terms
  | [] => []
  | (w,v)::xs => (w,f v)::mapValue f xs

def clamp (lo hi x : Int) := min hi (max lo x)

theorem den_map (f : Int→Int) (xs : Terms) : den (mapValue f xs)=den xs := by
  induction xs with
  | nil => rfl
  | cons p ps ih => rcases p with ⟨w,v⟩; simp [mapValue,den,ih]

theorem den_nonnegative (xs : Terms) (hw : ∀ p∈xs, 0≤p.1) : 0≤den xs := by
  induction xs with
  | nil => decide
  | cons p ps ih =>
    rcases p with ⟨w,v⟩
    have h1 := hw (w,v) (by simp)
    have h2 := ih (fun r hr => hw r (by simp [hr]))
    simp only [den]; omega

/-- Barycentric mixing commutes with the specified affine scalar expression,
    including an offset multiplied by the total weight. A vector transform
    follows coordinatewise, with a fixed sum of input channels. -/
theorem affine_mix (a b : Int) (xs : Terms) :
    mix (mapValue (fun x => a*x+b) xs)=a*mix xs+b*den xs := by
  induction xs with
  | nil => simp [mapValue,mix,den]
  | cons p ps ih =>
    rcases p with ⟨w,v⟩
    simp only [mapValue,mix,den,ih,Int.mul_add,Int.mul_assoc,Int.mul_comm,Int.mul_left_comm]
    omega

theorem mix_congr (f g : Int→Int) (xs : Terms)
    (h : ∀ p∈xs, f p.2=g p.2) :
    mix (mapValue f xs)=mix (mapValue g xs) := by
  induction xs with
  | nil => rfl
  | cons p ps ih =>
    rcases p with ⟨w,v⟩
    have hp := h (w,v) (by simp)
    simp only [mapValue,mix]
    rw [hp,ih (fun r hr => h r (by simp [hr]))]

theorem mix_id (xs : Terms) : mix (mapValue id xs)=mix xs := by
  induction xs with
  | nil => rfl
  | cons p ps ih => rcases p with ⟨w,v⟩; simp [mapValue,mix,ih]

theorem constant_mix (c : Int) (xs : Terms) : mix (mapValue (fun _ => c) xs)=den xs*c := by
  have h := affine_mix 0 c xs
  simpa [Int.mul_comm] using h

theorem mix_lower (xs : Terms) (lo : Int)
    (hw : ∀ p∈xs, 0≤p.1) (hv : ∀ p∈xs, lo≤p.2) :
    den xs*lo≤mix xs := by
  induction xs with
  | nil => simp [den,mix]
  | cons p ps ih =>
    rcases p with ⟨w,v⟩
    have h1 : w*lo≤w*v := Int.mul_le_mul_of_nonneg_left (hv (w,v) (by simp)) (hw (w,v) (by simp))
    have h2 := ih (fun r hr => hw r (by simp [hr])) (fun r hr => hv r (by simp [hr]))
    simp only [den,mix,Int.add_mul]; omega

theorem mix_upper (xs : Terms) (hi : Int)
    (hw : ∀ p∈xs, 0≤p.1) (hv : ∀ p∈xs, p.2≤hi) :
    mix xs≤den xs*hi := by
  induction xs with
  | nil => simp [den,mix]
  | cons p ps ih =>
    rcases p with ⟨w,v⟩
    have h1 : w*v≤w*hi := Int.mul_le_mul_of_nonneg_left (hv (w,v) (by simp)) (hw (w,v) (by simp))
    have h2 := ih (fun r hr => hw r (by simp [hr])) (fun r hr => hv r (by simp [hr]))
    simp only [den,mix,Int.add_mul]; omega

theorem clamp_low (lo hi x : Int) (hl : lo≤hi) (hx : x≤lo) : clamp lo hi x=lo := by
  unfold clamp
  rw [Int.max_eq_left hx,Int.min_eq_right hl]

theorem clamp_inside (lo hi x : Int) (h1 : lo≤x) (h2 : x≤hi) : clamp lo hi x=x := by
  unfold clamp
  rw [Int.max_eq_right h1,Int.min_eq_right h2]

theorem clamp_high (lo hi x : Int) (hl : lo≤hi) (hx : hi≤x) : clamp lo hi x=hi := by
  unfold clamp
  rw [Int.max_eq_right (Int.le_trans hl hx),Int.min_eq_left hx]

/-- In a single low-saturated, interior, or high-saturated affine cell,
    endpoint transform followed by mixing equals the transform of the blend.
    Denominator-cleared clip thresholds must also be scaled by the weights. -/
theorem clamp_cell_low (xs : Terms) (lo hi : Int) (hl : lo≤hi)
    (hw : ∀ p∈xs, 0≤p.1) (hx : ∀ p∈xs, p.2≤lo) :
    mix (mapValue (clamp lo hi) xs)=clamp (den xs*lo) (den xs*hi) (mix xs) := by
  have hc := mix_congr (clamp lo hi) (fun _ => lo) xs (fun p hp => clamp_low lo hi p.2 hl (hx p hp))
  rw [hc,constant_mix]
  exact (clamp_low _ _ _ (Int.mul_le_mul_of_nonneg_left hl (den_nonnegative xs hw)) (mix_upper xs lo hw hx)).symm

theorem clamp_cell_inside (xs : Terms) (lo hi : Int)
    (hw : ∀ p∈xs, 0≤p.1) (hx : ∀ p∈xs, lo≤p.2 ∧ p.2≤hi) :
    mix (mapValue (clamp lo hi) xs)=clamp (den xs*lo) (den xs*hi) (mix xs) := by
  have hc := mix_congr (clamp lo hi) id xs (fun p hp => clamp_inside lo hi p.2 (hx p hp).1 (hx p hp).2)
  rw [hc,mix_id]
  exact (clamp_inside _ _ _ (mix_lower xs lo hw (fun p hp => (hx p hp).1)) (mix_upper xs hi hw (fun p hp => (hx p hp).2))).symm

theorem clamp_cell_high (xs : Terms) (lo hi : Int) (hl : lo≤hi)
    (hw : ∀ p∈xs, 0≤p.1) (hx : ∀ p∈xs, hi≤p.2) :
    mix (mapValue (clamp lo hi) xs)=clamp (den xs*lo) (den xs*hi) (mix xs) := by
  have hc := mix_congr (clamp lo hi) (fun _ => hi) xs (fun p hp => clamp_high lo hi p.2 hl (hx p hp))
  rw [hc,constant_mix]
  exact (clamp_high _ _ _ (Int.mul_le_mul_of_nonneg_left hl (den_nonnegative xs hw)) (mix_lower xs hi hw hx)).symm

def SameCell (lo hi : Int) (xs : Terms) : Prop :=
  (∀ p∈xs, p.2≤lo) ∨ (∀ p∈xs, lo≤p.2 ∧ p.2≤hi) ∨ (∀ p∈xs, hi≤p.2)

theorem clamp_cell_certificate (xs : Terms) (lo hi : Int)
    (hl : lo≤hi) (hw : ∀ p∈xs, 0≤p.1) (hc : SameCell lo hi xs) :
    mix (mapValue (clamp lo hi) xs)=clamp (den xs*lo) (den xs*hi) (mix xs) := by
  rcases hc with h|h|h
  · exact clamp_cell_low xs lo hi hl hw h
  · exact clamp_cell_inside xs lo hi hw h
  · exact clamp_cell_high xs lo hi hl hw h

/-- Half-open quantization bin: every endpoint belongs to [lo,hi).
    A positive convex mix stays in the same bin, including strict upper edge. -/
theorem half_open_bin (xs : Terms) (lo hi : Int) (hD : 0<den xs)
    (hw : ∀ p∈xs, 0≤p.1) (hx : ∀ p∈xs, lo≤p.2 ∧ p.2<hi) :
    den xs*lo≤mix xs ∧ mix xs<den xs*hi := by
  constructor
  · exact mix_lower xs lo hw (fun p hp => (hx p hp).1)
  · have hu := mix_upper xs (hi-1) hw (fun p hp => by have h := (hx p hp).2; omega)
    rw [Int.mul_sub,Int.mul_one] at hu
    omega

-- Zero-weight endpoints may be excluded from the cell certificate because
-- they contribute neither the denominator nor the weighted numerator.
def active : Terms→Terms
  | [] => []
  | (w,v)::xs => if w=0 then active xs else (w,v)::active xs

theorem active_den (xs : Terms) : den (active xs)=den xs := by
  induction xs with
  | nil => rfl
  | cons p ps ih =>
    rcases p with ⟨w,v⟩
    by_cases h : w=0 <;> simp [active,den,h,ih]

theorem active_mix (xs : Terms) : mix (active xs)=mix xs := by
  induction xs with
  | nil => rfl
  | cons p ps ih =>
    rcases p with ⟨w,v⟩
    by_cases h : w=0 <;> simp [active,mix,h,ih]

theorem active_map (f : Int→Int) (xs : Terms) :
    active (mapValue f xs)=mapValue f (active xs) := by
  induction xs with
  | nil => rfl
  | cons p ps ih =>
    rcases p with ⟨w,v⟩
    by_cases h : w=0 <;> simp [active,mapValue,h,ih]

theorem clamp_active_cell_certificate (xs : Terms) (lo hi : Int) (hl : lo≤hi)
    (hw : ∀ p∈active xs, 0≤p.1) (hc : SameCell lo hi (active xs)) :
    mix (mapValue (clamp lo hi) xs)=clamp (den xs*lo) (den xs*hi) (mix xs) := by
  have h := clamp_cell_certificate (active xs) lo hi hl hw hc
  rw [← active_map,active_mix,active_den,active_mix] at h
  exact h

-- Explicit three-channel row of a fixed RGB affine transform. Each matrix
-- output channel may have its own coefficients and cell test.
abbrev RGB := Int×Int×Int
abbrev RGBTerms := List (Int×RGB)
def colorTerms (f : RGB→Int) (xs : RGBTerms) : Terms :=
  xs.map (fun p => (p.1,f p.2))

theorem rgb_affine_row (a b c d : Int) (xs : RGBTerms) :
    mix (colorTerms (fun v => a*v.1+b*v.2.1+c*v.2.2+d) xs) =
      a*mix (colorTerms (fun v => v.1) xs)+
      b*mix (colorTerms (fun v => v.2.1) xs)+
      c*mix (colorTerms (fun v => v.2.2) xs)+
      d*den (colorTerms (fun v => v.1) xs) := by
  induction xs with
  | nil => simp [colorTerms,mix,den]
  | cons p ps ih =>
    rcases p with ⟨w,r,g,k⟩
    simp only [colorTerms,List.map_cons,mix,den] at *
    rw [ih]
    simp only [Int.mul_add,Int.mul_assoc,Int.mul_comm,Int.mul_left_comm]
    omega

/-- Apply the nonlinear clip only after proving the RGB row's full endpoint
    image lies in one affine regime; otherwise this certificate does not apply. -/
theorem rgb_row_clip (a b c d lo hi : Int) (xs : RGBTerms) (hl : lo≤hi)
    (hw : ∀ p∈colorTerms (fun v => a*v.1+b*v.2.1+c*v.2.2+d) xs, 0≤p.1)
    (hc : SameCell lo hi (colorTerms (fun v => a*v.1+b*v.2.1+c*v.2.2+d) xs)) :
    mix (mapValue (clamp lo hi) (colorTerms (fun v => a*v.1+b*v.2.1+c*v.2.2+d) xs)) =
      clamp (den (colorTerms (fun v => a*v.1+b*v.2.1+c*v.2.2+d) xs)*lo)
        (den (colorTerms (fun v => a*v.1+b*v.2.1+c*v.2.2+d) xs)*hi)
        (a*mix (colorTerms (fun v => v.1) xs)+
         b*mix (colorTerms (fun v => v.2.1) xs)+
         c*mix (colorTerms (fun v => v.2.2) xs)+
         d*den (colorTerms (fun v => v.1) xs)) := by
  rw [clamp_cell_certificate _ lo hi hl hw hc, rgb_affine_row]

-- Two sides of a clamp boundary do not commute in general.
theorem cross_cell_failure :
    mix (mapValue (clamp 0 255) [(1,-2),(1,2)])=2 ∧
    clamp 0 (2*255) (mix [(1,-2),(1,2)])=0 := by decide

-- But failing the certificate is not itself proof of disagreement.
theorem crossing_accidental_equality :
    mix (mapValue (clamp 0 2) [(1,-1),(1,3)])=2 ∧
    clamp 0 4 (mix [(1,-1),(1,3)])=2 := by decide

-- Negative weights defeat the common-cell sufficient condition.
theorem signed_extrapolation_failure :
    mix (mapValue (clamp 0 255) [(-1,255),(2,0)])=(-255) ∧
    clamp 0 255 (mix [(-1,255),(2,0)])=0 := by decide

-- A floor-quantization conversion of rational endpoints 1/2 and 3/2 loses
-- the integer 1 obtained by flooring their mean.
theorem quantization_order_failure :
    ((1:Int)/2+3/2)/2=0 ∧ (1+3:Int)/4=1 := by decide

#print axioms affine_mix
#print axioms rgb_affine_row
#print axioms rgb_row_clip
#print axioms clamp_cell_certificate
#print axioms clamp_active_cell_certificate
#print axioms half_open_bin
#print axioms signed_extrapolation_failure
#print axioms quantization_order_failure
end ColorCell
