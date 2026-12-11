module

public import Mathlib
public section

namespace MemoryInMotion.History

theorem fourier_return_iff (b phase moment : ℂ) (hb : b ≠ 0) :
    b * Complex.exp phase * moment = 0 ↔ moment = 0 := by
  simp [mul_eq_zero, hb, Complex.exp_ne_zero]

theorem two_port_moments {a b c d x y : ℂ} (hdet : a*d-b*c ≠ 0)
    (h₁ : a*x+b*y=0) (h₂ : c*x+d*y=0) : x=0 ∧ y=0 := by
  have hx : (a*d-b*c)*x=0 := by linear_combination d*h₁-b*h₂
  have hy : (a*d-b*c)*y=0 := by linear_combination a*h₂-c*h₁
  exact ⟨(mul_eq_zero.mp hx).resolve_left hdet, (mul_eq_zero.mp hy).resolve_left hdet⟩

theorem periodic_observer_not_injective {X : Type*} (f : ℝ → X) (P : ℝ)
    (hP : P ≠ 0) (h : ∀ t, f (t+P)=f t) : ¬ Function.Injective f := by
  intro hi
  have hh := hi (h 0)
  apply hP
  simpa using hh

theorem echo_sign_reversal (Q integral : ℝ) (h : -Q=Q+integral) : integral = -2*Q := by
  linarith

end MemoryInMotion.History
