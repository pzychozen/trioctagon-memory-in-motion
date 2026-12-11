# SRG-SPATIAL-RESPONSE-04 — what multiple rings can test

**18 October 2026 · Conditional mathematics for GPT and Hilmir review.**

The supplied delay interface makes position matter through **arrival times and relative phases**, even though every path has unit gain. A matched-radius height control has its shortest nearest-contact delay at the contact height, not at the highest level. An aligned equatorial probe has an exactly delayed tangential component and an interfering vertical component. Additional rings can therefore test a delay model; they do not manufacture missing native readout information. The interface is mathematically consistent as a signal comparator, but it does not enforce the six readouts as field boundary values or define native energy flow.

The author's proposal and the chosen test model are distinct: [author's words](input/AUTHOR_MULTIRING_PROPOSAL_20261018.md), [invoked work order](input/SRG_SPATIAL_RESPONSE_04_CODEX_ORDER_20261018.md), [scope readback](AUTHOR_SCOPE_READBACK.json). The accepted SRG-03 investigation is retained, not repeated. No recursive receiver or character-memory system is investigated here.

## Retained native/source results

The width-one shell S, centre \(O=(0,\sqrt3/6,0)\), three paired regions, finite measurement triangles and conditional local circles are unchanged. In centred coordinates, put

\[
u_j=R_z(2\pi j/3)(0,1,0),\quad
P_j^\sigma-O=a u_j+\sigma a e_z,\quad
n_j^\sigma={2u_j+\sigma\sqrt3e_z\over\sqrt7},\qquad j=0,1,2,
\]
\[
a={K_0\over1+\sqrt3/2},\quad K_0={\sqrt3\over12}+{\sqrt6\over4},\quad
R_\Gamma={\sqrt7a\over2},\quad
\Gamma_j(\chi)=O+K_0u_j+R_\Gamma(\cos\chi\,u_j+\sin\chi\,e_z).
\tag{1}
\]

Here \(a=0.4055196684\ldots\). The outer placement rings and the local circles remain different objects; neither receives a finite tube thickness or joining surface.

For \(\Omega=x+iy\), the retained native distinctions are \(I=\|\Omega\|^2\), \(C=x\times y\), staged \(z=b\sqrt I/(1+\sqrt I)\), \(M=z(\cos\theta,\sin\theta,1)\), and \(T=\alpha M+\beta C\). The supplied clock/configuration determines b and θ; these are not probe positions or an analysis-time evolution law. Use **M and C separately** below. With one fixed global calibration \(A=\lambda_gR_z(\delta)\), \(W_v=Av\) is the accepted virtual polar measurement vector, not a certified ambient field. T is the same fixed linear blend of the two resulting records.

For any L complete twelve-probe rings, the **uniform null comparator** has

\[
y_{mk}=B_{mk}^TW,\qquad H^TH=12L I_3,\qquad\operatorname{rank}H=3.
\tag{2}
\]

Heights, radii and miniature scales do not enter (2); only chosen frames do. Its known-calibration instantaneous native information remains (I,C): generic rank four on \(C\ne0,I>2\|C\|\), with nonzero staged b, and the previously accepted exceptional strata. Geometry alone does not recover cubic J. These are retained SRG-03 results, not new claims of full-trajectory observability.

## New conditional delay interface

The work order supplies this model for analysis. For each of the six contacts a, define

\[
q_a^v(t)=n_a^TW_v(t),\qquad
G=\sum_a n_an_a^T=\operatorname{diag}(12/7,12/7,18/7),
\]
\[
d_a(X)=\|X-P_a\|,\quad \tau_a(X)=d_a(X)/c_*,\quad c_*>0,
\]
\[
F_v(X,t)=G^{-1}\sum_a n_aq_a^v(t-\tau_a(X)),\qquad
Y_{mk}^v(t)=B_{mk}^TF_v(c_{mk},t).
\tag{3}
\]

Analysis time t is distinct from native iteration and the supplied readout clock. No continuous interpolation of a native record is assumed. Constant, formal harmonic and explicitly prescribed onset signals are calibration inputs, not native or receiver trajectories. \(c_*\) remains symbolic, in shell widths per analysis-time unit. No physical speed, spreading loss, blocking, refraction, material path or feedback is inferred.

The full-module placement is

\[
\phi_{mk}=\phi_{m0}+2\pi k/12,\quad
c_{mk}=O+R_me_r(\phi_{mk})+h_me_z,
\]
\[
B_{mk}=[e_r,e_z,-e_\phi],\qquad
X_{mk}(p)=c_{mk}+s_mB_{mk}(p-O),\qquad R_m,s_m>0.
\tag{4}
\]

