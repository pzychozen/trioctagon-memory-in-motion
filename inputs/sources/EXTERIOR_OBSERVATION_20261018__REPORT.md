# SRG-SHARED-CARRIER-05 — one field, two ports, passive records

**18 October 2026 · Conditional mathematical comparison for GPT and Hilmir review.**

The specified carrier has a well-posed shared initial-value problem and one exact storage/work balance. The selected pair supplies two distinct forcing sectors: radial registered input drives the ports equally, vertical input oppositely, and the pair supplies no local azimuthal component. Two finite on-carrier diagnostic taps distinguish those two port amplitudes away from resonance and profile/window zeros. Adding taps changes records, not the field or its storage.

The lossless limits are substantive: a nonzero mean drive accumulates storage; active resonances produce secular growth; arbitrary initial waves persist. A travelling and a standing calibration can store the same quantity while carrying different net oriented flux. None identifies that quantity with native physical energy. The exterior H/R miniatures remain fixed and off this circle, so their attachment operator is still required.

The [author direction](input/AUTHOR_DIRECTION_20261018.md), [work order](input/SRG_SHARED_CARRIER_05_CODEX_ORDER_20261018.md) and [conditional specification](input/CONDITIONAL_CARRIER_SPEC.md) have different roles. The author authorized this investigation; the supplied specification selects the new law. Accepted SRG-02/03/04 results are retained. Their old instructions do not authorize new runs or modifications.

## 1. Retained geometry and native/readout input

Use the unchanged width-one shell, \(O=(0,\sqrt3/6,0)\), and pair P0. Write \(u_0=(0,1,0)\), \(v_0=e_z\times u_0\), and abbreviate \(R=R_\Gamma\), \(L=L_\Gamma\). The retained construction is

\[
K_0={\sqrt3\over12}+{\sqrt6\over4},\quad a={K_0\over1+\sqrt3/2},\quad R={\sqrt7a\over2},\quad
\Gamma(\chi)=O+K_0u_0+R(\cos\chi\,u_0+\sin\chi\,e_z).
\]
\[
P_\pm=O+a u_0\pm a e_z,\qquad n_\pm={2u_0\pm\sqrt3e_z\over\sqrt7}.
\tag{1}
\]

Set \(s=R\chi\pmod L\), \(L=2\pi R\), with s=0 on the outward ray. Let \(\theta=\arctan(2/\sqrt3)\), \(\eta=R\theta\). Correct contact quadrants give

\[
s_+=L/2-\eta,\qquad s_-=L/2+\eta,\qquad
\ell_{short}=2\eta,\quad\ell_{long}=L-2\eta.
\tag{2}
\]

Indeed \(\cos\chi_\pm=-\sqrt{3/7}\), \(\sin\chi_\pm=\pm2/\sqrt7\). The unit tangents are \(-n_+\) above and \(+n_-\) below. Numerically R=0.5364520972, L=3.3706279350, and the arcs are 0.9195560877 and 2.4510718473 shell widths. The contacts are neither antipodal nor rounded to a twelve-site grid. Only this existing centreline is selected; no tube cross-section, new material edge, rim join or additional local circle is introduced.

The retained chain for one named family is

\[
(\Omega,\text{supplied clock/config})\ \longrightarrow\ v=M\ \text{or}\ C
\ \longrightarrow\ W=Av\ \longrightarrow\ q_\pm=n_\pm^TW.
\tag{3}
\]

Here \(I=\|\Omega\|^2\), \(C=\Re\Omega\times\Im\Omega\), staged \(z=b\sqrt I/(1+\sqrt I)\), \(M=z(\cos\vartheta_c,\sin\vartheta_c,1)\), and \(T=\alpha M+\beta C\). The known clock/configuration supplies b and \(\vartheta_c\), distinct from the geometric θ above. A is the retained fixed virtual dictionary \(\lambda_gR_z(\delta_g)\); C is not silently made an ambient axial field. No analysis-time interpolation of a native orbit is supplied.

The first **new source assumption** is \(f_\pm=\kappa_{in}q_\pm\), with one symbolic positive gain at both ports. It is a source-strength conversion, not power or an efficiency. The tangent signs in (1) do not add a minus sign to either f.

