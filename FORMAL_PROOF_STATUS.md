# Formal proof status

Accepted project: **34 theorems, seven modules**, Lean 4.37.0-rc2, pinned Mathlib revision `0c200c9b54fe785fbaeea52be8f47c60245788bc`. Run `lake build` then `lake env lean Audit.lean`. The initial accepted build and axiom output are in `evidence/lean_build.log` and `evidence/lean_axioms.log`; the successful final verification is retained as `evidence/lean_final_build.log` and `evidence/lean_final_axioms.log`.

All audited results use only standard `propext`, `Classical.choice`, `Quot.sound` where required. No custom project axiom, `sorry`, `admit`, `native_decide` or externally trusted Python result appears in the certified build. Earlier failed build logs are preserved. Mathlib's optional style linter set is disabled; the compiler and kernel proof checking are not disabled.

**Not formalized:** the full RX global PDE flow; matrix-exponential invariant as a global flow statement; concrete Wiener Banach space, analytic multiplier/trigonometric/Taylor estimates and carrier reconstruction; exact continuum periodic solution and minimum periods as one connected theorem; Fourier completeness and the new no-subcircuit-return argument; finite-word EMA injectivity; volume preservation/recurrence, Floquet stability or physical claims. The abstract contraction theorem takes a genuine contracting self-map hypothesis, not the desired fixed point. Its concrete application is analytical. Rational arithmetic certificates do not themselves prove the analytic hypotheses that supply those numbers.

The exact theorem statements below are extracted from accepted source and include every explicit hypothesis. `V3` is the three-real-coordinate structure defined in Geometry; its `dot`, `cross` and `sub` have exposed component definitions. Scope notes prevent algebraic statements from being mistaken for PDE theorems.

## EMA

Affine recurrence with real scalar retention/innovation; theorems specify positivity/nonzero hypotheses where needed.

### `MemoryInMotion.EMA.closed_form`

Source: `lean/MemoryInMotion/EMA.lean:13`.

```lean
theorem closed_form (a j m : ℝ) (n : ℕ) :
    iterate a j m n = j + a ^ n * (m - j)
```

### `MemoryInMotion.EMA.difference`

Source: `lean/MemoryInMotion/EMA.lean:19`.

```lean
theorem difference (a j m₁ m₂ : ℝ) (n : ℕ) :
    iterate a j m₁ n - iterate a j m₂ n = a ^ n * (m₁ - m₂)
```

### `MemoryInMotion.EMA.ordered_blocks`

Source: `lean/MemoryInMotion/EMA.lean:23`.

```lean
theorem ordered_blocks (a j : ℝ) (n h : ℕ) :
    iterate a 0 (iterate a (-j) (iterate a j 0 n) n) h =
      -j * (1 - a ^ n) ^ 2 * a ^ h
```

### `MemoryInMotion.EMA.finite_saturation_absent`

Source: `lean/MemoryInMotion/EMA.lean:28`.

```lean
theorem finite_saturation_absent (a j : ℝ) (ha : 0 < a) (hj : j ≠ 0) (n : ℕ) :
    iterate a j 0 n ≠ j
```

## Geometry

Explicit three-real-coordinate definitions; no PDE or receiver dynamics assumed.

### `MemoryInMotion.V3.cross_commutator`

Source: `lean/MemoryInMotion/Geometry.lean:15`.

```lean
theorem cross_commutator (u v x : V3) :
    sub (cross u (cross v x)) (cross v (cross u x)) = cross (cross u v) x
```

### `MemoryInMotion.V3.cross_self`

Source: `lean/MemoryInMotion/Geometry.lean:18`.

```lean
theorem cross_self (u : V3) : cross u u = ⟨0,0,0⟩
```

### `MemoryInMotion.V3.cross_orthogonal`

Source: `lean/MemoryInMotion/Geometry.lean:20`.

```lean
theorem cross_orthogonal (u v : V3) : dot u (cross v u) = 0
```

### `MemoryInMotion.V3.fixed_yaw_cross`

Source: `lean/MemoryInMotion/Geometry.lean:22`.

```lean
theorem fixed_yaw_cross (s t : ℝ) :
    cross ⟨s,s,t⟩ ⟨s,s,-t⟩ = ⟨-2*s*t,2*s*t,0⟩
```

### `MemoryInMotion.V3.fixed_yaw_null`

Source: `lean/MemoryInMotion/Geometry.lean:25`.

```lean
theorem fixed_yaw_null (s t : ℝ) :
    dot ⟨s,s,t⟩ ⟨1,-1,0⟩ = 0
```

### `MemoryInMotion.V3.geometric_factor_squared`

Source: `lean/MemoryInMotion/Geometry.lean:27`.

```lean
theorem geometric_factor_squared : (4 * Real.sqrt 3 / 7) ^ 2 = (48:ℝ)/49
```

