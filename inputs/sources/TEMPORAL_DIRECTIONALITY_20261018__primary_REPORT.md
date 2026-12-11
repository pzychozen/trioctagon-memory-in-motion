# SRG-TEMPORAL-DIRECTIONALITY-08 — when paired timing creates a directional bias

18 October 2026 · Conditional mathematical comparison · Submitted for GPT and Hilmir review

**A relative temporal cross-phase, multiplied by the actual contact separation, controls directional imbalance.** The prescribed quarter-period shift leaves a strongly biased first harmonic; exchanging which port starts late reverses the bias. It is not a pure traveller: the weaker direction remains nonzero. The imbalance is 98.9743% relative to harmonic storage and 19.6933% relative to total storage, because the static mean is retained. The half-period shift instead leaves balanced residual motion, despite nonzero integrated flux during forcing.

**The existing observers can detect the exchanged timing, but their records matter.** Every equatorial scalar record is exactly blind to that exchange throughout the causal experiment. Known-clock off-height scalar records distinguish it, as do full within-site records at every retained site. Scalar mean-square records and total mean-square records remain blind even off-height. The native comparison yields two different limited witnesses: a readout-clock change at a fixed core and one exact C-changing successor both supply a nonzero two-row determinant. Their attribution is different, and neither supplies a native circulating trajectory.

The current user request authorizes this bounded work. The [author direction](input/AUTHOR_DIRECTION_20261018.md), [work order](input/SRG_TEMPORAL_DIRECTIONALITY_08_CODEX_ORDER_20261018.md) and [comparison specification](input/TEMPORAL_COMPARISON_SPEC.md) define its scope. Earlier reports, scripts and review recommendations are source evidence, not new execution instructions. The [SRG-07 acceptance](input/retained_reviews/SRG_SOURCE_TO_EXTERIOR_07_GPT_REVIEW_20261018.md) is retained unchanged.

## 1. Fixed objects, conventions and source status

C1, C6, the normalized finite tents of width epsilon=L/32, contacts P0 and every full H/R module remain unchanged. There are 84 distinct sites, 96 labels and twelve H0=R2 aliases; H×R remains parameterized. No tube thickness, source feedback, receiver state or physical energy conversion is added.

Let R=R_Gamma, L=2 pi R, c=c_Gamma, T=L/c, chi=s/R and omega_n=nc/R. The orientation is the retained increasing-s direction. Write theta=atan(2/sqrt(3)), Cg=sqrt(3/7), Sg=2/sqrt(7), and s_±=L/2∓R theta. With spatial Fourier coefficients defined using exp(-ins/R),

\[
(b_\pm)_n=\beta_n e^{-ins_\pm/R},\quad
\beta_n=B_n/L,\quad B_n=\operatorname{sinc}^2(n\pi/32),\qquad B_0=1.
\tag{1}
\]

C1 is

\[
p_t+c r_s=S(s,t)=b_+(s)f_+(t)+b_-(s)f_-(t),\quad
r_t+c p_s=0,\quad p=r=0\quad(t\le0).
\tag{2}
\]

Its model account is E=1/2 integral(p²+r²)ds and j=cpr, with dot E=sum f_j y_j, y_j=integral b_j p ds. Source f has UL/time, p,r have U, E has U²L and integral j ds has U²L²/time. The last integral is oriented spatial flux integrated over the circle, not section power.

The retained dictionary is W=A v, separately for v=M or v=C, with A=lambda_g Rz(delta_g) fixed:

\[
f_s=2\kappa_{in}W_r/\sqrt7,\quad f_a=\sqrt3\kappa_{in}W_z/\sqrt7,\quad
f_\pm=f_s\pm f_a.
\tag{3}
\]

W_a remains omitted and there is no additional tangent sign. The native recurrence, readout clock and analysis time remain different objects. Original source locators and adopted/derived status are in [SOURCE_ADOPTION_MAP.json](SOURCE_ADOPTION_MAP.json); only the admitted snapshots were read as mathematical text.

## 2. Temporal criterion derived before the shifted controls

For real continuous histories supported in [0,t_f], define F_j(omega)=integral_0^tf f_j(u) exp(+i omega u)du. For t during forcing replace its upper endpoint by min(t,t_f); call this F_j^t. Zero-frequency values are their actual integrals.