## 2. New conditional model and complete initial-value problem

For \(0<\epsilon<\eta\), let

\[
b_\epsilon(s)={1\over\epsilon}\left(1-{|\operatorname{wrap}_L(s)|\over\epsilon}\right)_+,
\quad b_\pm(s)=b_\epsilon(s-s_\pm),\quad g(s,t)=b_+(s)f_+(t)+b_-(s)f_-(t).
\]
\[
\boxed{p_t+c r_s=g,\qquad r_t+c p_s=0,\qquad c=c_\Gamma>0.}
\tag{4}
\]

The variables are real, periodic, normalized carrier variables of the same units. They are not already material pressure/velocity or character R/L states. Initial data \((p_0,r_0)\in H^1_{per}(0,L)^2\) are separately specified; zero data define the source-response control. On each finite interval, take continuous f. The energy bound also extends to locally square-integrable forcing. Epsilon is a new **along-carrier half-width**, not tube thickness or an aperture distribution derived from the native shell.

The tents have disjoint supports, are continuous periodic H1 functions, and satisfy

\[
\int b_\epsilon=1,\qquad \|b_\epsilon\|_2^2={2\over3\epsilon},\qquad
\|b_\epsilon'\|_2^2={2\over\epsilon^3}.
\tag{5}
\]

Their corners require weak derivatives. No squared delta source is used; the input estimate below is not uniform as \(\epsilon\downarrow0\).

Define \(w_\pm=(p\pm r)/\sqrt2\). Equation (4) diagonalizes exactly:

\[
(\partial_t\pm c\partial_s)w_\pm=g/\sqrt2,
\]
\[
w_\pm(s,t)=w_{\pm,0}(s\mp ct)
 +{1\over\sqrt2}\int_0^t g(s\mp c(t-u),u)\,du,
\tag{6}
\]

with arguments read periodically. Translations are isometries on H1 and L2. Thus (6) constructs \(w\in C([0,T];H^1)\cap C^1([0,T];L^2)\) for the stated data/forcing and satisfies (4) in L2. The difference of two solutions has zero forcing and is a translation of its initial difference, proving uniqueness and continuous dependence. The formulas are classical where the derivatives exist and weak at profile corners; no numerical evolution is needed.

The ports are **distributed drives**, not imposed values. With zero preparation and a nonzero continuous drive at t=0, p initially equals zero although q need not. In L2,
\(p(t)=t g(0)+o(t)\), \(r(t)=o(t)\), so the collocated responses below obey
\(y_\pm(t)=2f_\pm(0)t/(3\epsilon)+o(t)\).
This directly excludes \(p(s_\pm,t)=q_\pm(t)\) as a boundary condition. It does not repair SRG-04's half-value by changing weights: the input type and state are different. In the formal decoupled limit \(\kappa_{in}=0\), or with zero q, the field evolves freely from its own preparation; with zero preparation as well it remains zero. SRG-05 is not required to reproduce the old uniform comparator at DC.

## 3. Derived storage, source work and units

Multiply the two equations by p and r and add. With

\[
e={p^2+r^2\over2},\quad j=cpr,\quad E_\Gamma=\int_0^L e\,ds,
\]
\[
e_t+j_s=pg,\qquad
\boxed{\dot E_\Gamma=f_+y_++f_-y_-,\quad y_\pm=\int_0^L b_\pm p\,ds.}
\tag{7}
\]

The periodic boundary term cancels. H1 products justify the weak local balance; the L2 time derivative gives the global differentiable identity. Source work is the **signed conjugate product** fy, not q². At zero preparation its initial value is zero even for nonzero f. More precisely,
\(E(t)=t^2(f_+(0)^2+f_-(0)^2)/(3\epsilon)+o(t^2)\).
Conversely the independent preparation \(p_0=-T_0g(0),r_0=0\), with \(T_0>0\) a time, gives \(\dot E(0)=-T_0\|g(0)\|_2^2<0\) for nonzero g: a prescribed driver can extract stored quantity.

