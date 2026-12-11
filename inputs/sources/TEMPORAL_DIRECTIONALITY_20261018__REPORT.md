# SRG-SOURCE-TO-EXTERIOR-07 — what one paired pulse generates from rest

**18 October 2026 · Conditional source-to-carrier-to-exterior mathematics · Awaiting GPT and Hilmir review**

The specified pulse generates an exact **static mean plus a standing first harmonic**, not a preferred travelling wave. All higher modes cancel at switch-off because of the chosen one-circuit temporal envelope; they are generally present while it acts. Equal, opposite and single-port controls have equal squared drive norms but different delivered work and final storage. The opposite control returns signed work to the ideal driver near switch-off, while its net delivered work remains positive. Spatially integrated oriented flux is zero throughout this common-envelope experiment.

The exterior result is equally definite. **Opposite driving is scalar-invisible at every equatorial site for the entire causal experiment.** Upper-only and lower-only scalar records therefore coincide there. Height or directional channels resolve the ambiguity: one off-height site's complete DC-plus-harmonic scalar record identifies both real coefficients under known calibration/clock; its harmonic scalar record alone does not. The late full directional record identifies both coefficients at every retained site. These are source-driven results derived from zero preparation, rather than reassigned free-wave outcomes.

C1, C6, the contacts and all full H/R miniatures are unchanged. The [current direction](input/AUTHOR_DIRECTION_20261018.md), [work order](input/SRG_SOURCE_TO_EXTERIOR_07_CODEX_ORDER_20261018.md) and [pulse specification](input/PULSE_CALIBRATION_SPEC.md) select this bounded experiment. Historical instructions are evidence only. [SRG-06 acceptance](input/retained_reviews/SRG_EXTERIOR_OBSERVATION_06_GPT_REVIEW_20261018.md) is retained; its calculations were not rerun.

## 1. The source boundary and the only new selections

Keep \(R=R_\Gamma,\ L=2\pi R,\ c=c_\Gamma\), the offset vertical \(\Gamma_0\), and
\[
\theta_g=\arctan(2/\sqrt3),\quad C_g=\cos\theta_g=\sqrt{3/7},\quad
S_g=\sin\theta_g=2/\sqrt7,\quad
s_\pm=L/2\mp R\theta_g,\quad \epsilon=L/32.
\tag{1}
\]
The tent \(b_\epsilon(s)=\epsilon^{-1}(1-|\operatorname{wrap}_L(s)|/\epsilon)_+\) and its two translated profiles are retained. This width is along Γ, not a tube radius.

For one separately named M or C experiment,
\[
W=Av,\quad A=\lambda_gR_z(\delta_g)\ {\rm fixed},\quad
q_\pm={2W_r\pm\sqrt3W_z\over\sqrt7},\quad f_\pm=\kappa_{in}q_\pm,
\]
\[
f_s={2\kappa_{in}\over\sqrt7}W_r,\qquad
f_a={\sqrt3\kappa_{in}\over\sqrt7}W_z.
\tag{2}
\]
No contact-tangent sign is inserted. \(W_a\) is omitted. The source snapshots define \(C=\Re\Omega\times\Im\Omega\), \(I=\|\Omega\|^2\), and \(M=z(\cos\theta_c,\sin\theta_c,1)\). The staged z uses the supplied clock/configuration: \(\lambda_{vp}\sqrt I/(1+\sqrt I)\cos[3(\theta_c-\theta_{lock})]\exp(-\gamma t_{clock})\). This clock is distinct from analysis time. At fixed clock/configuration M has only its scalar freedom; two calibration coefficients are not two arbitrary native M freedoms. No native orbit is synthesized.

| Arrow | Definition and status |
|---|---|
| Native state and supplied clock → M or C | Retained source definitions; READOUTS.py and Z_MANIFOLD.py read as text only |
| Named readout → W → paired q | Retained conditional virtual registration and normal projections |
| q → f | Retained common conversion \(\kappa_{in}\), source strength rather than power |
| Chosen coefficients → temporal f | **New experiment:** common finite envelope below, no claimed native generating history |
| f → one C1 field | Retained periodic wave law, now with **common zero preparation/prehistory** |
| Field history → C6 → \((U,B^TV)\) | Retained passive off-carrier rule and unchanged centre/frame sampling |

