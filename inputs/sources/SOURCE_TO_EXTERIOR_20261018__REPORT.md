# SRG-EXTERIOR-OBSERVATION-06 — what the unchanged exterior arrays can distinguish

**18 October 2026 · Conditional mathematics for GPT and Hilmir review**

The supplied C6 rule gives a sharp result. **Every equatorial scalar array is blind to travelling direction, at any exterior delay.** The prescribed shifted standing wave produces exactly the same scalar record as either traveller, with the same input storage and calibration. Increasing coplanar radius cannot remove that obstruction. **Nonzero heights supply distinct scalar phases and restore two-amplitude identification across the fixed H array. The oriented vector channel already restores it at every individual site in both requested settings.**

These are conclusions about prescribed free carrier eigenwaves and a newly adopted passive observation rule. They are not native trajectories, emitted power, a receiver simulation or a recovered physical coupling. The conditional attachment is now specified and calculated; physical loading and reciprocal energy exchange remain unspecified.

The [author direction](input/AUTHOR_DIRECTION_20261018.md), [current work order](input/SRG_EXTERIOR_OBSERVATION_06_CODEX_ORDER_20261018.md) and [C6 specification](input/CONDITIONAL_EXTERIOR_SPEC.md) have distinct roles. The user's request authorizes this analysis; C6 supplies the hypothesis. Historical orders and source files remain evidence, not commands. No invalid statement requiring amendment to C6 was found. The accepted SRG-05 review is retained in [the supplied review](input/retained_reviews/SRG_SHARED_CARRIER_05_GPT_REVIEW_20261018.md).

## 1. One retained carrier, actual fixed exterior sites

Retain the exact [CARRIER_SPEC](input/retained_srg05/CARRIER_SPEC.json) and [SPATIAL_MAP](input/retained_srg04/SPATIAL_MAP.json). With \(u=(0,1,0)\), \(v=(-1,0,0)\), \(e_z=(0,0,1)\),

\[
O=(0,\sqrt3/6,0),\quad K={\sqrt3\over12}+{\sqrt6\over4},\quad
a={K\over1+\sqrt3/2},\quad R=R_\Gamma={\sqrt7a\over2},\quad L=2\pi R,
\]
\[
B_0=O+Ku,\quad \Gamma(s)=B_0+R(\cos\chi\,u+\sin\chi\,e_z),\quad
\hat t=-\sin\chi\,u+\cos\chi\,e_z,\qquad \chi=s/R.
\tag{1}
\]

R=0.536452097183300, K=0.756710002993201 and a=0.405519668413161. The selected circle is vertical and offset from O. Its paired contacts, finite source profiles, orientation and storage law are unchanged; no other local circle or tube surface is generated.

The retained centres and frames are
\[
X_{mk}=O+\rho_m e_r(\psi_k)+h_m e_z,\quad
\psi_k=\pi/2+k\pi/6,\quad B_k=[e_r,e_z,-e_\psi].
\tag{2}
\]
Each full miniature is \(X_{mk}+\tfrac14 B_k(P-O)\) for every retained vertex P and all three faces. H uses \(\rho=3,\ h/a=2,1,0,-1,-2\); R1,R2,R3 use \(\rho=2,3,4,\ h=0\). There are 96 labels, **84 distinct sites**, with R2:kk identical to H0:kk, including frames. The union below deduplicates those twelve sites. It is not the unchosen H×R replication. Centre sampling is the specified sensor idealization; miniature area/scale does not enter C6.

For \(X-B_0=\xi u+\zeta e_z+\upsilon v\), put \(q=\sqrt{\xi^2+\zeta^2}\), \(\phi=\operatorname{atan2}(\zeta,\xi)\). Then
\[
d^2(\chi)=q^2+\upsilon^2+R^2-2Rq\cos(\chi-\phi),\quad
d_{\min,\max}=\sqrt{(q\mp R)^2+\upsilon^2}.
\tag{3}
\]
Extrema occur at \(\chi=\phi,\phi+\pi\) (all angles if q=0). They concern the whole circle, not the six contacts. Every fixed q is positive. The minimum over the arrays is \(2-K-R=0.706837899823499>0\), attained at R1:00; the retained lower bound is attained, not strictly improved. Also \(d_{\max}-d_{\min}\le2R\).