In characteristic variables, \(e=(w_+^2+w_-^2)/2\) and \(j=c(w_+^2-w_-^2)/2\). Disjoint source supports give \(\|g\|_2^2=2\|f\|_{\mathbb R^2}^2/(3\epsilon)\). Either (6) or Cauchy–Schwarz in (7) therefore yields

\[
\sqrt{E(t)}\le\sqrt{E(0)}+{1\over\sqrt{3\epsilon}}\int_0^t\|f(u)\|_2du
\le\sqrt{E(0)}+\sqrt{t\over3\epsilon}\,\|f\|_{L^2(0,t;\mathbb R^2)}.
\tag{8}
\]

The estimate also holds through E=0 by the norm formula (6). It is a finite-time bound, not a global forced-stability theorem. With f=0, E is conserved. No sensor count appears in (4), (7) or (8).

| Quantity | Declared unit |
|---|---|
| s, R, ε; c | L; L/T |
| p, r; b | U; L⁻¹ |
| chosen q; \(\kappa_{in}\) | Q; UL/(TQ) |
| f; conjugate y | UL/T; U |
| e; E; j and fy | U²; U²L; U²L/T |

Q is the virtual data unit of the chosen M or C experiment; no SI calibration is supplied. Cross-family use of the existing T blend requires commensurate data units (or the corresponding units in α,β). With compatible zero preparation, \((p_T,r_T)=\alpha(p_M,r_M)+\beta(p_C,r_C)\), but

\[
E_T=\alpha^2E_M+\beta^2E_C+\alpha\beta\int(p_Mp_C+r_Mr_C)\,ds.
\tag{9}
\]

M/C storage cannot generally be added as independent reservoirs.

This is an **open driven carrier**. No matching debit exists in the unchanged native recurrence. A closed joint interpretation would require a specified native energy functional with compatible units/time and a reciprocal port law satisfying \(\dot E_{core}=-\sum f_\sigma y_\sigma\) (or a consistent discrete exchange identity), including the carrier response in the core coupling. Those are interface requirements, not an adopted feedback equation. E is not identified with native I, Z, a pre-sync potential or a historical band norm.

## 4. Pair-specific excitation and finite-support propagation

Resolve \(W=W_r u_0+W_a v_0+W_z e_z\), and define \(f_s=(f_++f_-)/2\), \(f_a=(f_+-f_-)/2\). The retained projections imply

\[
f_s={2\kappa_{in}\over\sqrt7}W_r,\qquad
f_a={\sqrt3\kappa_{in}\over\sqrt7}W_z.
\tag{10}
\]

W_a is absent. In centred arclength \(x=s-L/2\), the ports lie at −η,+η. Equal drives give an even g, hence even p and odd r for zero preparation; opposite drives give odd p and even r. These are **reflection sectors**, not an assertion that even/odd Fourier indices alone are selected. General initial data need not share the forced parity.

Equation (6) propagates disturbances at +c and −c around one periodic circle. For source support Sα and sensor support Ti, the first possible directed travel distances are
\(\inf_{u\in S_\alpha,v\in T_i}[(v-u)\bmod L]\) and
\(\inf_{u\in S_\alpha,v\in T_i}[(u-v)\bmod L]\).
For disjoint centred tents of half-widths ε,δ with both centre-arc distances larger than ε+δ, these reduce to

\[
t_{onset,\pm}=t_{source}+{D_\pm-\epsilon-\delta\over c},\qquad D_++D_-=L.
\tag{11}
\]

These are support-infimum onsets: the tent vanishes at its endpoint, so a nonzero measured value need not occur exactly at equality. Zero input/projection, parity or cancellation can eliminate a channel response; initial waves can already be present before source arrival. An eternally harmonic calibration has no onset until a preparation is declared. Further windings add L/c. A periodic return is not reflection at a port, a chord shortcut or an extra trip through the core.

For the two port supports themselves, the first possible times are \((2\eta-2\epsilon)/c\) and \((L-2\eta-2\epsilon)/c\), not the centre-to-centre times. The figure uses **only illustrative** \(\epsilon=L/32\) and diagnostic tap half-width \(\delta=L/64\), at s=L/2 and s=0. Since \(\pi/4<\theta<\pi/2\), these supports are disjoint and lie strictly inside the two source-free arcs. The travel-distance numerators are:

| Path/support | Distance to divide by symbolic c |
|---|---:|
| Port-to-port, short arc | 0.7088918418 |
| Port-to-port, long arc | 2.2404076014 |
| Earliest port-to-inward diagnostic tap | 0.3017798594 |
| Earliest port-to-outward diagnostic tap | 1.0675377392 |
| One full circuit | 3.3706279350 |

The characteristic directions are directions of the new equation. They do not describe transported particles or establish material circulation.

## 5. Spectrum, zero mode and resonant limitations

Use \(k_n=2\pi n/L=n/R\), with Fourier coefficients \(L^{-1}\int_0^L f(s)e^{-ik_ns}ds\), and \(\operatorname{sinc}x=\sin x/x\) continuously at zero. Integrating the tent gives

\[
(b_\epsilon)_n={1\over L}\operatorname{sinc}^2(k_n\epsilon/2),
\]
\[
g_n={2(-1)^n\over L}\operatorname{sinc}^2(k_n\epsilon/2)
\,[f_s\cos(n\theta)+i f_a\sin(n\theta)].
\tag{12}
\]

The actual non-antipodal separation enters through nθ. In fact θ/π is irrational: if \(e^{2i\theta}\) were a root of unity, its sum with its inverse would be a rational algebraic integer, hence an integer, whereas \(2\cos(2\theta)=-2/7\). Thus neither sin(nθ) nor cos(nθ) vanishes for positive integer n. Port symmetry alone removes no nonzero Fourier index here; the antisymmetric source does remove the **mean**. The tent has its own exact zeros when \(n\epsilon/L\) is a nonzero integer and otherwise decays quadratically in |n|. It is not a hard frequency cutoff.

For formal \(e^{i\omega t}\) forcing, each mode obeys

\[
i\begin{pmatrix}\omega&ck_n\\ck_n&\omega\end{pmatrix}
\binom{\hat p_n}{\hat r_n}=\binom{\hat g_n}{0},\qquad
\binom{\hat p_n}{\hat r_n}
={1\over c^2k_n^2-\omega^2}\binom{i\omega\hat g_n}{-ick_n\hat g_n}.
\tag{13}
\]

This is the nonresonant harmonic **particular** solution. Arbitrary homogeneous solutions from (6) remain. In particular, zero preparation and a harmonic drive beginning at t=0 give

\[
w_{\pm,n}(t)={\hat g_n\over\sqrt2}
{e^{i\omega t}-e^{\mp ick_nt}\over i(\omega\pm ck_n)}.
\tag{14}
\]

The free transients never decay. A particular frequency response is not a unique attracting steady state. At \(\omega=\mp ck_n\), its resonant characteristic instead contains \(\hat g_n t e^{i\omega t}/\sqrt2\). Harmonic compatibility requires \(\hat g_n=0\) in each resonant spatial mode; arbitrary free resonant amplitudes are then still possible.

At a nonzero eigenfrequency \(|\omega|=mc/R\), both spatial modes ±m require compatibility. If the tent coefficient is nonzero, the determinant of their two-port phase matrix is proportional to \(\sin(2m\theta)\ne0\). Therefore **no nonzero two-port harmonic drive cancels both resonant directions** at that frequency. A chosen complex port relation can cancel one direction, not both. Profile zeros are different: for the drawing fixture, n=32m are unforced by either port at that mode. Other spatial modes and independent initial waves remain; no mode is removed from the carrier state.

For n=0,

\[
\dot{\bar p}={f_++f_-\over L}={2f_s\over L},\qquad
\dot{\bar r}=0.
\tag{15}
\]

Equal constant drives f give \(\bar p=2ft/L\) from zero preparation, and \(E\ge2f^2t^2/L\). At ω=0 a stationary particular exists only when the drive sum is zero. For opposite constant drives, \(p_n=0,r_n=g_n/(ick_n)\) for n≠0 is a stationary particular; mean p,r remain free. Zero preparation adds persistent bounded oscillations. Explicitly, constant g_n gives \(p_n=g_n\sin(ck_nt)/(ck_n)\), \(r_n=-ig_n[1-\cos(ck_nt)]/(ck_n)\). The zero-mean constant-drive response is bounded, but not attracting. These limits are retained rather than normalized away.