q has its declared data unit Q; \(\kappa_{in}\) has UL/(TQ), and F,f have UL/T. p,r,Y have U; E has U²L. \(g_o\) is dimensionless and both speeds have L/T. No SI identification is introduced. Exact source locations and adopted/derived distinctions are in [SOURCE_ADOPTION_MAP](SOURCE_ADOPTION_MAP.json).

Choose
\[
T=L/c,\quad \omega=c/R=2\pi/T,\quad
h(t)=\sin^2(\pi t/T)\ (0\le t\le T),\quad h(t)=0\ {\rm otherwise},
\]
\[
f_\pm=(F_s\pm F_a)h(t),\qquad p=r=0\quad(t\le0).
\tag{3}
\]
h and h' vanish at both endpoints, so the zero-extended pulse is C1. The four controls have \((F_s,F_a)/F_0=(1,0),(0,1),(1,1)/\sqrt2,(1,-1)/\sqrt2\), named S,A,M+,M−. ZERO is (0,0). All nonzero controls obey
\[
\int_0^T(f_+^2+f_-^2)dt={3T\over4}(F_s^2+F_a^2)={3T\over4}F_0^2.
\tag{4}
\]
This is a squared drive norm, not signed source work.

## 2. Exact causal solution, including all modes during the pulse

Write \(g(s,t)=G(s)h(t)\), where \(G=(F_s+F_a)b_++(F_s-F_a)b_-\). The unchanged periodic C1 law is \(p_t+c r_s=G(s)h(t),\ r_t+c p_s=0\). In the retained convention \(p=\sum_n p_ne^{ik_ns}\), \(k_n=n/R\),
\[
G_n={2(-1)^n\over L}B_n[F_s\cos(n\theta_g)+iF_a\sin(n\theta_g)],
\qquad B_n=\operatorname{sinc}^2(n\pi/32).
\tag{5}
\]
The tent has no hard cutoff. Its separate zeros at nonzero n=32m remain part of this formula.

For \(t\ge0\), let \(v=\min(t,T)\) and define
\[
\mathcal E_m(v)=
\begin{cases}(e^{im\omega v}-1)/(im\omega),&m\ne0,\\v,&m=0,\end{cases}
\quad
J_n(v)=\tfrac12\mathcal E_n(v)-\tfrac14\mathcal E_{n+1}(v)-\tfrac14\mathcal E_{n-1}(v).
\tag{6}
\]
The value at m=0 is the limit, so this includes n=0,±1 without a singular resolvent. With \(Z_n=e^{-in\omega t}J_n(v)\),
\[
p_n=G_n\Re Z_n,\qquad r_n=iG_n\Im Z_n.
\tag{7}
\]
Equivalently, \(p_n\) and \(r_n\) are respectively the half-sum and half-difference of \(G_ne^{\mp in\omega t}J_{\pm n}(v)\). These follow from the two zero-prepared characteristics, satisfy the initial conditions, and retain the full spectrum while h is active. In particular,
\[
p_0(t)={F_s\over L}\left(v-{\sin\omega v\over\omega}\right),\qquad r_0(t)=0.
\tag{8}
\]

For completeness, the direct spatial form is
\[
(p,r)(s,t)={1\over2}\sum_{\sigma=\pm1}(1,\sigma)
 \int_0^{\min(t,T)}G(s-\sigma c(t-u))h(u)\,du.
\tag{9}
\]
Spatial arguments are periodic and the result is zero before t=0. This is the accepted characteristic solution evaluated analytically, not a time-marching solver. The retained H1 well-posedness applies to these finite tent sources and C1 temporal forcing.

The switch-off moments are evaluated for **every integer** n:
\[
I_{\sigma n}=\int_0^T h(u)e^{i\sigma n\omega u}du
={T\over2}\delta_{n0}-{T\over4}(\delta_{n1}+\delta_{n,-1}).
\tag{10}
\]
Proof: expand \(h=(1-\cos\omega u)/2\) into frequencies 0,±1 and integrate each integer exponential over one full period. Nonzero integer frequencies integrate to zero; the zero denominator has limit T. The result is independent of σ. No finite spectral truncation proves or substitutes for (10).

