module

public import Mathlib

@[expose] public section

namespace MemoryInMotion.EMA

def iterate (a j m : ℝ) : ℕ → ℝ
  | 0 => m
  | n + 1 => a * iterate a j m n + (1 - a) * j

theorem closed_form (a j m : ℝ) (n : ℕ) :
    iterate a j m n = j + a ^ n * (m - j) := by
  induction n with
  | zero => simp [iterate]
  | succ n ih => rw [iterate, ih, pow_succ]; ring

theorem difference (a j m₁ m₂ : ℝ) (n : ℕ) :
    iterate a j m₁ n - iterate a j m₂ n = a ^ n * (m₁ - m₂) := by
  rw [closed_form, closed_form]; ring

theorem ordered_blocks (a j : ℝ) (n h : ℕ) :
    iterate a 0 (iterate a (-j) (iterate a j 0 n) n) h =
      -j * (1 - a ^ n) ^ 2 * a ^ h := by
  simp only [closed_form]; ring

theorem finite_saturation_absent (a j : ℝ) (ha : 0 < a) (hj : j ≠ 0) (n : ℕ) :
    iterate a j 0 n ≠ j := by
  rw [closed_form]
  have hn : a ^ n ≠ 0 := ne_of_gt (pow_pos ha n)
  intro he
  have : a ^ n * j = 0 := by nlinarith [he]
  exact (mul_ne_zero hn hj) this

end MemoryInMotion.EMA