## 6. Two passive taps and the information they retain

A tap is \(Y_i=(\int h_i p,\int h_i r)\), with a real normalized periodic H1 window. It is bounded on L2 by Cauchy–Schwarz and has no loading. Arbitrary L2 states do not admit unrestricted point evaluation; the point-window limit is a separate H1/smooth-field statement. With a tent of half-width δ at si, a spatial mode is weighted by \(\operatorname{sinc}^2(k_n\delta/2)e^{ik_ns_i}\). Thus windows and spatial parity can hide modes. In the fixture, n=64m are absent from each tent tap even if present in independent initial data.

For a more precise input test, use the two taps already declared at \(s_{in}=L/2\) and \(s_{out}=0\), wholly outside the source supports. Set

\[
\beta_\omega=\omega/c,\quad A_\omega=\beta_\omega L/2,\quad B_\omega=\beta_\omega\eta,\quad
H_\omega=\operatorname{sinc}^2(\beta_\omega\epsilon/2)\operatorname{sinc}^2(\beta_\omega\delta/2).
\]

The scalar advection Green factors are \(e^{-i\beta_\omega D_\pm}/[c(1-e^{-i\beta_\omega L})]\). Each w receives g/√2, and p,r recombine with another factor 1/√2. Integrating over the disjoint source/tap tents multiplies each directional contribution by \(H_\omega\). Combining the two directions gives the **exact off-resonance particular response**

\[
\begin{pmatrix}\hat p_{in}\\\hat r_{in}\\\hat p_{out}\\\hat r_{out}\end{pmatrix}
={H_\omega\over c\sin A_\omega}
\begin{pmatrix}
-i\cos(A_\omega-B_\omega)&0\\
0&\sin(A_\omega-B_\omega)\\
-i\cos B_\omega&0\\
0&-\sin B_\omega
\end{pmatrix}
\binom{\hat f_s}{\hat f_a}.
\tag{16}
\]

This displays reflection parity directly: the p records detect the symmetric drive and the r records detect the antisymmetric drive. An individual record can be zero. But both sine entries, or both cosine entries, could vanish together only if \(\sin A_\omega=0\), a resonant frequency. Therefore the four-record map has **complex rank two** when \(\sin A_\omega\ne0\) and \(H_\omega\ne0\). For ε=L/32,δ=L/64, all H zeros lie at resonant integer multiples, so rank two holds at every real nonresonant frequency. General widths can yield additional off-resonance window/profile zeros. This is ideal identifiability, not a noise-robustness or finite-time excitation guarantee.

As a finite calibration, \(\nu=\omega R/c=1/2\) gives \(A_\omega=\pi/2,B_\omega=\theta/2\); the matrix after removing \(H_\omega/c\) has Gram I2. Here \(H_\omega=0.9989964473\ldots\). This is an exact-formula diagnostic, not a native orbit. For balanced static input, the particular r records tend to \((f_a/c)(1-2\eta/L)\) inward and \(-(f_a/c)(2\eta/L)\) outward; the symmetric p response has the mean-mode pole instead of a finite DC limit.

The rank statement concerns forced-frequency amplitudes under known parameters, not the instantaneous records immediately after zero preparation: at t=0 they are all zero. Equation (14) supplies the persistent natural-frequency terms in a zero-prepared causal experiment. With that preparation fixed, the complete response remains linear in the two supplied harmonic amplitudes; arbitrary extra initial carrier information is a separate infinite-dimensional state.

At the input interface, \(\ker W\mapsto(q_+,q_-)\) is exactly span(v0). Two prescribed source histories with equal pair projections generate identical fields from the same preparation and identical records at every tap. For fixed known native clock, M itself is proportional to one scalar z, so its two port amplitudes are not two independent native degrees of freedom. C supplies at most the pair's two projections. If M and C are measured separately at fixed nonblind clock, the available instantaneous source data are I and those two C projections, not all of C. Missing cubic J cannot be recreated by carrier modes or additional sensors. None of this substitutes for a full native-trajectory observability theorem.