Since \(e^{\pm in\omega T}=1\), at switch-off
\[
p_0=F_s/c,\quad r_n=0\ {\rm for\ all}\ n,\quad
p_1={B_1\over2c}(F_sC_g+iF_aS_g),\quad p_{-1}=\overline{p_1},
\quad p_n=0\ (|n|\ge2).
\tag{11}
\]
Thus cancellation of higher residual modes is a deliberately chosen temporal-calibration property. It is distinct from the spatial profile zeros and geometric parity, and need not survive a changed pulse duration or waveform.

## 3. The uniquely generated continuation: a mean plus standing motion

Let \(\chi=s/R,\ \tau=t-T\) and \(b=B_1=\operatorname{sinc}^2(\pi/32)=0.996791364044961\). For t≥T,
\[
\boxed{\begin{aligned}
p&={F_s\over c}+{b\over c}(F_sC_g\cos\chi-F_aS_g\sin\chi)\cos\omega\tau,\\
r&={b\over c}(F_sC_g\sin\chi+F_aS_g\cos\chi)\sin\omega\tau .
\end{aligned}}
\tag{12}
\]
There is no static r. At t=T, r=0 and \(p_t=0\); \(r_t=-cp_s\), as required by C1. Direct differentiation verifies the subsequent free PDE. The generated positive-time-frequency amplitudes in the SRG-06 convention are
\[
a_+={b\over2c}(F_sC_g-iF_aS_g),\qquad
a_-={b\over2c}(F_sC_g+iF_aS_g).
\tag{13}
\]
Note the distinction between \(p_1(T)\) and \(a_+\): here \(a_-=p_1(T)\). This fixes the sign/order in composing the old Q matrices.

For real coefficients, \(a_-=\overline{a_+}\), so their magnitudes are equal. S produces a mean plus a cosine standing pattern; A produces a mean-free sine standing pattern. M± produce means \(F_0/(\sqrt2c)\) and standing p harmonics \(bF_0/(\sqrt2c)\cos(\chi\pm\theta_g)\cos\omega\tau\). The shift follows from the actual contact phase; it is not an implanted traveller.

A stronger obstruction holds during the pulse as well. Equation (7) has \(p_n=G_n\mathcal C_n,\ r_n=-iG_n\mathcal S_n\), where \(\mathcal C_n,\mathcal S_n\) are the real cosine/sine time integrals. Hence \(\Re(p_n\overline{r_n})=0\), and Parseval gives
\[
\boxed{\int_\Gamma j(s,t)\,ds=c\int_\Gamma pr\,ds=0\quad\text{for every time}.}
\tag{14}
\]
This argument uses the common real envelope, not just switch-off cancellation. Local j can alternate and need not vanish. Its spatial integral has U²L²/T units; it is not power through one section. A nonzero residual has travelling-imbalance ratio zero, despite distinguishable source records. This experiment cannot select a directional bias without a changed excitation/preparation, which is not adopted.

## 4. Signed work, different storage and mixture terms

The one retained account is
\[
E=\tfrac12\int(p^2+r^2)ds,\quad
P_{src}=\dot E=h(t)\int Gp\,ds
=f_+\int b_+p\,ds+f_-\int b_-p\,ds.
\tag{15}
\]
Spatial integration of (12) gives
\[
E_f={L\over c^2}\left[
\underbrace{\tfrac12F_s^2}_{\rm static\ mean}
+\underbrace{{b^2\over4}(C_g^2F_s^2+S_g^2F_a^2)}_{\rm standing\ harmonic}\right].
\tag{16}
\]
The mean/harmonic cross term vanishes by spatial orthogonality. S/A cross terms vanish by reflection parity, not by an assumption of independent reservoirs.

