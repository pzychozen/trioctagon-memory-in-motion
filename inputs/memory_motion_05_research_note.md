# Memory in motion 05 — Exact nonlinear recurrence and two internal periods

11 December 2026. Exploratory mathematical continuation of investigations 01–04. No production changes, no new evolution law. We retain the continuous reciprocal chiral exchange candidate (RX), including its original finite-width carrier and two-port receiver. The result here is an explicit nonlinear periodic-solution existence proof, with a numerical example and independent forward replay. It concerns a prepared invariant sector of RX, not the discrete native-F hybrid or the physical universe.

## 1. Retained model, symmetry and reduction

Source: `NATIVE_RECIPROCAL_EXCHANGE_01_PROOF_REVIEW.md`, §§S2–S4, A1–A2 (source registration, finite normalized tents, exchange and power); `PROOF_SOURCE_REVIEW.md`, §3 (fixed-yaw matrix); `REPORT(20261018-110853).md`, §1 (carrier geometry); `REPORT(20261018-124745).md`, §§1,3 (selected width and profiles); `memory_motion_04_research_note.md`, §§1–2 (periodic carrier response). No prior publication is amended by this probe.

Keep the width-one geometry

    R = (sqrt(7)/2)(sqrt(3)/12+sqrt(6)/4)/(1+sqrt(3)/2),
    L = 2πR, ε = L/32, θ = atan(2/sqrt(3)),
    d = 2Rθ, s₁ = L/2−d/2, s₂ = L/2+d/2.

The propagation speed and the existing positive exchange coefficients are all set to one in normalized model units, as in probe 04. In particular c=G=η_N=η_R=α_N=β_R=1. The retained equations are

    Ω̇ = −(i/2)(Kᵀy)×Ω,    y = B*p,
    p_t + r_s = B(f−z),    r_t + p_s = 0,
    ż = y,               f = K(Re Ω × Im Ω),
    K = 1/sqrt(7) [[sqrt(2),sqrt(2),sqrt(3)],
                   [sqrt(2),sqrt(2),−sqrt(3)]].

Here Bv=b₁v₁+b₂v₂ uses the original two normalized tents. The conserved trial total stock is H_N+H_C+H_R, where H_N=||Ω||²/2, H_C=∫(p²+r²)ds/2 and H_R=||z||²/2. No physical interpretation of this stock is assumed.

Use the unit symmetric port vector v=(1,1)/sqrt(2), define k=||Kᵀv||=sqrt(8/7), and ŵ=Kᵀv/k=(1,1,0)/sqrt(2). Choose e₁=(1,−1,0)/sqrt(2) and e₂=ŵ×e₁. Then e₁×e₂=ŵ. In the following Z is a real scalar receiver coordinate, not either historical Z observer:

    z = Zv,
    Ω = sqrt(D)[cosh(kZ/2)e₁ − i sinh(kZ/2)e₂], D>0.

The complex bilinear invariant is Ω·Ω=D. The native chirality is −(D/2)sinh(kZ)ŵ. Therefore f=−(Dk/2)sinh(kZ)v. If p is even and r odd under the circle reflection s→L−s, then y is symmetric: y=Yv. The symmetric forcing profile b=Bv=(b₁+b₂)/sqrt(2) is even, so those carrier parities persist. Substitution into the native equation gives precisely the derivative of the displayed Ω when Ż=Y. This is an exact invariant sector, not an approximation of the nonlinear native exchange.

Consequently the full equations reduce to

    Ż = ∫ b p ds,
    p_t + r_s = b q,    r_t + p_s=0,
    q = −Z − (Dk/2)sinh(kZ).

We seek a self-consistent periodic Z, rather than impose it as an external input. The native invariant D is selected as part of the preparation; no exchange coefficient is changed. The prescribed target period is P=2L=2T, twice the free carrier circuit time T=L (c=1). This is a deliberate commensurate-branch construction, not a prediction that all initial data spontaneously choose this period.

## 2. Solve the carrier exactly at the odd harmonics