**H** has heights \(+h_2,+h_1,0,-h_1,-h_2\), \(0<h_1<h_2\), with named radii/scales/offsets. **R** has \(R_1<R_2<R_3\) at a common height, with matched scales and frames for the control. **H × R** remains the symbolic family \((R_{\ell r},h_\ell,s_{\ell r},\phi_{\ell r,0})\); no combined copies are evaluated or rendered.

The single dimensionless drawing fixture isolates the two changes: H uses R=3, heights \(2a,a,0,-a,-2a\); R uses radii 2,3,4 and h=0. Both use s=1/4 and \(\phi_0=\pi/2\). These are controlled examples, not the author's uniquely specified dimensions. “Shorter” does not establish a tube size or travel time.

**Complete-shell clearance.** Use the retained enclosing-ball radius \(B_S=\sqrt{13/12-\sqrt2/2}\) and \(\rho_m=s_mB_S\). Sufficient, orientation-independent conditions are

\[
2R_m\sin(\pi/12)>2\rho_m,
\quad\sqrt{(R_m-R_n)^2+(h_m-h_n)^2}>\rho_m+\rho_n,
\]
\[
\sqrt{R_m^2+h_m^2}>B_S+\rho_m,
\quad\sqrt{R_m^2+h_m^2}>K_0+R_\Gamma+\rho_m.
\tag{5}
\]

They cover all polygon interiors through the retained convexity bound, not just centres, and separate the probes from every unchanged local circle. All eight fixture inequalities have positive margins; the smallest is the H inter-ring margin \(a-B_S/2=0.098833\ldots\). No prior global clearance study is rerun.

An orientation qualification matters: equal upper/lower radius, scale and angular offsets reflect the **centres and enclosing balls**. With the same B prescribed in (4), the folded modules themselves are not literal horizontal reflections. World reflection requires local \(\operatorname{diag}(1,-1,1)\), which does not preserve this shell: its centred seam vertex at local y=\(\sqrt3/3\) would move below the shell's minimum y=\(-\sqrt3/6\). Thus the diagram claims matched centres/frames, not an unprovided mirror-orientation rule. The measurement parity derived below is valid for the stated frames. A future literal reflected-object layout needs its orientation choice stated explicitly.

## Consequences of that interface

### Baseline, covariance and the contact limitation

For constant W, or when all delays vanish, (3) reduces exactly to F=W because \(G^{-1}\sum n_an_a^T=I\). All the uniform SRG-03 records are recovered. Position dependence arises solely from the newly introduced delay arguments; constant inputs cannot test radius, height or speed through this law.

Under a passive orthogonal coordinate change U and a common translation, transform positions, \(A\mapsto UA\), \(n\mapsto Un\), \(B\mapsto UB\), and \(G\mapsto UGU^T\). Distances are unchanged, F becomes UF and Y is unchanged. This includes reflected viewing coordinates; keeping G artificially diagonal after a general rotation would be an error. Passive covariance does not mean that a native channel permutation or an active reflection of fixed-source observations has no effect.

The q values are **not enforced field boundary values**. For a prescribed step \(W(t)=w_0\mathbf1_{t\ge0}\) with zero prehistory, inspect \(X=P_a\) just after onset, before any other contact's delay has elapsed. Only its own input has arrived, so

\[
n_a^TF(P_a,0^+)=(n_a^TG^{-1}n_a)(n_a^Tw_0)=\tfrac12 q_a(0^+).
\tag{6}
\]

This exact counterexample rules out a Dirichlet-boundary interpretation. It does not make the declared signal reconstruction inconsistent. Its straight-line distances also do not establish paths along Γ or transmission through material panels.

Evaluation on a local circle is permitted as \(F(\Gamma_j(\chi),t)\), with tangent projection \((-\sin\chi\,u_j+\cos\chi\,e_z)^TF\). At its contacts the tangents remain \(-n_j^+\) and \(+n_j^-\). Those projections involve delayed reconstructed F, so they need not equal the original instantaneous \(-q_j^+\) or \(+q_j^-\). χ remains a spatial parameter, not time or circulation.

### Transfer, common delay and a controlled expansion

For the formal calibration \(W(t)=\Re(\hat w e^{i\omega t})\), substitution into each delayed argument gives