## 2. C6 exists as a passive history operator

With \(c_e>0\) and common dimensionless \(g_o>0\), adopt exactly
\[
U(X,t)={g_o\over4\pi}\int_0^L {p(s,t-d(s)/c_e)\over d(s)}\,ds,\quad
V(X,t)={g_o\over4\pi}\int_0^L {r(s,t-d(s)/c_e)\hat t(s)\over d(s)}\,ds,
\quad Y=(U,B^TV).
\tag{4}
\]
The 1/d weight, straight-line delay, tangent encoding and lack of shell screening are new assumptions. There is no nearest-point projection, material spoke or local-to-outer azimuth identification. p is not charge or pressure, and \(r\hat t\) is neither native C nor carrier energy flux \(j=c_\Gamma pr\).

For output \(I=[t_0,t_1]\), sufficient history is
\(J=[t_0-d_{\max}/c_e,t_1-d_{\min}/c_e]\).
Continuous time into periodic H1 gives pointwise records through its continuous spatial representative. Alternatively, (4) defines a bounded map from \(L^2(J\times\Gamma;\mathbb R^2)\) into \(L^2(I;\mathbb R^4)\). Minkowski, invariance of time integration under translation, \(\|\hat t\|=1\), and Cauchy–Schwarz give
\[
\|Y\|_{L^2(I)}
\le {g_o\over4\pi}\left(\int_0^L d^{-2}ds\right)^{1/2}
       \|(p,r)\|_{L^2(J\times\Gamma)}
\le {g_o\sqrt L\over4\pi d_{\min}}\|(p,r)\|_{L^2(J\times\Gamma)}.
\tag{5}
\]
This uses the history norm, not \(E_\Gamma(t)\) at one time. The positive delay establishes causality; the formulas establish linearity.

Lengths have L units, both speeds L/T, p,r and U,V have U units because ds/d is dimensionless. Storage has U²L units; \(\int j\,ds\) has U²L²/T, and is not power through a section. Analysis time is not a native clock. The two speeds remain independent; \(\nu=1\) below is a comparison choice.

For a common passive orthogonal transformation T and translation b, transform \(\Gamma,X,\hat t,B\) into \(T\Gamma+b,TX+b,T\hat t,TB\). Then \(U'=U,V'=TV\), so local components are unchanged, including for improper T. No axial-vector convention is imported. Arclength reversal with \(r'=-r(L-s,t)\) and \(\hat t'=-\hat t(L-s)\) leaves the geometric product unchanged. It does not reverse a prepared physical state.

\(V\cdot v=0\), hence \((B^Tv)^T(B^TV)=0\): four reported numbers contain at most one scalar and two vector directions. Duplicating a sensor adds rows only; deleting all sensors or formally setting \(g_o=0\) leaves the original carrier intact. At \(c_e\to\infty\), (4) becomes simultaneous weighted integration, not the earlier uniform or separate-contact comparator. A common added delay \(\tau_*\) multiplies harmonic Q by \(e^{-i\omega\tau_*}\), preserving its rank and singular values. It is distinct from removing delay spread.

## 3. Equal storage controls and correct transfer signs

Use the specified all-time free n=1 preparation, \(k=1/R,\omega=c_\Gamma/R\):
\[
\widehat p=a_+e^{-i\chi}+a_-e^{i\chi},\qquad
\widehat r=a_+e^{-i\chi}-a_-e^{i\chi},\qquad
(p,r)=\Re\{(\widehat p,\widehat r)e^{i\omega t}\}.
\tag{6}
\]
Direct differentiation verifies both unforced C1 equations. Writing the two real travelling contributions as \(P_+,P_-\), \(p=P_++P_-\), \(r=P_+-P_-\); cross terms cancel. Spatial harmonic orthogonality gives, at every time,
\[
E_\Gamma={L\over2}(|a_+|^2+|a_-|^2),\qquad
\int_\Gamma j\,ds={c_\Gamma L\over2}(|a_+|^2-|a_-|^2).
\tag{7}
\]