Let ν=π/L=1/(2R). Seek real even functions of phase ϑ=νt satisfying Z(ϑ+π)=−Z(ϑ). Their harmonics are odd positive integers j. Write Z=Σ Z_j cos(jϑ), q=Σ q_j cos(jϑ).

For ω_j=jν, define the periodic resolvent L_j=(ω_j²+∂_s²)^−1. No spatial eigenfrequency equals ω_j: the spatial frequencies are 2πn/L=2nν. The exact periodic Green function is

    G_j(s) = sin(ω_j |wrap_L(s)|)/(2ω_j).

It solves (∂_s²+ω_j²)G_j=δ_periodic; the derivative jump at zero is one and the derivatives at ±L/2 are zero for odd j. Thus L_j b=G_j*b. With

    p(s,t)=Σ ω_j q_j (L_j b)(s) sin(jνt),
    r(s,t)=Σ q_j ∂_s(L_j b)(s) cos(jνt),

both carrier PDEs hold by direct differentiation. The receiver equation holds exactly iff

    Z_j = −S_j q_j,
    S_j = ⟨b,L_j b⟩.

Write ℳ for the diagonal multiplier by S_j. The nonlinear scalar equation is

    Z = ℳ[Z+(Dk/2)sinh(kZ)].                          (1)

All terms in this equation are derived by eliminating the existing carrier. The motion is autonomous if (1) is solved; neither q nor Z is prescribed to the resulting evolution.

The exact normalized tent autocorrelation is C(δ)=ε⁻¹F(|δ|/ε) on |δ|≤2ε, zero outside the support (periodic extension), where

    F(x)=2/3−x²+x³/2  (0≤x≤1),
        (2−x)³/6      (1≤x≤2).

Since 2ε<d and d+2ε<L/2, the two self and two cross terms yield

    S_j = (1/ω_j)∫₀² F(x) sin(ω_j ε x)dx
          + sin(jθ) sinc⁴(jπ/64)/(2ω_j).              (2)

The cross term follows by the even autocorrelation and the transform of a normalized triangular tent. This is not a point-port approximation. The Green function also gives the universal bound |S_j|≤||b||₁²/(2ω_j)=1/ω_j.

The following explicit bounds will be used to prove the nonlinear orbit, rather than infer existence from a numerical return:

    .4 < S₁ < 1,    sup_{j≥3 odd}|S_j| < .13.          (3)

Proof: direct rational radical bounds give .535<R<.538 and ε<.106 (use π<22/7). The self term has magnitude at most ε∫₀² xF(x)dx=7ε/30, using |sin u|≤|u|. At j=1 it is nonnegative. The lower bound follows from R sinθ sinc⁴(π/64), with sinθ>.755 and sinc(π/64)>1−1/1536; Bernoulli's inequality bounds its fourth power below by 1−4/1536. The result is >.402873>.4. The upper bound S₁≤ε+R<1 is sufficient. For j=3,5,7, use (2), the self bound and the exact identities sin3θ=10sqrt(7)/49, sin5θ=−118sqrt(7)/343, sin7θ=−254sqrt(7)/2401. Their resulting bounds are respectively <.121565, .122672, .046246. For j≥9, the Green bound is ≤2R/9<.12. The claimed .13 bound follows. All these conservative rational inequalities are checked in the script using exact fractions (the elementary trigonometric inequalities and polynomial integration are part of the written proof).

## 3. Constructive existence at finite nonzero amplitude

The Wiener algebra norm ||Z||_W=Σ|Z_j| equals the sum of absolute complex Fourier coefficients for a real even cosine series. This is a complete Banach algebra under multiplication in the full periodic function space. We use the closed even, half-wave-antisymmetric subspace for Z. Nonlinear odd analytic functions preserve that subspace. Projection onto a subset of cosine coefficients has norm at most one. Define

    N(Z)=sinh(kZ)/k−Z,
    b₀=1/S₁−1 >0,
    b_D=Dk²/2.

