# Investigation 06: invariant leaves, return obstructions and stability

11 December 2026. Analytical arguments below are independently reviewed deductions within continuous RX. They are not all Lean formalizations. Numerical statements refer to the real Fourier-Galerkin solver and raw files in `../evidence`. No altered evolution law is used.

## 1. State, invariants and the prepared-orbit obstruction (06-I)

Write Ω=a+ib, χ=a×b, y=B*p, μ=η_N/(2α_N). The equations are Ωdot=-iμ(Kᵀy)×Ω, p_t+c r_s=B(η_N Kχ-η_R z), r_t+c p_s=0, zdot=(η_R/β_R)y. All coefficients are positive. The circle, two finite tents and fixed yaw are the original ones.

Conserved quantities are H=α_N||Ω||²/2+(||p||²+||r||²)/2+β_R||z||²/2; D=Ω·Ω (complex bilinear); J=||Ω||²-2|e·Ω|², with e=(1,-1,0)/sqrt(2) in ker K; and the mean of r. J is inherited from the published projection-capacity theorem, not a newly discovered invariant. Native intensity is at least max(|D|,J); from empty stores, external stock is at most α_N[I(0)-max(|D|,J)]/2. This is a capacity ceiling, not a reachability theorem.

In the reflection sector, y=Yv, z=Zv, v=(1,1)/sqrt(2), k=||Kᵀv|| and w=Kᵀv/k. Put γ=η_N β_R/(2α_N η_R) and A=-iγk[w]×. Then Ωdot=AΩ Zdot, so C=exp(-AZ)Ω is constant: differentiating gives -A exp(-AZ)Ω Zdot+exp(-AZ)AΩ Zdot=0. Commutation holds because A is one constant matrix. It does not extend to arbitrary two-coordinate receiver paths.

For the 05 branch C=sqrt(D)e, D>0. Empty external stores have Z=0, so matching C fixes Ω=sqrt(D)e, χ=0 and q=0. The constant full state solves RX; the inherited global two-sided uniqueness theorem makes it the only trajectory. Thus this leaf cannot form the nontrivial prepared orbit from empty stores. Clearing the original external stores also lowers H by about 0.2184466100 (14.9549%). Energy-norm distance to that orbit is at least |sqrt(2H_old)-sqrt(2H_new)| in unit coefficients, by the reverse triangle inequality. Both obstructions are exact; the quoted decimal stocks are floating approximations.

For an offset leaf use Ω(Z)=sqrt(D)[cosh(γk(Z+δ))e-i sinh(γk(Z+δ))e₂], e₂=w×e. Then

    Vδ(Z)=β_R Z²/2 + α_N D cosh(2γk(Z+δ))/2,
    H=Vδ(Z)+H_C,
    q=-(η_R/β_R)Vδ'(Z),
    Vδ''=β_R+2α_N D γ² k² cosh(2γk(Z+δ))>0.

V is strictly convex and coercive. An empty launch has H=Vδ(0); if δ≠0 then q(0)≠0 and the accessible set is the interval between 0 and the other root of Vδ(Z)=Vδ(0). For δ>0 the other root is negative; initially Zddot=(η_R/β_R)||Bv||²q(0)<0. At any later Z=0, conservation forces H_C=0. Thus p=r=0, z=0 and Ω=Ω(0): that encounter would be an exact full return, not merely receiver recurrence. Two-sided uniqueness would make the entire initial trajectory periodic. This does not prove such an encounter occurs.

At unit coefficients, preserving D and matching the 05 total stock gives δ=acosh(2H/D)/k≈0.69086969456, ||Ω(0)||≈1.70921278548. J=-D is also matched. C is different. The accessible interval is approximately [-0.79632490334,0], with minimum at Z*≈-0.39318189176. These numerical endpoints are root estimates, not interval-certified enclosures. Each finite-N experiment matches its own truncated prepared energy; the difference from the continuum stock is explicitly retained in its initial invariants.

## 2. Exact Fourier constraints and a new empty-return theorem (06-R)

Use wσ=p+σr (without sqrt(2)), σ=±1, spatial frequency k_n=2πn/L and ω_n=ck_n. For zero initial carrier, the characteristics give

    ŵσ,n(P)=exp(-iσω_n P) Σ_i b̂i,n ∫₀ᴾ exp(iσω_n t) q_i(t)dt.

This is valid for every P>0, including noncommensurate P, and is necessary and sufficient for zero terminal carrier when imposed for all n and both signs. Here

    b̂i,n=L⁻¹ sinc²(nπ/32) exp(-ik_n s_i),
    s₁=L/2-Rθ, s₂=L/2+Rθ, θ=atan(2/sqrt(3)).

The only tent zeros are n=32m≠0. At n=0 the constraint is ∫(q₁+q₂)=0. For nonzero n not divisible by 32, reality of q and the two propagation signs imply the two complex equations with rows (b̂1,n,b̂2,n) and their conjugates. Their determinant is a nonzero multiple of sin(2nθ). It never vanishes: if θ/π were rational, exp(2iθ) would be a root of unity, so 2cos(2θ)=-2/7 would be a rational algebraic integer and hence an integer, a contradiction. The same argument excludes sin(2nθ)=0 for any nonzero integer n. Therefore each individual moment Q_i(n)=∫₀ᴾ exp(iω_n t)q_i(t)dt must vanish at every such n. No point-port limit is taken.