| Control | \(a_+/A_0\) | \(a_-/A_0\) | \(\int j\,ds/(c_\Gamma E_\Gamma)\) |
|---|---|---|---:|
| T+ traveller | \(1/\sqrt2\) | 0 | +1 |
| T− opposite traveller | 0 | \(1/\sqrt2\) | −1 |
| S0 standing | 1/2 | 1/2 | 0 |
| S45 shifted standing | \(e^{i\pi/4}/2\) | \(e^{-i\pi/4}/2\) | 0 |

All have \(E_\Gamma=A_0^2L/4\). S45 has \(p=A_0\cos(\chi-\pi/4)\cos\omega t,\ r=A_0\sin(\chi-\pi/4)\sin\omega t\). The spatial shift changes preparation, not geometry. These eigenwaves have no first arrival and no exterior drive; a resonant forced resolvent is irrelevant.

Define \(\beta=\omega/c_e\) and
\[
h_\pm={1\over4\pi}\int {e^{\mp i\chi}e^{-i\beta d}\over d}\,ds,\qquad
v_\pm={1\over4\pi}\int {e^{\mp i\chi}e^{-i\beta d}\hat t\over d}\,ds,\quad
Q=g_o\begin{pmatrix}h_+&h_-\\ B^Tv_+&-B^Tv_-\end{pmatrix}.
\tag{8}
\]
Thus \(\widehat Y=Q(a_+,a_-)^T\). The exterior phase is **negative**, from \(e^{i\omega(t-d/c_e)}\); the second vector column has the minus from r. The standalone checker independently integrates these original-coordinate columns at the four predeclared sites, separate from the following reduction.

## 4. Exact circular symmetry, ranks and the height discriminator

Let \(\alpha=\chi-\phi\), \(e_q=\cos\phi\,u+\sin\phi\,e_z\), \(e_\perp=-\sin\phi\,u+\cos\phi\,e_z\). The distance kernel is even in α. Define
\[
(H,S,C)={R\over4\pi}\int_0^{2\pi}{e^{-i\beta d(\alpha)}\over d(\alpha)}
       (\cos\alpha,\sin^2\alpha,\cos^2\alpha)\,d\alpha .
\tag{9}
\]
Here C is a moment name confined to this section, not the native readout. Odd integrands vanish. With \(z_\pm=e^{-i\phi}a_+\pm e^{i\phi}a_-\),
\[
\widehat U=g_o H z_+,\qquad
\widehat V=g_o(iS e_q z_+ + C e_\perp z_-).
\tag{10}
\]
Consequently the two full-record singular values, in either order, are
\[
\sqrt2\,g_o\sqrt{|H|^2+|S|^2},\qquad \sqrt2\,g_o|C|.
\tag{11}
\]
The vector channel alone has singular values \(\sqrt2g_o|S|,\sqrt2g_o|C|\). Local-frame rotation changes none of them.

**No exterior delay.** Positive weight 1/d gives S,C>0. Equivalently, the weighted sine/cosine Gram determinant is strictly positive by Cauchy–Schwarz: sine and cosine are not proportional almost everywhere under a strictly positive weight. Thus the vector/full matrix has rank two at every off-circle X, even q=0 where H=0. For q>0, integration by parts yields
\[
H={R^2q\over4\pi}\int_0^{2\pi}
 {\sin^2\alpha\,e^{-i\beta d}(1+i\beta d)\over d^3}\,d\alpha .
\tag{12}
\]
At β=0 this also proves H>0.