Characteristics give w_sigma=p+sigma r as

\[
w_\sigma(s,t)=\sum_{j=\pm}\int_0^{\min(t,t_f)}
 b_j(s-\sigma c(t-u)) f_j(u)\,du.
\tag{4}
\]

At any one common reference t_ref≥t_f, the positive-time-frequency amplitudes are

\[
a_{\sigma,n}=\beta_n e^{i\omega_n t_{\rm ref}}
 \sum_{j=\pm}e^{\sigma i n s_j/R}\overline{\mathcal F_j(\omega_n)},\quad n\ge1.
\tag{5}
\]

Thus p=bar p+sum Re[(a_+ exp(-in chi)+a_- exp(+in chi))exp(i omega_n(t-t_ref))], and r has a minus sign before the a_- term. The factor in (5) has no extra two: w_sigma has twice the positive-time coefficient appearing in p. The means are

\[
\bar p=[\mathcal F_+(0)+\mathcal F_-(0)]/L,\qquad \bar r=0.
\tag{6}
\]

Equations (5)–(6) with truncated transforms give the complete finite-time field, including its time-varying amplitudes and mean. Their phase reference need not be reset at either source onset.

Writing Z_n=F_+(omega_n) conjugate(F_-(omega_n)), expansion of the two squared moduli gives

\[
D_n:=|a_{+,n}|^2-|a_{-,n}|^2
 =-4\beta_n^2\sin(2n\theta)\Im Z_n
 =8\beta_n^2\sin(2n\theta)\Im(\mathcal F_s\overline{\mathcal F_a}).
\tag{7}
\]

The sign follows from s_+−s_-=−2R theta and the positive transform sign. This expression has units U². It applies verbatim with F^t at every finite time.

Parseval, with cancellation of the opposite-direction cross terms between p² and r², yields

\[
E={L\over2}\bar p^2+\sum_{n\ge1}(E_{+,n}+E_{-,n}),\quad
E_{\sigma,n}={L\over2}|a_{\sigma,n}|^2,\quad
\int_\Gamma j\,ds={cL\over2}\sum_{n\ge1}D_n.
\tag{8}
\]

The mean contributes storage but no integrated flux, since bar r=0. In particular, a nonzero single-mode D_n does not alone establish a nonzero signed sum.

These are convergent identities, not formal frequency-response assumptions. On finite support, finite-energy piecewise continuous histories are also L1. Uniformly in t, |F_j^t|≤||f_j||_1 and beta_n=O(n^-2). The field Fourier series therefore converges absolutely, storage and flux sums have O(n^-4) summable bounds, and the characteristic/mild solution extends to the common hold used below. The energy identity is understood in its integrated, almost-everywhere sense at jumps. No attracting steady state is invoked.

B_n vanishes at nonzero n divisible by 32; it has no hard cutoff. For these actual contacts sin(2n theta) never vanishes for positive integer n: if it did, exp(2i theta) would be a root of unity, and its sum with its inverse, 2 cos(2 theta)=−2/7, would be a rational algebraic integer, which it is not. This does not supply uniform conditioning: beta_n decays and the geometric sine can approach zero. Mode nonvanishing is not an inverse bound.

The distinctions and invariances follow directly.

* One port alone has Z_n=0 at every truncated time. Proportional real histories f_-=k f_+ have real Z_n=k|F_+|² at every truncated time, including k=0. This proves the old common-real-envelope obstruction for the whole forcing history.
* Translating both histories together multiplies both transforms by exp(i omega tau); the cross term is unchanged. It translates the transient experiment without creating a residual bias.
* Exchanging the actual port drives conjugates Z_n and reverses D_n, keeping storage and the mean unchanged. It exchanges a_+ and a_- for these reflected contacts.
* Reversing the arclength coordinate is a relabelling of direction: it exchanges w_+ and w_-, takes r to −r and reverses the oriented flux sign without exchanging physical drive histories.
* Nonproportional histories can still have real cross terms at the carrier eigenfrequencies, or cancelling signed mode contributions. A final zero says nothing by itself about the earlier truncated transforms. Section 3 supplies an exact counterexample.

## 3. The six fixed pulse controls and their generated states