## Exchange

Algebraic instantaneous rates in the declared real cross-product model. Does not formalize solution existence or integration in time.

### `MemoryInMotion.Exchange.native_power`

Source: `lean/MemoryInMotion/Exchange.lean:8`.

```lean
theorem native_power (a b w : V3) :
    dot a (cross w b) - dot b (cross w a) = -2 * dot w (cross a b)
```

### `MemoryInMotion.Exchange.bilinear_real_rate`

Source: `lean/MemoryInMotion/Exchange.lean:11`.

```lean
theorem bilinear_real_rate (a b w : V3) :
    dot a (cross w b) + dot b (cross w a) = 0
```

### `MemoryInMotion.Exchange.bilinear_imag_rate`

Source: `lean/MemoryInMotion/Exchange.lean:14`.

```lean
theorem bilinear_imag_rate (a b w : V3) :
    dot (cross w b) b - dot a (cross w a) = 0
```

### `MemoryInMotion.Exchange.projection_rate`

Source: `lean/MemoryInMotion/Exchange.lean:17`.

```lean
theorem projection_rate (a b : V3) (w₁ w₂ : ℝ) :
    dot a (cross ⟨w₁,w₂,0⟩ b) - dot b (cross ⟨w₁,w₂,0⟩ a) -
      2 * (a.z * (cross ⟨w₁,w₂,0⟩ b).z - b.z * (cross ⟨w₁,w₂,0⟩ a).z) = 0
```

### `MemoryInMotion.Exchange.stock_cancellation`

Source: `lean/MemoryInMotion/Exchange.lean:21`.

```lean
theorem stock_cancellation (η κ f₁ f₂ z₁ z₂ y₁ y₂ : ℝ) :
    -η*(f₁*y₁+f₂*y₂) + ((η*f₁-κ*z₁)*y₁+(η*f₂-κ*z₂)*y₂) +
      κ*(z₁*y₁+z₂*y₂) = 0
```

### `MemoryInMotion.Exchange.energy_gap_norm`

Source: `lean/MemoryInMotion/Exchange.lean:24`.

```lean
theorem energy_gap_norm (r₁ r₂ H₁ H₂ : ℝ) (h₁ : r₁^2=2*H₁)
    (h₂ : r₂^2=2*H₂) (h : H₁ ≠ H₂) : r₁ ≠ r₂
```

## InvariantSector

Local HasDerivAt hypotheses are precisely the boost ODE and receiver derivative; global constancy requires the analytical calculus link. Other lemmas are explicit scalar arithmetic.

### `MemoryInMotion.InvariantSector.boost_integral_derivative`

Source: `lean/MemoryInMotion/InvariantSector.lean:9`.

```lean
theorem boost_integral_derivative {u v Z : ℝ → ℝ} {t g d : ℝ}
    (hu : HasDerivAt u (g * v t * d) t)
    (hv : HasDerivAt v (g * u t * d) t)
    (hZ : HasDerivAt Z d t) :
    HasDerivAt (fun s => Real.exp (-g * Z s) * (u s + v s)) 0 t
```

### `MemoryInMotion.InvariantSector.boost_difference_derivative`

Source: `lean/MemoryInMotion/InvariantSector.lean:19`.

```lean
theorem boost_difference_derivative {u v Z : ℝ → ℝ} {t g d : ℝ}
    (hu : HasDerivAt u (g * v t * d) t)
    (hv : HasDerivAt v (g * u t * d) t)
    (hZ : HasDerivAt Z d t) :
    HasDerivAt (fun s => Real.exp (g * Z s) * (u s - v s)) 0 t
```

### `MemoryInMotion.InvariantSector.potential_curvature_positive`

Source: `lean/MemoryInMotion/InvariantSector.lean:29`.

```lean
theorem potential_curvature_positive (D k Z δ : ℝ) (hD : 0 ≤ D) :
    0 < 1 + D*k^2/2 * Real.cosh (k*(Z+δ))
```

### `MemoryInMotion.InvariantSector.zero_coordinate_exhausts_carrier`

Source: `lean/MemoryInMotion/InvariantSector.lean:34`.

```lean
theorem zero_coordinate_exhausts_carrier (V₀ HC H : ℝ)
    (hinitial : H = V₀) (hnow : H = V₀ + HC) : HC = 0
```

### `MemoryInMotion.InvariantSector.exact_decimal_stock_gap`

Source: `lean/MemoryInMotion/InvariantSector.lean:37`.

```lean
theorem exact_decimal_stock_gap :
    (14607041730267196:ℚ)/10^16 - 12422575630156865/10^16 =
      2184466100110331/10^16
```

## PeriodicBounds

Kernel-checked rational arithmetic conditional on the analytical estimates supplying those constants. Tent lemma checks antiderivative values, not an integral theorem.