**Finite delay: a separate proof, not positivity of complex weights.**
Take \(d_*=(d_{\min}+d_{\max})/2\), \(\delta=\beta(d_{\max}-d_{\min})/2\le\nu=\beta R\). For \(0\le\nu<\pi/2\), rotating S,C by \(e^{i\beta d_*}\) puts every integrand inside a sector of half-angle δ<π/2. Therefore
\[
|S|,\ |C|\ge {R\cos\nu\over4d_{\max}}.
\]
In (12), the phase \(\psi(d)=-\beta d+\arctan(\beta d)\) has derivative
\(-\beta^3d^2/(1+\beta^2d^2)\), whose magnitude is at most β. Its total phase spread is also at most 2ν. A rotation by the midpoint of that phase interval gives
\[
|H|\ge {R^2q\cos\nu\over4d_{\max}^3}\quad(q>0),\qquad
\sigma_{\min}(Q)\ge {\sqrt2g_oR\cos\nu\over4d_{\max}}>0.
\tag{13}
\]
Both requested settings ν=0 and ν=1 satisfy this sufficient condition. It is not an all-frequency result. The minimum uniform bound across the fixed sites/settings is 0.0193600993 \(g_o\); the computed minimum singular value is 0.0262859195 \(g_o\).

A general small-spread alternative is
\[
\|Q_\beta-e^{-i\beta d_*}Q_0\|_2
\le {g_o\delta\over2\pi}\int_\Gamma d^{-1}ds
\le {g_o\delta L\over2\pi d_{\min}}.
\tag{14}
\]
It follows from \(|e^{-ix}-1|\le|x|\) and the pointwise two-column Frobenius norm. If this bound is below \(\sigma_{\min}(Q_0)\), rank persists. It can be conservative; (13), rather than an unjustified extension of real positivity, settles ν=1 here.

**Scalar obstruction.** At height zero, \(\sin\phi=0\), so \(h_+=h_-\) for any β. All scalar rows observe only \(a_++a_-\). For T+, T− and S45 this sum is exactly \(A_0/\sqrt2\); their scalar records coincide at every coplanar radius and all times. S0 differs by a factor \(\sqrt2\) when calibration and A0 are known. Under an unknown common factor that amplitude contrast alone disappears. Equal storage therefore defeats a naive scalar amplitude detector.

At nonzero height, one scalar site remains rank one, but its column ratio is \(e^{2i\phi}\). Two rows have determinant proportional to \(\sin(\phi_2-\phi_1)\). Each fixed off-height ring contains the predeclared distinct angles at indices 00 and 03, so its scalar stack has rank two at ν=0,1. More directly, the H+1:00/H−1:00 mirror pair has determinant
\[
-2i\,g_o^2 H^2\sin(2\phi),\qquad
\sin(2\phi)={2\xi h\over \xi^2+h^2}\ne0
\tag{15}
\]
because \(\xi=3-K>0,\ h=a>0\). Its absolute determinant is 0.0001400373323 at ν=0 and approximately 0.0020404 at ν=1. This is a fixed analytic witness, not a site search.

For \(F=\operatorname{diag}(1,1,-1)\) in world coordinates,
\(h_\pm(FX)=h_\mp(X)\), \(v_\pm(FX)=-Fv_\mp(X)\).
Since the retained frames are the same above/below,
\[
Q_{-h}=\operatorname{diag}(1,1,-1,1)\,Q_h
       \begin{pmatrix}0&1\\1&0\end{pmatrix}.
\tag{16}
\]
This is a reception symmetry at reflected centres. It does not declare the full folded miniatures to be literal mirror copies.

The selected local circle breaks the central C3 symmetry unless the circle/source pair is rotated as well. Site dependence contains the nonlinear distance and phase functions; it is not confined to a twelve-frame DC/first-harmonic pattern. Two tested source amplitudes do not restrict site patterns to two angular Fourier indices.

## 5. Fixed-array reception and numerical qualification

