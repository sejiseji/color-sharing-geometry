import Lean
namespace CSGComplex
-- Exact Gaussian integers for executable proof examples; not a formalization
-- of arbitrary complex real coefficients.
abbrev GI := Int × Int
def reEmbed (r : Int) : GI := (r,0)
def rePart (z : GI) : Int := z.1
def imPart (z : GI) : Int := z.2
theorem re_embedding_lossless (r : Int) : rePart (reEmbed r) = r := rfl
theorem pair_components_determine (z w : GI) :
    (rePart z = rePart w ∧ imPart z = imPart w) ↔ z = w := by
  cases z; cases w
  simp [rePart,imPart]
theorem arbitrary_decoder_recovers {Z V : Type} (a : Z → GI) (D : GI → V) (z : Z) :
    D (rePart (a z), imPart (a z)) = D (a z) := by
  cases h : a z
  simp [rePart,imPart]
theorem pair_response_equivalence {Z X V : Type} (a : Z → X → GI) (D : X → GI → V) (z w : Z) :
    (∀ x, D x (a z x) = D x (a w x)) ↔
    (∀ x, D x (rePart (a z x),imPart (a z x)) =
          D x (rePart (a w x),imPart (a w x))) := by
  simp [Prod.eta,rePart,imPart]
#print axioms arbitrary_decoder_recovers
#eval "COMPLEX_BASE_OK"
end CSGComplex