Only after (7), use the specified h(t)=sin²(pi t/T) on [0,T], zero outside, common F0>0 and common t_ref=3T/2. Set b=B_1. Define

\[
I_n=\int_0^T h(u)e^{i\omega_nu}du
={T\over2}\delta_{n0}-{T\over4}(\delta_{n1}+\delta_{n,-1}).
\tag{9}
\]

Expanding sin² into three exponentials proves (9) for every integer n by orthogonality over one circuit. A shifted pulse contributes exp(i omega_n d) I_n, by substitution u=v+d; shifting does not repopulate any cancelled residual mode. During forcing the exact primitive is

\[
J_n(v)=\tfrac12 E_n(v)-\tfrac14 E_{n+1}(v)-\tfrac14 E_{n-1}(v),\quad
E_m(v)={e^{i\omega_m v}-1\over i\omega_m},\quad E_0(v)=v,
\tag{10}
\]

with omega_m=mc/R and v clamped to [0,T]. Each truncated port transform is its amplitude times exp(i omega_n d)J_n(v). This resolves n=0 and ±1 without division by zero.

For lower-late lag Delta, set alpha=omega_1 Delta. Equations (5) and (9) give

\[
\bar p=F_0/c,\quad
a_+=-{bF_0\over4c}(e^{-i\theta}+e^{i\theta-i\alpha}),\quad
a_-=-{bF_0\over4c}(e^{i\theta}+e^{-i\theta-i\alpha}).
\tag{11}
\]

All residual |n|≥2 vanish, and bar r=0. These amplitudes, inserted into the field convention following (5), explicitly specify the final state. Upper-late is the swapped pair. The minus sign is essential at the shared 3T/2 phase origin; the old T-origin CO amplitude acquires a factor −1.

In units F0² L/c²,

\[
E_{\pm}={b^2\over16}[1+\cos(2\theta\mp\alpha)],\quad
E_{\rm osc}={b^2\over8}(1-\cos\alpha/7),\quad
E_{\rm mean}=\tfrac12,\quad
\Delta E=E_+-E_-={b^2\over8}\sin(2\theta)\sin\alpha.
\tag{12}
\]

The normalized integral j ds is Delta E; dimensional flux is c times the dimensional directional storage difference. The two different fractions are

\[
\eta_{\rm osc}={\sin(2\theta)\sin\alpha\over1-\cos\alpha/7},\qquad
\eta_{\rm total}={b^2\sin(2\theta)\sin\alpha\over4+b^2(1-\cos\alpha/7)}.
\tag{13}
\]

No denominator is replaced by harmonic storage when the total is intended.

| Control | Mean p/(F0/c) | E_mean | E_+ | E_- | E_total = signed work | eta_osc | eta_total |
|---|---:|---:|---:|---:|---:|---:|---:|
| CO | 1 | .500000 | .05322820 | .05322820 | .60645640 | 0 | 0 |
| LOWER_LATE_Q | 1 | .500000 | .12356219 | .00063694 | .62419913 | +.98974332 | +.19693276 |
| UPPER_LATE_Q | 1 | .500000 | .00063694 | .12356219 | .62419913 | −.98974332 | −.19693276 |
| LOWER_LATE_H | 1 | .500000 | .07097093 | .07097093 | .64194186 | 0 | 0 |
| ONE_UPPER | 1/sqrt(2) | .250000 | .06209956 | .06209956 | .37419913 | 0 | 0 |
| ZERO | 0 | 0 | 0 | 0 | 0 | undefined | undefined |

b=.9967913640449608. For the quarter pair,

\[
(a_+,a_-)_{\rm LQ}
=-{bF_0\over4c}(1-i)(C_g+S_g,\ C_g-S_g).
\tag{14}
\]

The amplitude ratio a_-/a_+=4 sqrt(3)−7≈−.07179677. Its nonzero modulus excludes a pure traveller. The upper-late amplitudes are exchanged. CO has a_+=a_-=−bF0 Cg/(2c); half-late has a_+=+ibF0 Sg/(2c), a_-=−ibF0 Sg/(2c); ONE_UPPER has a_±=−bF0 exp(∓i theta)/(2 sqrt(2)c). ZERO is exactly quiet.

