module

public import MemoryInMotion.Geometry
public section

namespace MemoryInMotion.Exchange
open V3
theorem native_power (a b w : V3) :
    dot a (cross w b) - dot b (cross w a) = -2 * dot w (cross a b) := by
  simp [dot, cross]; ring
theorem bilinear_real_rate (a b w : V3) :
    dot a (cross w b) + dot b (cross w a) = 0 := by
  simp [dot, cross]; ring
theorem bilinear_imag_rate (a b w : V3) :
    dot (cross w b) b - dot a (cross w a) = 0 := by
  simp [dot, cross]; ring
theorem projection_rate (a b : V3) (w₁ w₂ : ℝ) :
    dot a (cross ⟨w₁,w₂,0⟩ b) - dot b (cross ⟨w₁,w₂,0⟩ a) -
      2 * (a.z * (cross ⟨w₁,w₂,0⟩ b).z - b.z * (cross ⟨w₁,w₂,0⟩ a).z) = 0 := by
  simp [dot, cross]; ring
theorem stock_cancellation (η κ f₁ f₂ z₁ z₂ y₁ y₂ : ℝ) :
    -η*(f₁*y₁+f₂*y₂) + ((η*f₁-κ*z₁)*y₁+(η*f₂-κ*z₂)*y₂) +
      κ*(z₁*y₁+z₂*y₂) = 0 := by ring
theorem energy_gap_norm (r₁ r₂ H₁ H₂ : ℝ) (h₁ : r₁^2=2*H₁)
    (h₂ : r₂^2=2*H₂) (h : H₁ ≠ H₂) : r₁ ≠ r₂ := by
  intro eq; apply h; rw [eq] at h₁; linarith
end MemoryInMotion.Exchange