Equation (1) becomes Z=ℳ[(1+b_D)Z+b_D N(Z)]. Fix any first cosine coefficient a with 0<a≤.4 and write Z=a cosϑ+W, W containing only odd j≥3. From the first harmonic,

    b_D(W)=b₀/(1+N₁(Z)/a).                            (4)

The other harmonics must satisfy the fixed point equation

    W = F_a(W) = T(b_D(W)) Π_⊥ N(a cosϑ+W),
    T(b)=bℳ_⊥[I−(1+b)ℳ_⊥]^−1.                       (5)

Here Π_⊥ removes the first harmonic. Use the closed ball ||W||_W≤.05a. Throughout it, ||Z||≤1.05a≤.42. By the positive series and Banach algebra product bounds,

    ||N(Z)|| ≤ sinh(k||Z||)/k−||Z||,
    Lip(N) ≤ cosh(k·.42)−1 < .104,
    ||N(Z)||/a ≤ (sinh(k·.42)/k−.42)/.4 < .0375.

The ratio bound for smaller a follows termwise from the positive series after dividing by a. The first inequality is for the scalar series majorant, not a statement that ||sinh(kZ)|| equals sinh(k||Z||). The final bounds follow from k²=8/7, positive Taylor series, and a geometric bound on the omitted tails; the script checks their exact rational bounds.

By (3), b₀<1.5, so 0<b_D≤1.5/(1−.0375)<1.56. The diagonal denominator is uniformly bounded away from zero:

    |1−(1+b_D)S_j| ≥ 1−2.56·.13 > .66.

Therefore ||T||≤1.56·.13/.66<.31. Its derivative with respect to b is diagonal with entries S_j(1−S_j)/(1−(1+b)S_j)², so ||T'||≤.13·1.13/.66²<.34. Also

    |b_D(W)−b_D(V)| ≤ [1.5·.104/(a(1−.0375)²)]||W−V||.

It follows that

    ||F_a(W)|| ≤ .31·.0375 a < .05 a,
    Lip(F_a) ≤ .31·.104
                + .34·[1.5·.104/(1−.0375)²]·.0375 < .04.

The explicit upper bound is 0.034387006240513. Hence the contraction theorem gives one fixed point in this ball for each a∈(0,.4], with D=2b_D/k²>0 determined by (4). This is an existence proof at nonzero amplitude, including the .4 numerical example; it is not only a local implicit-function argument with unknown radius. It asserts uniqueness only in the specified fixed-point ball and ansatz, not uniqueness or stability of all RX periodic solutions.

Regularity and reconstruction: from |S_j|≤1/(jν), (1) maps Wiener regularity of the nonlinear expression to one additional weighted Fourier degree of Z. Weighted Wiener norms Σ(1+|j|)^m |c_j| are Banach algebra norms, and sinh converges there. Iterating gives all finite weighted degrees for Z and q. The spatial normalized tent b belongs to H¹_per. In spatial Fourier coefficients the two carrier reconstruction multipliers are ω_j/(ω_j²−(2nν)²) and i(2nν)/(ω_j²−(2nν)²); each is bounded by 1/ν, because |j−2|n||≥1. Thus the sums converge in continuous time with spatial H¹ regularity and continuous time derivatives in L² (indeed the rapid time coefficients give more time regularity). Termwise verification of the PDE and port readout is legitimate. This reconstructs a nontrivial solution of the *full continuous* RX equations with the chosen initial profile. Uniqueness of the existing RX evolution identifies it as its autonomous trajectory. No spatial truncation enters the existence proof.

The fundamental cosine coefficient is nonzero, so the receiver and full state have minimum period P=2T. The higher harmonics are not invented corrections to the operator; they solve the original nonlinear equation. As a separate small-amplitude expansion, letting D₀=2(1/S₁−1)/k²,

    D = D₀ − (D₀ k²/8)a² + O(a⁴),
    Z₃ = [S₃ D₀ k⁴/(48(1−S₃/S₁))]a³ + O(a⁵).