All integrals use exact retained expressions evaluated at 60 decimal digits, with periodic spatial trapezoids N=128,256,512. Only ν=0 and ν=1 are used. No time stepping, frequency/position search, fitting or per-output normalization occurred. Data use A0=g_o=1 once for all records; symbolic scaling is unchanged.

For analytic quadrature control, write \(A=q^2+\upsilon^2+R^2\), and take strip \(|\Im\chi|\le\sigma=1/4\). Every site's \(m=A-2Rq\cosh\sigma>0\); thus the principal square root is analytic there. A bound on each direct scalar/world-plane integrand is
\[
M={R e^\sigma\cosh\sigma\over4\pi\sqrt m}
  \exp\!\left({\nu\sqrt{A+2Rq\cosh\sigma}\over R}\right).
\]
Contour-shift Fourier bounds and the trapezoid alias sum give entry error at most
\(4\pi M/(e^{N\sigma}-1)\), hence Q Frobenius error at most \(\sqrt6\) times that. The maximum N=512 bound is \(2.114\times10^{-52}\). The maximum 256→512 change is \(1.125\times10^{-62}\). These are truncation bounds/differences, not claims of binary64 accuracy.

Independent 80-digit direct χ integration at H+1:00, H0:00, R1:00 and H+2:03 checks signs and normalization. Arithmetic is mpmath, **not interval arithmetic**; the record discloses a \(10^{-45}\) arithmetic allowance, \(10^{-14}\) per serialized matrix entry, and \(10^{-11}\) for numerical matrix summaries. Those allowances are conservative numerical qualifications, not formally rounded enclosures. Exact phasor ranks and fixture separation are proved by (10)–(15), independent of that qualification. Snapshot ranks below are finite numerical findings with large margins, not universal theorems. Raw moment values, matrices, all fixtures, refinements and bounds are in [response data](EXTERIOR_RESPONSE_DATA.json) and [quadrature evidence](evidence/quadrature_method.json).

| Fixed stack | Scalar complex rank | Full complex rank | Scalar \(\sigma_{\min}\), ν=0 / ν=1 | Full \(\sigma_{\min}\), ν=0 / ν=1 |
|---|---:|---:|---:|---:|
| H±2, each 12 | 2 | 2 | .00946563 / .05460398 | .21704541 / .19008006 |
| H±1, each 12 | 2 | 2 | .00521440 / .02915133 | .22368205 / .18961117 |
| H0 = R2, 12 | 1 | 2 | **0 / 0** | .22604866 / .18924224 |
| R1, 12 | 1 | 2 | **0 / 0** | .35548794 / .30194822 |
| R3, 12 | 1 | 2 | **0 / 0** | .16712416 / .13941997 |
| H, 60 | 2 | 2 | .01927634 / .09275635 | .49542995 / .42564193 |
| R, 36 | 1 | 2 | **0 / 0** | .45321095 / .38265295 |
| Deduplicated union, 84 | 2 | 2 | .01927634 / .09275635 | .63226023 / .54016822 |

Zeros are exact symmetry results; tiny floating residuals are not ranks. Every individual site's full record has complex rank two and scalar record rank one in both settings. All four fixtures are distinct in every site's full phasor. H scalar stacks distinguish all four; R scalar stacks cannot distinguish the exact T+/T−/S45 triple. For example at ν=1, H's scalar norms \(\|Y_{T+}-Y_{T-}\|\) and \(\|Y_{T+}-Y_{S45}\|\) are .09275635 and .06558865, while R's are exactly zero. R's corresponding full norms are .38265295 and .27057650.

This rank difference does not make H universally more sensitive. At the fixed radii the full-record sensitivity decreases outward; that is a result for these controls, not a monotonic theorem under arbitrary retarded interference. Increasing height increases the second scalar singular value from zero here, while changing overall sensitivity. The table reports both effects without optimizing positions.

## 6. Clock, calibration, snapshots and power are different experiments