**Theorem 06-R1 (no subcircuit return from an active empty launch).** For the exact finite-width continuum RX with the stated geometry and positive coefficients, p(0)=r(0)=z(0)=0 and Kχ(0)≠0 imply that p(P),r(P) cannot both vanish at any 0<P<T=L/c. This excludes a full return as well.

**Proof.** Suppose they vanish. Extend each continuous q_i on [0,P] by zero to (P,T) and regard it as a T-periodic L² function g_i. The previous moment equations say that its Fourier coefficients vanish except at indices divisible by 32 (the unrestricted individual mean is also such an index). Fourier uniqueness therefore makes g_i T/32-periodic almost everywhere. The piecewise continuous representative can have jumps only at 0 and P modulo T. A nonzero jump at 0 has 32 distinct translates under T/32-periodicity; there are at most two possible jump locations. Thus that jump must vanish. Its right and left limits are q_i(0) and 0, so q_i(0)=0 for each port. But q(0)=η_N Kχ(0)≠0, contradiction. Piecewise continuity justifies passing from the L² equality to one-sided limits away from the two joins. The native/receiver coordinates are C¹ under the inherited mild-flow theorem, so q is continuous. □

The theorem is specific to the continuum's entire Fourier sequence, real two-port drive, both propagation directions, this rational tent width and nondegenerate contact phases. It is not a finite-Galerkin theorem. It does not exclude P>T, near returns, individual-store zeros, or partial-state coincidence. If q(0)=0 under the empty RX preparation, uniqueness gives stationarity; an externally prescribed pulse may instead begin later. Indeed a smooth zero-mean pulse train of period T/32, supported in a small subinterval of each cell, can finish before T and leave the carrier empty. This illustrates why autonomous active launch, rather than all imaginable forcing histories, is the correct claim.

A simpler purely driven corollary: if P≤31T/32, the zero extension contains a whole period T/32; periodicity forces q=0 almost everywhere. No nonzero initial value hypothesis is needed for that corollary.

**Theorem 06-R2 (symmetric endpoint).** In the offset boost sector of §1, a nonstationary empty launch cannot return to empty carrier exactly at T either. The Fourier conditions at P=T make q T/32-periodic. Since q is a strictly decreasing bijective function of Z, Z(T/32)=Z(0)=0. Section 1 then forces a complete return at T/32, contradicting 06-R1. This endpoint conclusion is sector-specific.

For a prospective full orbit of period mT, the moment conditions remove temporal harmonic indices ℓ=mn whenever n is nonzero and not divisible by 32. They do not remove the other temporal harmonics. For 2T, even harmonics are forbidden except multiples of 64; odd harmonics remain. This explains why 05's odd-harmonic resolvent is compatible with return conditions while its nonempty preparation remains essential to that particular leaf. At P=T only multiples of 32 remain, plus the possible antisymmetric constant drive with mean sum zero.

## 3. Autonomous memory and natural frequencies (06-M)