These follow by comparing cubic terms using cos³ϑ=(3cosϑ+cos3ϑ)/4. Analytic dependence near zero follows from the same contraction or analytic implicit function theorem after writing W=aU and extending the divided equations at a=0. Numerically the coefficients are D₀=2.3252524337369533, quadratic coefficient −.332178919105279, cubic Z₃ coefficient .0104787574702011.

## 4. The two clocks and self-rewriting carrier history

The exact solution satisfies

    Z(t+T)=−Z(t), z(t+T)=−z(t), Ω(t+T)=conj Ω(t),
    p(t+T)=−p(t), r(t+T)=−r(t).

All three individual trial stocks repeat at T because their definitions are quadratic in the carrier/receiver and the native norm is even in Z. Native chirality reverses sign. Reflection parity also gives ∫pr ds=0 at every time. Energy is exchanged between the stores, despite zero spatially integrated oriented carrier flux. These are exact symmetry consequences, not approximate return measurements. At t=T/2, all odd cosines vanish: Z=0, r=0, Ω is real and H_N=D/2. The receiver is empty and the external stock resides in p. At t=T the initial stocks recur but the sign-resolved state is different. In fact H_R has fundamental period T: for W in the proved ball, |Z(0)|≥.95a, and Z vanishes at T/2. More generally its Fourier coefficient at harmonic 2 is nonzero, since Z² differs from a²cos² by at most (2a+.05a).05a=.1025a² in Wiener norm, less than the a²/2 coefficient at harmonic 2. All its harmonics are even. Thus an observer using H_R alone has period T, exactly half that of the full signed state. This is an observation-dependent period, not the introduction of distinct physical times.

An especially strong distinction occurs at t=T/2 and t=3T/2 **on the same autonomous trajectory**: the native complex state is exactly the same (sqrt(D)e₁), the old receiver is zero, and all three stocks match. The carrier's p profiles have opposite signs, with r=0. They are nonzero because the conserved total exceeds D/2 (the nonzero initial receiver alone suffices). Even the native instantaneous derivatives are opposite and nonzero. To see this without numerical differentiation, j|S_j|≤1/ν=2R<1.076 and (5) imply Σ_{j≥3}j|W_j|≤(1.56·1.076/.66)·.0375 a <.096a. Thus the first cosine's derivative −a at ϑ=π/2 cannot be canceled by the remaining harmonics. This proves that the same native/receiver state and the same stock observations have different immediate native futures, distinguished by the sign-resolved carrier memory. In the a=.4 numerical solution Y at the first of these two visits is approximately −.3709484687; the native speed is .2989246639, with the sign of the vector derivative reversed at the second visit. The carrier L² distance between those visits is about 1.610704. There is no contradiction with determinism of the full state.

The result also answers a precise version of self-regenerating memory. Let U(t) be the free two-component carrier group, with U(T)=I; Q=(p,r). For every t on the constructed orbit, Duhamel gives

    Q(t+T)=Q(t)+∫_t^{t+T} U(t+T−u)(B(f(u)−z(u)),0)du.

Since Q(t+T)=−Q(t), the integral equals −2Q(t). The next circuit contributes +2Q(t), returning the complete carrier state to its original value. This is an exact, self-consistent replacement of the circulating profile by its negative and then its original; it uses the endogenous drive rather than an external control schedule. It neither establishes that the tagged old field literally disappears nor that the branch is an attracting oscillator. The split is a linear Duhamel decomposition along a single nonlinear coupled solution. Over a full orbit the signed work into each of the three stocks integrates to zero, although the individual stocks vary. Nontrivial periodicity is proved for the given preparations and positive parameters; spontaneous formation from an initially empty carrier/receiver is still open.

## 5. Numerical witness and independent replay

