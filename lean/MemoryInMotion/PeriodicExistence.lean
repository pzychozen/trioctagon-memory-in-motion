module

public import Mathlib
public section

namespace MemoryInMotion.PeriodicExistence

-- Abstract theorem only: X may be the complete invariant coefficient ball.
theorem abstract_fixed_point {X : Type*} [MetricSpace X] [CompleteSpace X]
    [Nonempty X] (F : X → X) (q : NNReal) (h : ContractingWith q F) :
    ∃! x, F x = x := by
  refine ⟨h.fixedPoint, h.fixedPoint_isFixedPt, ?_⟩
  intro y hy
  exact h.fixedPoint_unique' hy h.fixedPoint_isFixedPt

end MemoryInMotion.PeriodicExistence