There is also an independent modal work calculation. The on-pulse trace is
\(P_{src}=Lh(t)\sum_n|G_n|^2 A_n(t)\), with \(A_n(t)=\int_0^t h(u)\cos[n\omega(t-u)]du\).
The time-ordered triangle and the symmetric cosine kernel imply
\[
\int_0^T h(t)A_n(t)\,dt
=\tfrac12\int_0^T\!\!\int_0^T h(t)h(u)\cos[n\omega(t-u)]\,du\,dt
=\tfrac12|I_n|^2.
\]
Therefore
\[
W_{src}={L\over2}\sum_n|G_n|^2|I_n|^2=E_f,
\tag{17}
\]
using (10) explicitly. The finite-profile decay and finite-time bounds justify the sums/integrals. This does not merely infer work by citing conservation.

| Control | Mean storage | Harmonic storage | Final storage = integrated signed work |
|---|---:|---:|---:|
| S | .5000000000 | .1064563954 | **.6064563954** |
| A | 0 | .1419418605 | **.1419418605** |
| M+ | .2500000000 | .1241991279 | **.3741991279** |
| M− | .2500000000 | .1241991279 | **.3741991279** |
| ZERO | 0 | 0 | 0 |

Every entry uses the same \(F_0^2L/c^2\) unit. The equal coefficient norms in (4) do not give equal work. A leaves more harmonic storage than S, but much less total storage because S also leaves its mean.

Writing \(\alpha_S=\tfrac12+3b^2/28,\ \alpha_A=b^2/7\), the global S/A work form is diagonal. In the actual port amplitudes \(F_\pm=F_s\pm F_a\), however,
\[
E_f={L\over4c^2}\left[(\alpha_S+\alpha_A)(F_+^2+F_-^2)
+2(\alpha_S-\alpha_A)F_+F_-\right].
\tag{18}
\]
The port cross term is real and nonzero. M± have equal energy by their exact S/A superpositions, not an independent-port energy rule.

Instantaneous source work is signed. At switch-off the trace, before multiplication by h(T)=0, is
\[
\int Gp(T)\,ds={2\over c}
 [F_s^2-b^2(C_g^2F_s^2+S_g^2F_a^2)].
\tag{19}
\]
For A this is \(-1.13553488392527\,F_0^2/c<0\). By continuity and h>0 immediately before T, **A has negative instantaneous work on a final interval**. The ideal driver receives stored quantity back; its total work (17) stays positive. S and the positive single-port controls have G≥0 and p≥0 by (9), so their instantaneous work is nonnegative. Source-off leaves a lossless residual, not an attracting or vanishing state.

## 5. Late reception from the same solution, using accepted data

The original H/R centres and full frames remain fixed: 96 labels, 84 distinct sites, with R2:kk=H0:kk. The H×R construction is still parameterized. The exact maximum whole-circle distance is
\[
D_{\max}=4+K_0+R=5.29316210017650,
\]
attained at R3:06 on the opposite radial side. In the required common window
\[
\mathcal I_{late}=[T+D_{\max}/c_e,\ T+D_{\max}/c_e+T],
\tag{20}
\]
every retarded argument is ≥T. For the no-exterior-delay limit the extra offset is zero; for \(c_e=c\), it is \(D_{\max}/c\). The phase reference remains t−T for all observers. Equation (12) is not extended backwards through onset.

C6 remains \(U=g_o(4\pi)^{-1}\int p(s,t-d_X(s)/c_e)d_X(s)^{-1}ds\) and \(V=g_o(4\pi)^{-1}\int r(s,t-d_X(s)/c_e)\hat t(s)d_X(s)^{-1}ds\), with \(Y=(U,B_X^TV)\). Its assumed weight, tangent encoding, delays and nonloading character are unchanged.

Let Q_X denote SRG-06's stored unit-\(g_o\) first-harmonic matrix at ν=0 or 1, and let \(\mathbf f=(\alpha_s,\alpha_a)^T=(F_s,F_a)^T/F_0\). The new source-to-mode matrix and complete normalized response are
\[
N={b\over2}\begin{pmatrix}C_g&-iS_g\\ C_g&iS_g\end{pmatrix},\quad
K_X=Q_XN,\quad D_X=S_X(0)+C_{{moment},X}(0),
\]
\[
\boxed{{Y_X(t)\over g_oF_0/c}=
\begin{pmatrix}D_X&0\\0&0\\0&0\\0&0\end{pmatrix}\mathbf f
+\Re\{K_X\mathbf f\,e^{i\omega(t-T)}\}.}
\tag{21}
\]
D is positive and equals \((4\pi)^{-1}\int_\Gamma d_X^{-1}ds\). Its two moments are the accepted zero-delay integral moments, not source S or native C. There is no static vector term because the generated r mean is zero.