The script evaluates (2) using 96-point Gauss quadrature on each cubic interval, independently checks it against the spatial Fourier sum up to |n|=16384 (maximum discrepancy 3.33e−16 on odd j=1,…,31), solves harmonic balance with 20 and 32 odd harmonics, and independently iterates the fixed-point formula (5) with amplitude .4. The latter reaches agreement with the root solution within the stated floating tolerances, in eight iterations to its final difference 4.64e−18. The exact contraction bound is independent of these finite computations. In the .4 case:

    S₁ = .42942125143282794,  D = 2.2728165248333654,
    Z(0)=.4006646023636246,
    Z₁=.4, Z₃=.0006663551261824912, Z₅=−.00000175300449560337,
    P=6.74125587005557, T=3.370627935027785.

The time-harmonic residual on an independently denser grid, including more omitted harmonics, is about 2e−16. This is numerical corroboration; it is not the proof of existence or a validated error bound on every Fourier coefficient. The .8 amplitude calculation also appears in the raw results as an exploratory numerical result **outside the .4 proof scope**.

The reconstructed initial native, receiver and carrier profiles were then independently integrated using the full two-port RX equations with spatial Fourier-Galerkin truncation and DOP853. The integrator was not constrained to periodic motion, the symmetric sector, or the scalar fixed-point equation. Full-state distance uses the ordinary complex Euclidean native norm, real receiver norm and carrier L² norms in the unit-weight model. Initial H_N,H_C,H_R at N=256 are 1.2422575630,.1381805482,.0802660618. The maximum native excursion is .6506897897. For the tightest replay:

| t | native chirality along ŵ | H_N | H_C | H_R |
|---:|---:|---:|---:|---:|
| 0 | −.5017769564 | 1.2422575630 | .1381805482 | .0802660618 |
| T/2 | 0 (analytic) | 1.1364082624 | .3242959106 | 0 (analytic) |
| T | +.5017769564 | 1.2422575630 | .1381805482 | .0802660618 |
| 3T/2 | 0 (analytic) | 1.1364082624 | .3242959106 | 0 (analytic) |
| 2T | −.5017769564 | 1.2422575630 | .1381805482 | .0802660618 |

| Retained spatial modes | Relative full-state return error |
|---|---:|
| −64…64 | 2.0975e−7 |
| −128…128 | 7.5450e−9 |
| −256…256 | 2.4575e−10 |
| −256…256, tighter tolerances | 2.4575e−10 |

Maximum total-stock drift in the last replay is 3.77e−15. The half-period native conjugation error is 9.03e−12, carrier sign-reversal error 2.11e−10, and full-period absolute state return error 4.20e−10. The errors decrease with spatial refinement rather than simply tighter solver tolerances. These are finite simulation results, not certified PDE error estimates. As a negative comparison, clearing the initial carrier and receiver while keeping the same native state gives a relative return discrepancy of .21959 at 2T. This is not proof that all empty-external preparations fail to form periodic states; it demonstrates that our prepared recurrence does not follow merely from that native starting geometry.

## 6. Conclusion and next question

Within the existing continuous RX candidate, the mathematical system admits genuine nonlinear recurrence sustained by its own native/carrier/receiver interaction, with no externally scheduled drive. On the explicitly constructed family, all stock readouts repeat twice per full signed cycle. History propagates, returns, reverses and reconstitutes the carrier field; the signed native chirality records a distinction that a stock-only observer cannot see. This makes a precise bridge between the earlier memory/observer observations and a self-consistent periodic solution.

The chosen invariant sector, time commensurability, unit exchange coefficients and prepared nonempty carrier/receiver are explicit selections by the investigator. Neither spontaneous generation from empty external state, orbit stability, general recurrence for the original full nonlinear native-step hybrid, nor a physical theory of time is established. The proof is a written constructive argument supported by exact rational and numerical calculations; it has not been independently reviewed or formally checked by Lean. Lean formalization could target the bounded multiplier estimate, fixed-point existence and symmetry identities as separable lemmas. No software integration, modification or Git operation is authorized or performed by this research.

Companion files: `memory_motion_probe_05.py`, `memory_motion_probe_05_results.json`.