Since integral h²dt=3T/8 and delay does not change it, all five nonzero controls have integral(f_+²+f_-²)dt=3F0²T/4. This is an equal-drive-norm comparison, not equal delivered work.

The half-period control provides a stronger discriminator than final balance. At t=T, the upper pulse is complete, while the lower is halfway through:

\[
\mathcal F_+^T(\omega_1)=-F_0T/4,\qquad
\mathcal F_-^T(\omega_1)=F_0(T/8-iT/(2\pi)).
\]

The completed upper pulse has zero higher moments, so every n≥2 cross term vanishes even though the lower pulse has other modes. Therefore the exact total transient flux is

\[
{\int j(s,T)ds\over F_0^2L/c}
={b^2\sin(2\theta)\over4\pi}>0.
\tag{15}
\]

At 3T/2 its signed sum is zero. CO has zero at every time by proportionality. Thus half-late and CO agree only in balanced residual direction: their residual spatial phases, total storage and causal forcing histories differ.

## 4. Signed source work independently from forcing

Let S_n(t)=beta_n sum_j exp(-ins_j/R)f_j(t). Duhamel gives p_n(t)=integral_0^t S_n(u) cos[omega_n(t-u)]du. The zero mode contributes work L|integral S_0|²/2. For positive n, its signed source work is

\[
W_n=2L\Re\int_0^{t_f}\overline{S_n(t)}
 \int_0^t S_n(u)\cos[\omega_n(t-u)]du\,dt
={L\over2}\left(
 \left|\int S_n e^{i\omega_nu}du\right|^2+
 \left|\int S_n e^{-i\omega_nu}du\right|^2\right).
\tag{16}
\]

To obtain the second equality, reflect the ordered triangle across its diagonal, take the real part and expand the cosine. The two squares are |a_-|² and |a_+|². This independently integrates the work to (8), rather than defining work by the endpoint storage. Absolute modal convergence justifies summing; for the pulse controls (9) annihilates every higher final work contribution.

Equation (16) includes contact interference. In (12), the term b² cos(2theta)cos(alpha)/8 is the final cross contribution to oscillatory storage. It changes with timing even though the squared drive norm is unchanged. No allocation into independent source reservoirs is implied.

For arbitrary signed histories instantaneous source work can be negative. For these six controls every f and b is nonnegative; (4) implies w_sigma≥0 and p≥0. Hence each port's instantaneous work f_j y_j is nonnegative throughout. This differs from SRG-07's opposite-sign control, which is not one of the present shifted controls. A signed work calculation need not produce a negative value to be valid. Source-off storage and integrated flux persist losslessly; no mean is removed and no damping is added.

## 5. Generated exterior responses, causal window and information

The unchanged C6 rule is U=go/(4pi) integral p(s,t-d_X(s)/ce)/d_X(s) ds and V=go/(4pi) integral r(s,t-d_X(s)/ce)tangent(s)/d_X(s) ds. Report Y=(U,B_X^T V). With (4), its causal composition is

\[
Y_X(t)={g_o\over8\pi}\sum_{\sigma=\pm1}\sum_j\int_\Gamma
 { (1,\ \sigma B_X^T\hat t(s))\over d_X(s)}
 \int_0^{\min(t_f,t-d_X(s)/c_e)}
 b_j(s-\sigma c[t-d_X(s)/c_e-u])f_j(u)\,du\,ds,
\tag{17}
\]

where an inner integral with negative endpoint is zero. This expression controls early records; late harmonics are not extended backward.

Use the specified common window [3T/2+Dmax/ce, 3T/2+Dmax/ce+T], Dmax=4+K0+R=5.293162100176501. Since d_X≤Dmax, every delayed time in this window is at least 3T/2, at or after every latest switch-off. At nu=0, ce is formally infinite and the added delay is zero. The phase remains t−3T/2 at every site.

Let Q_X(nu) be the accepted unit-go first-harmonic matrix. Define D_X=S_X(0)+C_X(0)>0 using the retained zero-frequency angular moments; C_X here is a reception moment, not the native C. In units go F0/c,

\[
Y_X(t)=
(D_X\bar p c/F_0,0,0,0)
+\Re\!\left[Q_X(\nu)\,{c\over F_0}
 \begin{pmatrix}a_+\\a_-\end{pmatrix}
 e^{i\omega_1(t-3T/2)}\right].
\tag{18}
\]