\[
K(X,\omega)=G^{-1}\sum_a n_an_a^T e^{-i\omega\tau_a(X)},\qquad
\hat Y_{mk}=B_{mk}^TK(c_{mk},\omega)\hat w,\qquad K(X,0)=I.
\tag{7}
\]

Let \(V\) have rows \(n_a^TG^{-1/2}\). Then \(V^*V=I\) and

\[
G^{1/2}KG^{-1/2}=V^*\operatorname{diag}(e^{-i\omega\tau_a})V.
\tag{8}
\]

Thus \(\|K\|_G\le1\), where \(\|L\|_G=\|G^{1/2}LG^{-1/2}\|_2\). This is a weighted signal-norm bound from reconstruction; it is not a native-energy or physical-dissipation theorem. Unit-gain channels can still interfere destructively in F.

Choose a reference delay \(\tau_0\), put \(\delta_a=\tau_a-\tau_0\), \(D_\delta=G^{-1}\sum n_an_a^T\delta_a\), and \(\Delta=\max_a|\delta_a|\). Taylor's scalar remainder and (8) give the controlled expansion

\[
K=e^{-i\omega\tau_0}\big[I-i\omega D_\delta+E_2\big],\qquad
\|E_2\|_G\le\tfrac12\omega^2\Delta^2.
\tag{9}
\]

Taking \(\tau_0=(\tau_{\max}+\tau_{\min})/2\) minimizes Δ to half the delay spread. The differential-delay approximation is useful for \(|\omega|\Delta\ll1\), even when the common phase \(\omega\tau_0\) is large. With \(\tau_0=0\), (9) is the ordinary small-frequency expansion \(I-i\omega D_1+O(\omega^2\tau_{\max}^2)\). \(GD_\delta\) is real symmetric. If every delay equals \(\tau_0\), K is exactly a common time shift, with no mixing or additional source information. Also \(s_{\min,G}(K)\ge1-|\omega|\Delta\); this provides a sufficient low-frequency invertibility condition, not an all-frequency guarantee.

### Height, reflection and arrival

For a site \(X-O=Re_r(\phi)+he_z\), \(\gamma_j=\pi/2+2\pi j/3\), every contact distance is explicitly

\[
d_{j\sigma}^2=R^2+a^2-2aR\cos(\phi-\gamma_j)+(h-\sigma a)^2.
\tag{10}
\]

The JSON records all six distances at every declared probe. Away from a zero-distance cusp,

\[
\partial_h d_{j\sigma}={h-\sigma a\over d_{j\sigma}},\qquad
\partial_R d_{j\sigma}={R-a\cos(\phi-\gamma_j)\over d_{j\sigma}}.
\tag{11}
\]

Moving from h=0 toward h=a shortens upper-contact distances and lengthens lower-contact distances. Above h=a, both increase. The same comparison with a changing R cannot be attributed to height alone. Increasing R increases all six distances when \(R>a\), including all our fixtures. Without that condition, approaching a contact horizontally can shorten its distance; no universal radius-ordering claim is made. Module size has no effect on centre-sampled delays in this comparator.

Let \(S=\operatorname{diag}(1,1,-1)\). Contact exchange gives

\[
K(R,\phi,-h)=S K(R,\phi,h)S.
\tag{12}
\]

For a source of definite parity \(S\hat w=p\hat w\), p=+1 for a horizontal vector and −1 for a vertical vector, matched same-frame records satisfy
\(\hat Y_-=p\operatorname{diag}(1,-1,1)\hat Y_+\).
In common world coordinates this is \(\hat F_-=pS\hat F_+\). An arbitrary source must be split into its two parity parts; upper and lower outputs are not generally identical. At h=0, K has no horizontal/vertical off-block mixing. Likewise the threefold contact rotation Q about O obeys \(K(O+Q(X-O))=QK(X)Q^T\); k→k+4 repeats records for a vertical input, while a general fixed vector transforms by the corresponding source rotation rather than producing identical values.

For simultaneous causal onset at the contacts with zero prehistory, the geometrically earliest **possible** delay is

\[
\tau_{\min}={1\over c_*}\sqrt{R^2+a^2-2aR\max_j\cos(\phi-\gamma_j)+(|h|-a)^2}.
\tag{13}
\]

It is attainable for a nonzero input with a nonzero detected earliest contribution, not guaranteed for every source/component. For the step control, a tied arrival group contributes \(G^{-1}\sum_{a\in\mathcal A}n_an_a^Tw_0\). Its complete vector is zero exactly when all that group's q values vanish, by positive semidefiniteness; an individual observed component can cancel even when the vector is nonzero. Later arrivals and harmonic interference can cancel further. An eternal harmonic has phases but no first arrival without an imposed onset convention.