Carrier elimination gives y(t)=B*U_p(t)Q₀+∫₀ᵗR_B(t-u)q(u)du with the original periodic overlap kernel. In an empty symmetric launch,

    Zdot(t)=∫₀ᵗ R_b(t-u)[-Vδ'(Z(u))]du

in unit coefficients, where R_b(t)=LΣ_n|b̂_n|² cos(ω_n t). No oscillator or prescribed odd waveform has replaced the carrier. The initial derivative is zero, despite nonzero initial source.

Linearization about the unique minimum Z* gives κ=Vδ''(Z*)>0 and the nonresonant dispersion equation 1=κS(ω), S(ω)=LΣ|b̂_n|²/(ω²-ω_n²). S'(ω)<0 for ω>0 between active poles. Each interval between adjacent active poles, including (0,first pole), contains one root. At tent zeros the absent pole must be removed; free uncoupled waves are treated separately. The nonlinear offset launch excites several of these modes. The measured peaks near periods 1.99T, .846T and .324T follow from the actual transfer function, not an imposed ratio. FFT bins are not exact periods, and weak/missing peaks can depend on preparation. Quadratic stocks create sum/difference harmonics and do not universally halve the period away from the centered branch.

## 4. Volume preservation and the stability boundary (06-S)

Use the real orthonormal Fourier basis 1/sqrt(L), sqrt(2/L)cos(k_ns), sqrt(2/L)sin(k_ns). The finite state has 6+2+2(1+2N)=10+4N real coordinates, with no independently varied conjugate duplicates. D_s has blocks [[0,k_n],[-k_n,0]]. Let B_N be the actual tent projections. The finite equations are a'=μ(KᵀB_Nᵀp)×b, b'=-μ(KᵀB_Nᵀp)×a, z'=B_Nᵀp, p'=-D_s r+B_N(K(a×b)-z), r'=-D_s p for unit coefficients.

Every diagonal Jacobian entry vanishes: a' is independent of a, b' of b, z' of z, p' of p, and r' of r. Thus divergence is exactly zero. The paired B_N/B_Nᵀ and skew D_s preserve the positive quadratic stock, giving bounded global solutions and compact finite-volume invariant balls. Liouville's determinant formula yields volume preservation. Poincaré recurrence then holds for almost every point with respect to full-dimensional Lebesgue measure on each ball. No periodic orbit can attract an open full-dimensional basin: any compact positive-volume subset of such a basin would have constant volume, while eventual concentration into arbitrarily small tubular neighborhoods of the orbit contradicts volume preservation (equivalently, recurrence excludes almost every non-orbit point in that basin). This does not establish recurrence for the measure-zero empty-preparation manifold or invariant leaves; those need their own invariant measure. No infinite-dimensional volume or recurrence theorem is asserted.

The inherited flow also has reverser (Ω,z,p,r)↦(Ω,z,-p,r). Time reversal and two-sided uniqueness prohibit a trajectory from joining a different complete periodic orbit at finite time. They alone do not exclude every type of asymptotic approach.

Numerical monodromy integrates the exact real variational equations over P=2T. Initially, truncating the continuum orbit produced a nonperiodic base with small apparent growing multipliers; those data are retained as failed stability diagnostics. Re-solving harmonic balance with each finite-N multiplier restores the finite system's periodic orbit (amplitude held fixed; D_N converges to D). N=32,64 at a=.4 and N=64 at a=.05 then show no resolved multiplier outside the unit circle. The tight N=64,a=.4 case has orbit defect 3.12e-15, time neutral residual 4.91e-15, maximum modulus 1+2.58e-14 and log|det M|=-1.57e-8. The high-frequency accumulation of integration error is visible in the determinant; near-one eigenvalue conditioning is retained, not dismissed. Small residuals do not validate ill-conditioned eigenvalues or establish semisimplicity of all neutral directions.

Twenty-period nonlinear tests include fixed H,D,J,C symmetric carrier perturbation; fixed H,D,J reflection-breaking carrier perturbation; receiver/native offsets changing C; and a common-phase symmetry perturbation changing complex D. Phase-minimized distances remain comparable to their initial scale. These are finite-time numerical evidence. Nonlinear orbital stability, invariant-leaf KAM assertions and the PDE Floquet spectrum remain unresolved.

## 5. Bounded empty-launch campaign (06-N)

Zero external states were used in every launch. Families: dark real aligned; original 05 native state unloaded; D/H/J-matched offset with different C; and (1,exp(iφ),1) for φ=.2 and π/2. DOP853, real Fourier cutoffs N=32,64, 60 carrier circuits; the matched offset also uses a 100-fold tighter tolerance. Full initial complex states and tolerances are in each JSON, full sampled states in NPZ. Return searches exclude t≤T and minimize the complete energy-norm distance within sampled local minima. The diagnostic does not identify every possible extremely narrow minimum, and it is not an infinite-time search.

At N=64 the best sampled/refined relative returns are about .1103 (matched offset), .0689 (old unloaded), .0315 (φ=.2), and .2175 (φ=π/2). Native and receiver projected returns can be much closer, with the missing difference retained primarily by the carrier. Dark control is exactly stationary. Several-frequency and near-return structure is numerical evidence, not a proof of quasiperiodicity or an exact empty-launch orbit. Asymmetric paths accumulate signed area, but none of these windows is certified a closed receiver loop; no autonomous closed-loop holonomy is claimed.

## 6. Time connection and stopping boundary (06-C)

The archived clock updates q modulo N and t by an explicit dt; the native recurrence contains neither. The staged scalar is λρ cos(3(θ-θ_lock))exp(-γt), whereas EMA is m'=a m+(1-a)j with a=.99. For constant nonzero j, update inference n=log(1-m/j)/log a is ill-conditioned near m=j: |dn/dm|=1/(|j-m||log a|). Adjacent updates differ by |j|(1-a)a^n. At j=.83611554 and absolute resolution 1e-8, adjacent-count distinguishability fails after roughly 1356 updates. Exact real injectivity is not unlimited reliable storage.

The older discrete scalar paper uses φ_t=ωt+κ tan(ρ_t-ρ*); the continuous paper explicitly uses φdot=ω+κW(ρ), ρdot=ν(1-ρ)sin(E₀+A sinφ), with a declared smooth warp. These are different models, not RX transformations already established in the source. A monotone phase requires a positive phase-rate domain. For RX a locally nonstationary observable can label a short interval, or a known orbit can supply phase modulo P; neither counts arbitrary circuits. A periodic scalar or full periodic state cannot be a globally injective clock. Receiver area is reparameterization-invariant for a prescribed path but need not be monotone. No physical proper time, relativity or consciousness claim follows.

Stop here for this candidate: a complete continuum empty-launch periodic orbit, nonlinear periodic-branch stability, and a conjugacy to the recursive-time equations are future research questions, not prerequisites for presenting the verified results.