All six actual generated records are returned at 84 sites for nu=0,1. DC is retained separately; no SRG-07 common-envelope source matrix is reused.

The exact causal symmetry is stronger than a late phasor collision. Under actual drive exchange, reflection s→L−s gives p_exchange(s,t)=p(L−s,t), r_exchange(s,t)=−r(L−s,t). Every equatorial distance obeys d_X(s)=d_X(L−s). Thus equatorial U is identical for LOWER_LATE_Q and UPPER_LATE_Q at every time and exterior speed. This covers every R ring and H0, including the entire transient. Changing coplanar radius cannot remove it. At mirrored heights the retained local frame relation is Y_-h(exchange)=diag(1,1,−1,1)Y_h(original); the physical modules themselves are not reoriented.

To see what height and vector channels retain, write phi=atan2(height,xi), e_q=cos(phi)u+sin(phi)e_z, e_perp=−sin(phi)u+cos(phi)e_z. Retained moments give

\[
Q_U=(H e^{-i\phi},H e^{i\phi}),\quad
Q_V=(e^{-i\phi}(iS_Xe_q+C_Xe_\perp),
      e^{i\phi}(iS_Xe_q-C_Xe_\perp)),
\tag{19}
\]

followed by the fixed B_X^T on vectors. For the quarter pair let A=a_+ and B=a_- from (14). Its scalar swap contrast is −2iH(A−B)sin(phi), nonzero at every retained off-height site in the two settings. Its DC contrast is zero. Thus a single known-clock off-height scalar site distinguishes these two hypotheses; that does not mean a scalar row inverts two arbitrary complex amplitudes.

The accepted sector proof supplies H≠0 for q>0 and S_X,C_X≠0 at nu=0,1. Full Q has complex rank two at every site. A mirror scalar pair has determinant −2iH²sin(2phi)≠0; each fixed off-height ring also supplies distinct phi. Hence H rings, the mirror pair, H and the unique union identify two complex amplitudes; R scalar stacks have rank one. These are the applicable amplitude-family ranks, not SRG-07's two-real-source-coefficient ranks. The new finite experiment itself is only six fixed hypotheses with common F0. Complete DC adds the retained mean record, not two new freely variable source coefficients.

One unknown common nonzero harmonic factor preserves the ratio a_-/a_+ after a rank-two inverse. Its modulus gives eta_osc=(1−|a_-/a_+|²)/(1+|a_-/a_+|²), including the sign of the stronger direction. Absolute amplitude/work and eta_total need the mean/harmonic relative calibration. If DC and harmonic share one calibrated gain, the complete record can retain that relative account even when the absolute gain is unknown.

At one scalar site, the swapped quarter records have equal harmonic magnitude and equal DC; an unknown clock phase can absorb their difference. A common phase/gain across an independent scalar stack preserves its inverse ratio; independently unknown site clocks can absorb it site by site. Each full site already provides a ratio if all its channels share one factor, even when different sites have different common factors. Independent channel gains/clocks or uncalibrated frames remove that guarantee. No estimator or fitted delay is adopted.

Power-only limitations are exact for these quarter controls. A and B have one common complex phase times two real numbers. Therefore cross terms are unchanged by A↔B, and

\[
|Y_{j,LQ}|^2-|Y_{j,UQ}|^2
=(|A|^2-|B|^2)(|Q_{j,+}|^2-|Q_{j,-}|^2).
\tag{20}
\]

Period mean-square harmonic records have half this value, plus equal DC². Scalar column magnitudes are equal at every height; full column norms are equal because e_q and e_perp are orthogonal. Thus scalar power and total summed power cannot distinguish the exchange anywhere. At nu=0, all moments are real and every separate component power also coincides. At nu=1, separate calibrated directional component powers can differ off-height: their column-square difference is −4 Im(S_X conjugate(C_X))(B_X^T e_q)_j(B_X^T e_perp)_j. The returned finite values distinguish at least one component at every retained off-height site, with margins above the disclosed allowances; this is a fixture result, not an all-position theorem. At equator the component differences vanish exactly. These mean squares are observation statistics, not received physical power.