All 84 Q matrices at both settings and their high-precision H/S/C strings are reused. **No new reception quadrature or old suite was run.** The full earlier free-wave inverse had two complex amplitudes; the present source map has only **two real coefficients**.

An independent reduction makes the new source signatures explicit. At a site write
\(\phi=\operatorname{atan2}(X_z,X_y-B_{0y})\),
\(e_q=\cos\phi\,u_0+\sin\phi\,e_z\),
\(e_\perp=-\sin\phi\,u_0+\cos\phi\,e_z\). With accepted moments H,S_m,C_m,
\[
{\widehat U\over g_oF_0/c}
=bH(C_g \alpha_s\cos\phi-S_g \alpha_a\sin\phi),
\]
\[
{\widehat V\over g_oF_0/c}
=ib\{S_m e_q(C_g \alpha_s\cos\phi-S_g \alpha_a\sin\phi)
-C_m e_\perp(C_g \alpha_s\sin\phi+S_g \alpha_a\cos\phi)\}.
\tag{22}
\]
The \(\alpha_s,\alpha_a\) are normalized constant coefficients. Reconstruction from stored moments agrees with QN at the four predeclared sites to at most \(1.388\times10^{-17}\) per entry. This is a new sign/order/DC check, not a repeat integration.

## 6. Which input distinctions survive?

The parity result applies to the **causal pulse**, not just to its residual. Reflection \(\mathcal R:s\mapsto L-s\) swaps b+ and b−. The unique zero-prepared response has
\[
p_S\ {\rm even},\ r_S\ {\rm odd};\qquad
p_A\ {\rm odd},\ r_A\ {\rm even}.
\tag{23}
\]
At any equatorial site, \(d(s)=d(L-s)\), so reflected points are read at the same retarded time. Their p_A contributions cancel exactly in C6. Thus **U_A=0 and U_{M+}=U_{M-}=U_S/\sqrt2 for the entire history**, at all exterior speeds. Changing coplanar radius cannot remove this null.

The tangent's u component is odd and its vertical component even. Consequently equatorial vector S lies along u and vector A along \(e_z\); in the retained frames A occupies local component 2. In the late window,
\[
\widehat V_A/(g_oF_0/c)=-ibS_gC_m\,e_z\ne0
\tag{24}
\]
at every equatorial site for ν=0,1. Nonvanishing follows from the accepted finite-delay sector proof, not a tiny computed residual. This gives a concrete positive distinction even though the source has no net circulation.

At off-height sites, (22)'s scalar harmonic is H times one real source combination. It has real rank one, despite being a complex phasor. Retaining DC changes the single-site result: DC determines \(F_s\), and the harmonic then determines \(F_a\) since \(\sin\phi\ne0\). Its real determinant after removal of the known common harmonic phase is proportional to \(-D_XbS_g\sin\phi\ne0\).

For the H+1:00/H−1:00 mirror pair, harmonic rows are proportional to
\((C_g\cos\phi,\mp S_g\sin\phi)\); both factors are nonzero. Each off-height ring also contains distinct projection angles (fixed indices 00 and 03), so harmonic scalar rank is two. Source reflection gives
\[
Y_{-h}(F_s,F_a)=\operatorname{diag}(1,1,-1,1)\,Y_h(F_s,-F_a).
\tag{25}
\]
This concerns matched centres/frames and reception, not a newly mirrored folded shell.

For full harmonic reception, N has nonzero determinant and the accepted Q has complex rank two at ν=0,1. Their restriction to real source coefficients is injective at every site. DC is useful but not required for that full-channel rank.

