module

public import Mathlib
public section

namespace MemoryInMotion.InvariantSector

-- u'=g v Z', v'=g u Z': the two real boost coordinates.
theorem boost_integral_derivative {u v Z : ℝ → ℝ} {t g d : ℝ}
    (hu : HasDerivAt u (g * v t * d) t)
    (hv : HasDerivAt v (g * u t * d) t)
    (hZ : HasDerivAt Z d t) :
    HasDerivAt (fun s => Real.exp (-g * Z s) * (u s + v s)) 0 t := by
  have he := (Real.hasDerivAt_exp (-g * Z t)).comp t (hZ.const_mul (-g))
  convert he.mul (hu.add hv) using 1
  · rfl
  · simp only [Function.comp_apply, Pi.add_apply]; ring

theorem boost_difference_derivative {u v Z : ℝ → ℝ} {t g d : ℝ}
    (hu : HasDerivAt u (g * v t * d) t)
    (hv : HasDerivAt v (g * u t * d) t)
    (hZ : HasDerivAt Z d t) :
    HasDerivAt (fun s => Real.exp (g * Z s) * (u s - v s)) 0 t := by
  have he := (Real.hasDerivAt_exp (g * Z t)).comp t (hZ.const_mul g)
  convert he.mul (hu.sub hv) using 1
  · rfl
  · simp only [Function.comp_apply, Pi.sub_apply]; ring

theorem potential_curvature_positive (D k Z δ : ℝ) (hD : 0 ≤ D) :
    0 < 1 + D*k^2/2 * Real.cosh (k*(Z+δ)) := by
  have hc : 0 ≤ Real.cosh (k*(Z+δ)) := le_trans (by norm_num) (Real.one_le_cosh _)
  positivity

theorem zero_coordinate_exhausts_carrier (V₀ HC H : ℝ)
    (hinitial : H = V₀) (hnow : H = V₀ + HC) : HC = 0 := by linarith

theorem exact_decimal_stock_gap :
    (14607041730267196:ℚ)/10^16 - 12422575630156865/10^16 =
      2184466100110331/10^16 := by norm_num

end MemoryInMotion.InvariantSector