Numerical data reuse is explicit in [reuse/error record](evidence/reuse_and_error_record.json). Each phasor error is bounded at the stated numerical-allowance level by e_Q||a|| plus 1e-14 output rounding; e_Q includes the original analytic truncation term, sqrt(8)·1e-14 matrix serialization allowance and 1e-45 arithmetic allowance. DC and mean-square errors are propagated separately; differences add allowances and stack errors use root-sum-square. Summary allowance is 1e-11. These are inherited non-interval qualifications, not formally rounded enclosures. Exact parity and rank conclusions use the proofs above. No new reception integrals were performed.

## 6. Native/readout comparison with an explicit symbolic time bridge

This section uses only the printed source definitions and the fixed registration. The complete convention is also isolated in [NATIVE_TIME_CONVENTION.md](NATIVE_TIME_CONVENTION.md).

For a common hold cadence Delta t>0, with zero end gating,

\[
\mathcal F_\pm(\omega)=H_{\Delta t}(\omega)
 \sum_{j=0}^{N_s-1}f_{\pm,j}e^{i\omega j\Delta t},\quad
H_{\Delta t}(\omega)=e^{i\omega\Delta t/2}\Delta t
 \operatorname{sinc}(\omega\Delta t/2),\quad H_{\Delta t}(0)=\Delta t.
\tag{21}
\]

The discrete polynomial repeats under omega Delta t→omega Delta t+2pi m; the hold factor does not generally repeat. Nonzero omega Delta t=2pi m are hold zeros; the polynomial can also cancel. The actual zero-frequency record is Delta t times the sample sum. No cadence is identified with a native iteration, 0.1 readout increment, T/4 or seconds.

For two rows define D_port=f_+,0 f_-,1−f_+,1 f_-,0. Expanding the two polynomials gives

\[
\Im(\mathcal F_+\overline{\mathcal F_-})
=-D_{\rm port}|H_{\Delta t}|^2\sin(\omega\Delta t),\qquad
D_{\rm port}=-2(f_{s,0}f_{a,1}-f_{a,0}f_{s,1}),
\tag{22}
\]

and hence

\[
D_n=4\beta_n^2\sin(2n\theta)D_{\rm port}
 |H_{\Delta t}(\omega_n)|^2\sin(\omega_n\Delta t).
\tag{23}
\]

At odd multiples of pi the hold is nonzero but the two-row temporal cross term vanishes; at nonzero even multiples the hold itself vanishes. For n=1 and nonzero determinant/conversion, imbalance occurs exactly when omega_1 Delta t is not an integer multiple of pi. If Delta t/T is an integer multiple of 1/2, every eigenmode cross term is zero at the terminal time. More general rational cadences can annihilate subsets of modes; tent zeros additionally remove n divisible by 32. No particular cadence is selected here. A nonzero n=1 term does not settle the signed all-mode sum for a held record.

**N0: fixed-clock M obstruction.** The source defines M=z(cos theta_c,sin theta_c,1). At fixed clock/configuration, z is a real scalar depending on the state norm; fixed A preserves one fixed vector direction. Thus the two projected port records are proportional to the same scalar record, including a possible identically zero port. Applying one common hold and gate preserves that property at every time. Equation (7) is then zero at every truncated time, for every mode and total flux. Arbitrary native norm variation supplies no second independently timed fixed-clock M direction.

**N1: change the clock while the core stays fixed.** At Omega=(1,1,1), k=(1,1,1), the radial terms, coupling differences and synchronization phase increments are all zero. This is an algebraic fixed point, with no model call. C=0. Recomputing the same clock yields identical M rows and D_port=0.

For the two specified clocks, put ell=.244, rho=sqrt(3)/(1+sqrt(3)), theta_c=0 and pi/6. Using the sourced staged defaults,

\[
z_0=.618\rho\cos(3\ell),\quad
z_1=.618\rho\sin(3\ell)e^{-.577/10},\quad
M_j=z_j(\cos\theta_{c,j},\sin\theta_{c,j},1).
\tag{24}
\]

No clock function is called. With the retained figure calibration A=a Rz(pi/2−ell), W_r=a z cos(theta_c−ell), W_z=a z. Thus