| Observation set | Scalar harmonic rank | Scalar DC + harmonic rank | Full harmonic / complete rank |
|---|---:|---:|---:|
| One equatorial site | 1 | 1 | 2 / 2 |
| One off-height site | 1 | **2** | 2 / 2 |
| Declared H±1:00 mirror pair | 2 | 2 | 2 / 2 |
| Each H±1, H±2 ring | 2 | 2 | 2 / 2 |
| H0, R1, R2 or R3 ring; R stack | 1 | 1 | 2 / 2 |
| H stack; deduplicated union | 2 | 2 | 2 / 2 |

All ranks refer to the two real coefficients with known common clock/gain, at both requested settings. Every full record distinguishes S,A,M±,ZERO. Complete off-height scalar records and H stacks do too; equatorial scalar records conflate A with ZERO and M+ with M−.

Some representative numerical sensitivities are below. They use unweighted Euclidean concatenation of DC, Re harmonic and Im harmonic coefficients, **not time RMS or power**. No per-site rescaling is used.

| Stack | Scalar complete \(\sigma_{\min}\), ν=0 / 1 | Full harmonic \(\sigma_{\min}\), ν=0 / 1 |
|---|---:|---:|
| H±2 ring, each | .00634097 / .03073120 | .10017669 / .10054703 |
| H±1 ring, each | .00353577 / .01649465 | .10322071 / .10087758 |
| H0 = R2 | **0 / 0** | .10430444 / .10082966 |
| R1 | **0 / 0** | .16403093 / .16088024 |
| R3 | **0 / 0** | .07711522 / .07428399 |
| Mirror H±1:00 | .00268074 / .01023269 | .05549440 / .04483937 |
| H | .01027058 / .04942127 | .22860363 / .22678517 |
| R | **0 / 0** | .20912274 / .20388032 |
| Deduplicated union | .01027058 / .04942127 | .29174051 / .28780562 |

Upper/lower ring values match by (25). Exact nulls are reported as zero, not as numerical rank from machine residue. Added coplanar radii strengthen some measured combinations but contribute no scalar A column. The matched H levels already supply the scalar source distinction; the union adds records, not source dimensions. No all-radius monotonicity or optimized geometry is asserted.

## 7. Calibration, error limits and what is still inaccessible

An unknown common positive gain removes absolute F scale, absolute work/storage calibration and their physical units, while source ratios remain available wherever the appropriate map is injective. A common timing shift multiplies harmonic records by \(e^{i\varphi}\) but leaves DC unchanged. These effects must not be conflated.

A full single-site harmonic map has complex rank two: a left inverse returns \(e^{i\varphi}(F_s,F_a)\) up to common gain. The ratio remains identifiable. With known gain but unknown phase, a simultaneous sign/π-shift ambiguity remains; nonzero DC can fix the \(F_s\) sign, while a pure A state retains the sign/phase ambiguity. The H scalar harmonic stack and declared mirror pair have the corresponding complex-column independence.

By contrast, a **single off-height scalar** complete record needs its stated phase calibration for unique two-coefficient recovery. With DC fixing \(F_s\) but an unknown harmonic timing origin, the sign of its one harmonic combination can be ambiguous. It is not a general unknown-clock two-input detector.

Independent site gains/clocks change the inverse problem. Arbitrary independent scalar phasor factors can absorb the intersite signature used in the H harmonic proof. If each site's DC/AC relative calibration and clock are retained, ratios can still preserve additional information; that is a stronger specification than arbitrary unknown factors. Full within-site harmonic ratios survive a factor common to all local channels, but not arbitrary channel gains, clocks or unknown frames. No calibration estimator or new snapshot/power inversion was introduced.

Error propagation follows the actual source map. \(\|N\|_2=0.532807395764471\). If the accepted Q error is \(\delta Q_X\),
\[
\|\delta K_X\|_F\le\|\delta Q_X\|_F\|N\|_2
+\text{source-map/output rounding allowance}.
\tag{26}
\]
DC error is the sum of the two retained moment errors plus serialization allowance. The maximum complete per-site allowance used is \(2.700\times10^{-14}\); stacked allowances add in quadrature, followed by the separately disclosed \(10^{-11}\) numerical matrix-summary allowance. The prior arithmetic is not interval arithmetic; 50 printed digits are not a directed-rounded enclosure. Exact ranks above rest on parity and the accepted rank theorem with the new source map. Finite values are qualified numerical evidence. Details are in [reuse/error record](evidence/reuse_and_error_record.json).