### `MemoryInMotion.PeriodicBounds.multiplier_tail_bounds`

Source: `lean/MemoryInMotion/PeriodicBounds.lean:8`.

```lean
theorem multiplier_tail_bounds :
    (7:ℚ)/30*(106/1000)+(538/1000)/3*(10/49)*(264576/100000) < 13/100 ∧
    (7:ℚ)/30*(106/1000)+(538/1000)/5*(118/343)*(264576/100000) < 13/100 ∧
    (7:ℚ)/30*(106/1000)+(538/1000)/7*(254/2401)*(264576/100000) < 13/100 ∧
    2*(538:ℚ)/1000/9 < 13/100
```

### `MemoryInMotion.PeriodicBounds.first_multiplier_lower`

Source: `lean/MemoryInMotion/PeriodicBounds.lean:13`.

```lean
theorem first_multiplier_lower :
    (2:ℚ)/5 < (535/1000)*(755/1000)*(1-4/1536)
```

### `MemoryInMotion.PeriodicBounds.denominator_bound`

Source: `lean/MemoryInMotion/PeriodicBounds.lean:15`.

```lean
theorem denominator_bound : 1-(1+(156:ℚ)/100)*(13/100) > 66/100
```

### `MemoryInMotion.PeriodicBounds.parameter_bound`

Source: `lean/MemoryInMotion/PeriodicBounds.lean:16`.

```lean
theorem parameter_bound : (3:ℚ)/2/(1-375/10000) < 156/100
```

### `MemoryInMotion.PeriodicBounds.map_bound`

Source: `lean/MemoryInMotion/PeriodicBounds.lean:17`.

```lean
theorem map_bound : (31:ℚ)/100*(375/10000) < 5/100
```

### `MemoryInMotion.PeriodicBounds.contraction_bound`

Source: `lean/MemoryInMotion/PeriodicBounds.lean:18`.

```lean
theorem contraction_bound :
    (31:ℚ)/100*(104/1000) + (34/100)*((3/2)*(104/1000)/(1-375/10000)^2)*(375/10000)
       < 4/100
```

### `MemoryInMotion.PeriodicBounds.stock_second_harmonic_margin`

Source: `lean/MemoryInMotion/PeriodicBounds.lean:21`.

```lean
theorem stock_second_harmonic_margin : (2+(5:ℚ)/100)*(5/100) < 1/2
```

### `MemoryInMotion.PeriodicBounds.tent_first_moment`

Source: `lean/MemoryInMotion/PeriodicBounds.lean:24`.

```lean
theorem tent_first_moment :
    ((1:ℚ)/3-1/4+1/10) + ((2^2*4/6-2^3*4/6+2^4/4-2^5/30) -
      (4/6-4/6+1/4-1/30)) = 7/30
```

## PeriodicExistence

Complete nonempty metric space; an actual self-map with ContractingWith q. Does not define the concrete RX Wiener space or prove its analytic bounds.

### `MemoryInMotion.PeriodicExistence.abstract_fixed_point`

Source: `lean/MemoryInMotion/PeriodicExistence.lean:9`.

```lean
theorem abstract_fixed_point {X : Type*} [MetricSpace X] [CompleteSpace X]
    [Nonempty X] (F : X → X) (q : NNReal) (h : ContractingWith q F) :
    ∃! x, F x = x
```

## History

Nonzero profile coefficient/determinant for algebraic cancellation; periodicity with nonzero period for observer noninjectivity. No Fourier completeness theorem is asserted.

### `MemoryInMotion.History.fourier_return_iff`

Source: `lean/MemoryInMotion/History.lean:8`.

```lean
theorem fourier_return_iff (b phase moment : ℂ) (hb : b ≠ 0) :
    b * Complex.exp phase * moment = 0 ↔ moment = 0
```

### `MemoryInMotion.History.two_port_moments`

Source: `lean/MemoryInMotion/History.lean:12`.

```lean
theorem two_port_moments {a b c d x y : ℂ} (hdet : a*d-b*c ≠ 0)
    (h₁ : a*x+b*y=0) (h₂ : c*x+d*y=0) : x=0 ∧ y=0
```

### `MemoryInMotion.History.periodic_observer_not_injective`

Source: `lean/MemoryInMotion/History.lean:18`.

```lean
theorem periodic_observer_not_injective {X : Type*} (f : ℝ → X) (P : ℝ)
    (hP : P ≠ 0) (h : ∀ t, f (t+P)=f t) : ¬ Function.Injective f
```

### `MemoryInMotion.History.echo_sign_reversal`

Source: `lean/MemoryInMotion/History.lean:25`.

```lean
theorem echo_sign_reversal (Q integral : ℝ) (h : -Q=Q+integral) : integral = -2*Q
```