\[
{D_{\rm port}^{N1}\over(\kappa_{in}a)^2}
=-{4\sqrt3\over7}z_0z_1[\cos\ell-\cos(\pi/6-\ell)]
=-.0006568730238002878.
\tag{25}
\]

The bracket and z0,z1 are positive, so the sign is strict. At symbolic cadences with sin(omega_1 Delta t)>0 the n=1 bias is negative. Its source is the supplied clock policy at unchanged Omega, not spontaneous native circulation. The exp(-.577/10) factor belongs to the readout definition, not damping added to C1.

**N2: exactly one permitted sync-zero successor.** Substituting Omega0=(1,1+i,2), epsilon_core=1/20, g=1/5, k=(1,1,1), phase_strength=0 into the printed polynomial once gives

\[
\Omega_1=(6/5+i/5,\ 23/20+11i/20,\ 13/10+i/5).
\]

The independently applied readout C=Re(Omega) cross Im(Omega) gives

\[
C_0=(-2,0,1),\quad C_1=(-97/200,\ 1/50,\ 43/100).
\tag{26}
\]

No second update is formed. The same A gives W_r/a=cos(ell)C_x+sin(ell)C_y and W_z/a=C_z. Therefore

\[
{W_{r,0}W_{z,1}-W_{z,0}W_{r,1}\over a^2}
=-{3\over8}\cos\ell-{1\over50}\sin\ell,
\quad
{D_{\rm port}^{N2}\over(\kappa_{in}a)^2}
={4\sqrt3\over7}\left({3\over8}\cos\ell+{\sin\ell\over50}\right)
=.36494211036136137>0.
\tag{27}
\]

This is a recurrence-compatible pair with a relevant temporal determinant after the declared common hold. With sin(omega_1 Delta t)>0 its n=1 bias is positive, opposite to N1 under that same conditional cadence sign. It does not prove typical behavior, a multi-step trajectory, nonzero all-mode total flux or a complete exterior signal. The hold generally excites other modes, so the retained n=1 Q data would apply only to an explicitly isolated n=1 component; no complete native-held exterior record is claimed or generated here.

All rational polynomial values above are exact real algebra. Decimal source defaults are taken literally for the algebra; the native checked binary64/complex128 implementation has rounding and finite/nonzero intermediate constraints. No equivalence to executing that implementation is asserted. The sync-zero branch is essential: no extrapolation to nonzero synchronization or deployed configurations is made. Neither C readout changes with the readout clock, and the M and C families have not been blended.

The remaining generating question is precise: specify a source-defined multi-step native/readout policy and its independently justified sample-to-analysis-time interface, then evaluate the resulting full signed modal sum. That work would also need its own scope authorization. The current obstruction, clock-only witness and one-step C compatibility witness do not provide that history. None identifies E with physical native energy or recovers omitted W_a or native J.

## 7. Evidence, static figure and stop

[The named check plan](evidence/CHECK_PLAN.json) was written before scientific evaluations. The standalone [checker](tools/verify_temporal.py) passed **69/69** new assertions on its first run. It uses exact symbolic identities, 70-digit finite temporal integrals at the declared n=0,1,2, independent ordered work integrals for quarter/half controls, one exact successor substitution, and composition of 168 retained Q matrices. The [temporal evidence](evidence/temporal_integrals.json) and [final outcomes](evidence/finite_checks.json) distinguish proof, finite numerical support and inherited evidence. No old suite or reception quadrature was rerun.

The [static figure](figures/temporal_directionality.png) shows the prescribed schedules, generated mean/directional account, and new swapped-input exterior contrast. Its [SVG](figures/temporal_directionality.svg), [plotted values](figures/plotted_data.json) and [editable renderer](tools/render_temporal.py) are included. Schedules are input functions, not simulated trajectories; site index is not time; power statistics are not energy delivery. Geometry is not redrawn or changed.

[Preservation evidence](evidence/preservation.json) records actual HEAD, index, staging and full NUL status before/after, comparing outside exactly this new attempt. Input/consulted-byte identities are bounded to admitted sources. No kernel execution, trajectory, receiver simulation, character-memory work, production modification, commit, push or publication occurred. The checksum manifest and detached ZIP receipt bind the review bundle.

**Stopped for GPT mathematical review and Hilmir's interpretation. No automatic implementation or further experiment follows.**

