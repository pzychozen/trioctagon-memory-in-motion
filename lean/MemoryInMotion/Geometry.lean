module

public import Mathlib
@[expose] public section

namespace MemoryInMotion
@[ext] structure V3 where
  x : ℝ
  y : ℝ
  z : ℝ
namespace V3
def dot (a b : V3) : ℝ := a.x*b.x+a.y*b.y+a.z*b.z
def cross (a b : V3) : V3 := ⟨a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x⟩
def sub (a b : V3) : V3 := ⟨a.x-b.x,a.y-b.y,a.z-b.z⟩
theorem cross_commutator (u v x : V3) :
    sub (cross u (cross v x)) (cross v (cross u x)) = cross (cross u v) x := by
  ext <;> simp [cross, sub] <;> ring
theorem cross_self (u : V3) : cross u u = ⟨0,0,0⟩ := by
  ext <;> simp [cross] <;> ring
theorem cross_orthogonal (u v : V3) : dot u (cross v u) = 0 := by
  simp [dot, cross]; ring
theorem fixed_yaw_cross (s t : ℝ) :
    cross ⟨s,s,t⟩ ⟨s,s,-t⟩ = ⟨-2*s*t,2*s*t,0⟩ := by
  ext <;> simp [cross] <;> ring
theorem fixed_yaw_null (s t : ℝ) :
    dot ⟨s,s,t⟩ ⟨1,-1,0⟩ = 0 := by simp [dot]
theorem geometric_factor_squared : (4 * Real.sqrt 3 / 7) ^ 2 = (48:ℝ)/49 := by
  have h := Real.sq_sqrt (show (0:ℝ) ≤ 3 by norm_num)
  nlinarith [h]
end V3
end MemoryInMotion