With a common known clock/calibration, a complex phasor (equivalently a complete period at known nonzero ω) identifies both complex amplitudes wherever Q has rank two. An unknown **common nonzero complex factor** leaves their ratio identifiable: pure travelling states and standing states have distinct projective amplitudes. It removes absolute amplitude, storage calibration and common phase.

Independent unknown scalar gains/clocks at each site destroy H's intersite scalar-phase argument: the change \(h_+/h_-\) can be absorbed site by site. A useful qualification is that the full matrix already has rank two *within one site*. If one unknown factor multiplies all of that site's local channels equally, its within-site amplitude ratio still survives. Independent channel gains/clocks or an unknown frame destroy that guarantee. No hidden channel calibration is supplied to rescue such an experiment.

One instantaneous real snapshot acts on four real unknowns through
\([\Re Q,-\Im Q]\), not Q. One site has at most three real channels and cannot reconstruct arbitrary complex \(a_\pm\). For the complete fixed arrays:

| Stack | Scalar snapshot rank, ν=0 / ν=1 | Full snapshot rank, ν=0 / ν=1 |
|---|---:|---:|
| Every off-height H ring | 2 / 4 | 4 / 4 |
| Every equatorial ring | 1 / 2 | 3 / 4 |
| H / deduplicated union | 2 / 4 | 4 / 4 |
| R | 1 / 2 | 3 / 4 |

At ν=0, instantaneous scalar data involve only the two real spatial coefficients of p. At equator, full data miss one real coefficient of r; these are exact obstructions. At ν=1, distinct retarded phases supply additional quadratures across sites for the *assumed all-time n=1 family*. The smallest nonzero snapshot singular value across the displayed ring/array cases exceeds .005; the finite classifications are far above the stated numerical allowance. This does not create a general instantaneous detector of arbitrary histories or survive independent uncalibrated site clocks.

Power-only summaries lose phase. For both travellers,
\[
|\widehat U_{T+}|^2=|\widehat U_{T-}|^2
 ={g_o^2A_0^2\over2}|H|^2
\]
at **every height, radius and delay**. Their total full-record squared norms also coincide, by orthogonality of \(e_q,e_\perp\). By contrast,
\[
|\widehat U_{S0}|^2=g_o^2A_0^2|H|^2\cos^2\phi,\quad
|\widehat U_{S45}|^2=g_o^2A_0^2|H|^2\cos^2(\phi-\pi/4).
\tag{17}
\]
A standing/travelling power contrast can therefore depend on standing phase and cannot certify direction.

Individual **vector-component** powers have an additional finite-delay effect. For real local projections \(q_j=(B^Te_q)_j,\ t_j=(B^Te_\perp)_j\), the T+ minus T− period-mean-square difference is
\[
g_o^2A_0^2\Re(iS\overline C)\,q_jt_j.
\tag{18}
\]
It vanishes for all components at ν=0, and for equatorial sites with these frames at any ν. At the predeclared H+1:00, ν=1, the differences in \((U,V_1,V_2,V_3)\) are
\((0,-8.21792406\,10^{-5},+8.21792406\,10^{-5},0)\).
This calibrated component contrast is a useful finite result; the sum cancels exactly. It is a mean square of readout units, not an exported power budget or a general phase-retrieval theorem.

No n=1 rank claim reconstructs an arbitrary infinite-dimensional carrier. For source-driven comparisons, equal paired-input histories and equal preparation still produce equal carrier/exterior records. C6 cannot restore an input direction or native J already discarded by the retained source chain. Independent preparation can carry other information; that is a different inverse problem.

## 7. Source-to-carrier-to-exterior causality

For actual zero preparation at \(t_0\), retain C1's characteristic formula; do not step-gate a free eigenwave and call it unforced. Composing it with C6 gives
\[
Y_X(t)={g_o\over8\pi}\sum_{\alpha=\pm}\sum_{\sigma=\pm1}
 \int_\Gamma {ds\over d(s)}
 \int_{t_0}^{\,t-d(s)/c_e}
 b_\alpha\!\left(s-\sigma c_\Gamma[t-d(s)/c_e-\tau]\right) f_\alpha(\tau)
 \begin{pmatrix}1\\ \sigma B^T\hat t(s)\end{pmatrix}d\tau ,
\tag{19}
\]
with an inner integral defined as zero when its upper limit is below \(t_0\), and periodic spatial arguments. This is a symbolic history-to-history composition, not a generated trajectory.