The six authorized points were evaluated for S and A by piecewise analytic integration of (9), independently checked by segmented 70-digit quadrature. During-pulse comparisons also use one fixed N=2048 Fourier sum, solely at those three points, with a proved uniform omitted-tail bound \(3\cdot32^2/(\pi^3N^2)\) plus a \(10^{-11}\) arithmetic allowance. After-pulse points compare directly with (12). No sampled evolution or old reception integral was generated. [Characteristic evidence](evidence/characteristic_checks.json) records every value, segment method and error. The exact all-mode proof remains (10), not the finite sum.

A successful inverse of two calibration coefficients does not recover \(W_a\), missing native cubic J, arbitrary independent initial fields or an arbitrary six-real-dimensional trajectory. Pointwise source representability is also different from realization by a native orbit. All of those limitations survive adding observers.

## 8. Early causal boundary, static figure and handoff

Before (20), C6 must use the full causal history (7)/(9), including on-pulse higher modes. Substitution gives the exact source-to-exterior history:
\[
Y_X(t)={g_o\over8\pi}\sum_{\sigma=\pm1}\int_\Gamma {ds\over d_X(s)}
\begin{pmatrix}1\\ \sigma B_X^T\hat t(s)\end{pmatrix}
\int_0^{\min(T,t-d_X(s)/c_e)}
G(s-\sigma c[t-d_X(s)/c_e-u])h(u)\,du .
\]
The inner integral is zero when its upper limit is negative. This is the pulse-specialized retained characteristic composition, not a transient computation. The first possible source-support arrival is
\[
\inf_{u\in\operatorname{supp}b_\alpha,\ s\in\Gamma,\ \sigma=\pm1}
\left[D_\sigma(u,s)/c+d_X(s)/c_e\right],
\tag{27}
\]
with later windings adding L/c. For \(c_e=c\), the triangle inequality reduces this infimum to
\(\inf_{u\in\operatorname{supp}b_\alpha}d_X(u)/c\).
It is distance to the finite support, not to the contact centre. In the formal no-exterior-delay limit, the support infimum is zero; that limit is a comparison convention.

The smooth pulse starts at zero and the tent vanishes at support edges. Support arrival need not give a nonzero value at equality, and projection or characteristic cancellation can delay or suppress components. The equatorial scalar A channel has no onset at all by (23). The late residual is not a prehistory substitute.

C6 remains nonloading, so removing or duplicating observers changes records only. Neither a readout norm nor its sum is radiated power or a debit from E. The native reciprocal energy debit, ambient physical energy account and receiving-load equations are absent; this experiment adds none. It preserves the scientific kernel, Historical comparison and production application.

The [static diagram](figures/source_to_exterior.png) displays the prescribed pulse, derived storage decomposition, full unchanged modules and newly composed S/A source signatures with a common normalization. DC and harmonic channels, the late window and t−T phase origin are explicit. Where the arrays are drawn, the 84-site deduplicated union is the union of the accepted H and R controls, **not H×R**. Source-response phasors are not simulated trajectories or energy-flow arrows.

**77/77 final new checks pass.** A development symbolic check initially failed to simplify equivalent trig/exponential expressions; rewriting both sides in one basis resolved it without changing the mathematics or data. That failed record is retained. The final standalone checker is unchanged after its successful run. No prior 52/70/66/126/80 suite was executed or added to this count.

The complete [response data](SOURCE_RESPONSE_DATA.json), [experiment specification](EXPERIMENT_SPEC.json), [check plan](evidence/CHECK_PLAN.json), [outcomes](evidence/finite_checks.json), and [preservation record](evidence/preservation.json) accompany the manifested bundle. Preservation covers admitted bytes, the consulted SRG-06 originals, actual HEAD/index/staging and full NUL status outside this fresh attempt; it is not a blanket filesystem or remote audit.

**Stop for GPT mathematical review and Hilmir's interpretation.** No new laws, feedback, trajectory, production edit, commit, push or publication follows.