At the aligned site \(\phi=\gamma_0\), (13) becomes \(c_*\tau_{\min}=\sqrt{(R-a)^2+(|h|-a)^2}\). With R=3, the H levels ±a have distance **2.594480**, while 0 and ±2a have distance **2.625981**. The higher outer levels therefore lose the earlier-arrival advantage. This is a height-only comparison under the declared onset convention.

### Radius, a pure-delay component and interference

An especially discriminating R control is h=0, \(\phi=\gamma_0\). The aligned upper/lower contacts have distance

\[
d_0=\sqrt{(R-a)^2+a^2},\qquad
d_1=\sqrt{R^2+aR+2a^2}
\tag{14}
\]

for each of the other four contacts. Put \(e_i=e^{-i\omega d_i/c_*}\). In the common orthonormal basis \((u_0,v_0=e_z\times u_0,e_z)\),

\[
K=\operatorname{diag}\big((2e_0+e_1)/3,\ e_1,\ (e_0+2e_1)/3\big).
\tag{15}
\]

The tangential input is a **pure delayed copy with unit gain**. Its nearest pair has zero q, so its first response is at \(d_1/c_*\), not the geometrically earlier \(d_0/c_*\). Its delay increases strictly with R because \(d_1'=(R+a/2)/d_1>0\). It supplies a clean radius/timing comparison without an assumed spreading law.

The vertical gain instead has

\[
|K_{zz}|^2={5+4\cos[\omega(d_1-d_0)/c_*]\over9}.
\tag{16}
\]

Neither component is compelled to weaken with distance. The vertical amplitude changes through relative phase and remains between 1/3 and 1. The radial gain has the same magnitude, and the tangential gain has magnitude one. Thus this **aligned equatorial site is invertible at every real frequency**, with minimum singular value at least 1/3. Each R ring includes such a site, so its calibrated full-frame transfer stack has rank exactly three for every frequency, not three new source degrees of freedom per ring.

| R | \(d_0\) | \(d_1\) | \(|K_{zz}|^2\), formal \(\omega a/c_*=\pi/2\) |
|---|---:|---:|---:|
| 2 | 1.645240 | 2.267142 | 0.225148 |
| 3 | 2.625981 | 3.247376 | 0.225732 |
| 4 | 3.617283 | 4.236859 | 0.227840 |

These eight geometry rows and three fixed-frequency gain values are named algebraic fixtures, not a sweep or simulation. The slight increase in vertical gain here is interference, not energy gain from distance.

All-frequency invertibility does **not** hold at every possible observation point. An off-ring axial control has \(d_\pm=\sqrt{a^2+(h\mp a)^2}\) and

\[
K_{axis}=e^{-i\omega(\tau_++\tau_-)/2}\cos\big[\omega(\tau_+-\tau_-)/2\big]I.
\tag{17}
\]

At h=0 it is a common shift; at nonzero h it vanishes at odd-π differential phase. This R=0 diagnostic is **not** one of the admissible observer rings. It demonstrates that unit-gain paths do not preclude a reconstruction blind frequency. No all-frequency full-rank theorem is asserted for the whole H family.

### Information and model identification are different questions

At any fixed frequency, the complete stack for one source v factors through the same \(\hat w_v\in\mathbb C^3\), so its complex rank is at most three. M and C remain separate, source-constrained readouts; T is redundant. Extra sites can overdetermine a proposed transfer law, reduce ambiguity at blind points or compare arrival times, without adding native dimensions.

A simultaneous delayed measurement samples a **history**, so SRG-03's instantaneous rank-four theorem cannot simply be applied to full-trajectory observability. If two prescribed native/readout records have equal I,C at every required retarded time and the same supplied clock, all this interface's outputs agree. Pointwise common-phase changes preserve those data while generally changing J. Whether both records can be native trajectories is a separate dynamical question that this task does not test. The interface by itself supplies neither missing J nor a theorem about observability under the native recurrence.

Unknown speed/calibration is a separate inverse problem. For a known nonzero tangential harmonic at aligned equatorial sites, the ratio is

\[
{\hat Y_2\over\hat Y_1}=e^{-i\omega(d_1(R_2)-d_1(R_1))/c_*}.
\tag{18}
\]

A common input phase cancels, but one frequency admits reciprocal-speed aliases separated by \(2\pi/[\omega\Delta d]\). Unknown per-site clock offsets can mimic delay; unknown channel/frame calibration can confound component isolation. If absolute length scale is unknown, it is length divided by speed that is measured. Constant signals contain no speed information. A third radius or more frequencies may constrain aliases, but no uniqueness or fitted \(c_*\) is claimed without a frequency/time reference, nuisance-parameter model and an admissible speed interval or phase-unwrapping condition. Here A is fixed and known for reconstruction claims; no parameters are fitted.

### Transport realization and model-defined storage

An individual real delay channel admits the explicitly adopted one-way transport realization

\[
u_t+c_*u_s=0,\quad 0<s<d,\quad u(0,t)=q(t),\qquad
u(s,t)=q(t-s/c_*).
\tag{19}
\]

For smooth q this satisfies the PDE directly. The pure-delay formula from the start requires compatible prehistory \(u(s,0)=q(-s/c_*)\). With arbitrary initial data \(u_0\), the early characteristic segment is instead \(u_0(s-c_*t)\), and the output becomes the boundary-driven delayed signal only after \(t\ge d/c_*\). Step inputs are interpreted by characteristics with zero prehistory; no numerical time integration was performed. For d=0 the interval collapses to the immediate identity channel.

For the model-defined quadratic storage,

\[
E(t)=\tfrac12\int_0^d u(s,t)^2ds
={c_*\over2}\int_{t-d/c_*}^{t}q(r)^2dr,
\]
\[
\boxed{\dot E={c_*\over2}\,[u(0,t)^2-u(d,t)^2]
={c_*\over2}\,[q(t)^2-q(t-d/c_*)^2].}
\tag{20}
\]

The two terms are the incoming and outgoing boundary rates of this chosen storage. For a sustained real harmonic channel at nonzero frequency, the mean stored quantity is \(d|\hat q|^2/4\), and the equal mean boundary rates are \(c_*|\hat q|^2/4\). For constant real input q0, the stored quantity is instead \(dq_0^2/2\), with equal boundary rates \(c_*q_0^2/2\). A longer delay stores more of this mathematical quantity without spreading loss; it does not show that the native core stores or emits that energy.

E has units of signal-squared times length under this convention. No SI calibration, native Hamiltonian, physical energy density or joint conservation law is provided. Independent paths to additional sensors replicate a mathematical input; summing their storage/rates cannot be interpreted as a finite core producing more power when sensors are added. A shared material carrier would need allocation/coupling, geometry-dependent boundary/junction conditions, and an energy/source balance with backreaction for a closed system. The reconstruction weights in F do not supply that physics. Neither a reflected return path nor material back-and-forth motion follows from a one-way delay line.

## Diagram, verification and handback

![Five-height and three-radius delay comparisons](figures/spatial_comparison.png)

The single static diagram uses the declared coordinates and projects an enclosing ball for every full miniature. H and R are independent comparison layouts; H × R is not rendered. The central shell and local Γ0 are unchanged. Tables show finite analytic distance/phase values, not trajectories or physical energy arrows. [SVG](figures/spatial_comparison.svg), [coordinate/parameter map](SPATIAL_MAP.json), [renderer](tools/render_comparison.py).

**66/66 new finite checks passed**, named in [CHECK_PLAN.json](evidence/CHECK_PLAN.json) before execution. [Complete outcomes](evidence/finite_checks.json), [log](evidence/finite_checks.log), [standalone checker](tools/verify_spatial.py). The earlier 126-check suite was not rerun. The checker imports SymPy and standard libraries, never a kernel or receiver; no native trajectory, integration, model update or parameter scan was generated. The analytic Taylor/error and norm arguments are supplied above, alongside their exact algebraic identities.

[SOURCE_ADOPTION_MAP.json](SOURCE_ADOPTION_MAP.json) distinguishes retained results, the supplied new model, and new deductions. Intake matched all 21 packaged payloads, 15 selected accepted-archive members and eight pinned source identities. [Preservation evidence](evidence/preservation.json) compares the scientific HEAD, index and full status outside only this attempt, and rehashes the admitted inputs/sources. This is bounded evidence, not a new all-file certification of protected repositories. The kernels, Historical comparison, application and earlier research were not edited or executed. No commits, pushes or publication occurred.

**Stop for GPT mathematics and Hilmir's interpretation.** The comparator is informative about geometry-conditioned timing and interference. Its failure to impose contact boundary values and its replicated signal storage mark the boundary before a spatial energy-carrying model. No replacement theory or integration is selected automatically.