For source support \(S_\alpha\), the first **possible support arrival** is
\[
t_0+\inf_{u\in S_\alpha,\ s\in\Gamma,\ \sigma=\pm}
 \left\{{D_\sigma(u,s)\over c_\Gamma}+{d_X(s)\over c_e}\right\}.
\tag{20}
\]
Later windings add \(mL/c_\Gamma\). When \(c_\Gamma\le c_e\),
\[
{D_\sigma(u,s)\over c_\Gamma}+{d_X(s)\over c_e}
\ge {|\Gamma(s)-\Gamma(u)|+d_X(s)\over c_e}
\ge {d_X(u)\over c_e}.
\]
Choosing s=u and zero carrier distance shows (20) equals
\(t_0+\inf_{u\in S_\alpha}d_X(u)/c_e\).
This uses the distributed source support on Γ, not a contact-centre shortcut or the earlier SRG-04 kernel. If \(c_\Gamma>c_e\), travel along the carrier can in principle improve that direct-support bound; no minimization is performed.

An infimum need not give nonzero measurement at the threshold: a tent vanishes at its support edge, source onset can vanish, the time integral initially has zero length, and scalar/vector projections or opposite characteristics can cancel. r has no direct forcing term, which further cautions against declaring a measured vector onset from the support formula alone. Nonzero preparation and all-time harmonic controls have different prehistories.

## 8. Storage boundary, figure and review record

C6 leaves the single retained law exactly intact:
\[
\dot E_\Gamma=f_+y_++f_-y_-,\qquad y_\alpha=\int b_\alpha p\,ds.
\tag{21}
\]
Neither \(|U|^2+\|V\|^2\) nor a sum over observers is emitted power, a new reservoir, or a debit from E. Passive sampling can add information without changing this balance.

A formal ambient interpretation would prescribe outgoing line-source forcing for \(c_e^{-2}\partial_t^2-\Delta\), with densities \(g_op\) and \(g_or\hat t\), and no added incoming wave. This narrowly explains the adopted kernel form; it does not supply a closed core/carrier/exterior energy theory. The line can be singular on Γ. No near-source energy integral, regularized tube, self-force, receiver load or physical material coupling is claimed. A native reciprocal debit, a physical ambient energy/work account and a receiving-load equation remain **three distinct missing additions**. Background references are retained as supplied attribution; no external survey or project-specific claim is inferred from them.

The [static comparison diagram](figures/exterior_observation.png) preserves all full modules in separate H/R panels, the single local red circle, unchanged quarter-turns and actual placement centrelines. Its matrices show site-indexed differences of analytic phasors at ν=1, not time, trajectories or energy streams. No material connecting strokes are drawn. Exact plotted arrays/vertices and the editable renderer are included.

**Verification:** 52/52 final new named checks pass. One development assertion incorrectly required strict improvement over an attained clearance bound; the correction and original failed run are retained. The final standalone checker is unchanged after its successful run. Prior SRG check counts are retained, never rerun or added. Preservation compares actual HEAD/index/staging and full NUL status outside this attempt, plus admitted inputs and the three consulted original SRG-05 artifacts. It is a bounded byte/status comparison, not an all-filesystem or remote audit. See [preservation](evidence/preservation.json), [source/adoption record](SOURCE_ADOPTION_MAP.json), [check plan](evidence/CHECK_PLAN.json) and [outcomes](evidence/finite_checks.json).

**Disposition: stop for GPT mathematical review and Hilmir's interpretation.** No feedback, optimization, evolution, production edit, commit, push or publication follows from these conditional results.