Duplicating a tap appends duplicate rows and leaves (4)–(8) unchanged; an arbitrary list or complete collection of taps still samples the same state. More sensors can improve inference about that state without creating it or increasing source power. A shift of arclength origin changes all port/tap phases together; their Fourier pairing cancels the phase. Under coordinate reversal r and oriented j change sign. These are coordinate effects, not new excitation.

## 7. Stored quantity, oriented flux and the exterior boundary

Take n=1, k=2π/L, and an unforced amplitude A0. Two exact independent-preparation calibrations are

\[
\text{travelling: }p=r={A_0\over\sqrt2}\cos k(s-ct),
\]
\[
\text{standing: }p=A_0\cos ks\cos ckt,\quad r=A_0\sin ks\sin ckt.
\tag{17}
\]

Both have \(E=A_0^2L/4\). The travelling case has \(\int j\,ds=cE\); the standing case has \(\int j\,ds=0\) at every time and alternating local \(j=(cA_0^2/4)\sin(2ks)\sin(2ckt)\). Storage alone does not establish net circulation. For a bounded purely harmonic particular response, the cycle-averaged total source work is zero by (7); resonant growth and added transients require their own account.

The retained H/R centres have distance at least 2 from O, while every point on Γ0 is within \(K_0+R=1.2931621002\ldots\). Hence they are off-carrier. Their coordinates and full-module orientation conventions are unchanged. The two diagnostic taps above are mathematical windows, not relocated miniature Tri-Octagons.

For an exterior record, the missing attachment is a **specified operator**, for example a bounded real linear

\[
\mathcal H_{mk}:H^1_{per}(\Gamma_0)^2\longrightarrow\mathbb R^{d_{mk}}.
\tag{18}
\]

If it is a C3-type virtual tap, its window, arclength and channel/frame convention must be supplied. If it is actual reception at the exterior centre, a separately specified causal spatial propagation/attachment map from carrier histories to that region is needed, with units and any loading/work account. No nearest-point projection, outer-azimuth identification, spoke, cable delay or radiative bridge is selected here. The unresolved dependence is **carrier → exterior attachment operator → existing exterior frame/record**. It is distinct from the separately missing reciprocal core-energy interface.

The useful local result is therefore complete: one shared driven field, its work/storage law, non-antipodal pair signature, and diagnostic sampling consequences. It is not a model of reception at all eight H/R rings.

## 8. Figure, finite verification and handback

The [coordinate/specification record](CARRIER_SPEC.json) includes exact geometry, finite profiles, units, domains and illustrative settings. The [static figure](figures/shared_carrier.png) uses the retained full shell and actual contact separation; its two directions belong to (4), not to native energy emission. [SVG](figures/shared_carrier.svg), [renderer](tools/render_carrier.py). On-carrier tap symbols remain distinct from the unchanged exterior miniatures.

**70 new finite checks passed**, named before execution in [CHECK_PLAN.json](evidence/CHECK_PLAN.json). [Complete outcomes](evidence/finite_checks.json), [log](evidence/finite_checks.log), [standalone checker](tools/verify_carrier.py). Exact identities are distinguished from the finite numerical support checks, whose interval proofs are supplied above. Existence, norm estimates and the all-frequency rank/nonvanishing arguments are written proofs, not inferred from sampled frequencies. Prior 66/126/80 suites were not rerun or added to the total. No project module, kernel, receiver, trajectory generator or evolution integrator was executed.

[SOURCE_ADOPTION_MAP.json](SOURCE_ADOPTION_MAP.json) supplies locators, classifications and the parameter/units ledger. Intake verified 28 packaged payloads, 18 selected accepted SRG-04 archive members and six supplied source identities. [Preservation evidence](evidence/preservation.json) records HEAD, index, staging and full raw NUL-delimited status before/after, excluding only this new attempt in the comparison, and rehashes admitted inputs/sources. This is bounded preservation evidence, not a new full-repository certification. Earlier attempts, kernels, Historical comparison, production, application and papers remain unchanged. No commits, pushes or publication occurred.

**Stop for GPT mathematical review and Hilmir's interpretation.** The carrier law remains a comparison hypothesis. No extension to the other local circles, exterior attachment, feedback, simulation or application integration is adopted automatically.
