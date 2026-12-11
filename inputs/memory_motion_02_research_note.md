# Memory in motion — 02: order, recurrence and relational information

11 December 2026 — preliminary internal mathematical research. No runtime, parameter, geometry or repository changes. This note extends probe 01 using the existing native map, EMA, conditional SRG carrier/observation equations, and ideal logical teleportation. The physical statement “the universe is memory” is a research hypothesis, not a result of these calculations.

## 1. Native phase history with equal full endpoints

Use the same archived `kernel_physics` implementation and parameters as probe 01: epsilon=.05, g=.2, phase_strength=.001, k=(1,1.2208964704604097,6.35310346037241). The positive aligned stationary amplitudes are approximately r=(1.5544678169288182,1.5734211318690434,2.0859399727946366). They satisfy epsilon r_i(k_i-r_i²)+g(sum(r)-3r_i)=0. Common rephasing commutes with the deterministic native map, so the entire family exp(i phi)r is stationary under unforced native updates. The imposed phase changes below are experimental interventions, not autonomous evolution or a physical spin law. On this family the norm and pairwise chirality remain fixed. The cubic product has common-phase weight one, so the existing normalized innovation is +j or -j at ±i r, with j=.836115539817684, and zero at real r.

Both experiments start at real r with EMA m=0, identical counters, and end at real r after 132 native updates. A visits +i r for 60 updates, -i r for 60, then real r for 12; B reverses the two 60-update blocks. The chosen lifted phases are (0,+pi/2,-pi/2,0) and (0,-pi/2,+pi/2,0), so both have zero signed net phase excursion and total absolute excursion 2pi. Equal time, equal multiset of visits, equal full native endpoints; only order differs. This uses a fixed common-phase reference, not an assertion that an absolute quantum global phase is measurable.

Let a=.99 and b=.01. The unchanged EMA m'=a m+b j_n yields:

- After the first block A: j(1-a^60).
- After the second block A: -j(1-a^60)^2.
- After the common real tail A: -j(1-a^60)^2 a^12.
- B has the opposite value, by the sign symmetry of the innovation.

Therefore B-A = 2j(1-a^60)^2 a^12 = .30395873586191424. Actual archived API evaluation: A=-.15197936793095684, B=+.15197936793095684. Endpoint difference norm 9.78e-16, endpoint from initial norm 6.97e-16, maximum difference in the *complete staged Z observation history* 9.86e-32. Final EMA Z difference .3039587358619137. Both end at angular clock position 0 and recorded model time approximately 13.2. Subsequent identical innovations multiply the memory contrast by .99 each update; no permanent-memory claim is made.

### Exact order discrimination and finite precision

For a fixed n, a word s_i in {-1,+1} followed by the same h zero-innovation observations has m=.01 j .99^h sum_i s_i .99^(n-i), with i=1..n. If two distinct equal-length words had the same value in exact arithmetic, .99=99/100 would be a root of a nonzero integer polynomial with coefficients in {-1,0,1} after dividing by the common factors 2*.01*j*.99^h. Factor out any initial power of x. The rational root theorem would require the denominator 100 to divide the leading coefficient ±1, a contradiction. Thus any fixed finite binary word is distinct in exact real arithmetic. This is an injectivity observation about a prescribed ideal signal family, not a robust storage theorem or a novel claim about arbitrary EMA encodings.

Enumerating balanced words (same counts, same endpoint and tail), with chosen minimum memory-value separation >1e-8:

| n | Balanced words | Mutually separated subset | Minimum binary64 positive gap |
|--:|--:|--:|--:|
| 8 | 70 | 70 | 8.67e-8 |
| 12 | 924 | 918 | 4.29e-9 |
| 16 | 12,870 | 12,287 | 1.69e-10 |
| 20 | 184,756 | 144,576 | 1.33e-11 |
| 22 | 705,432 | 379,706 | 1.30e-11 |

Analytic EMA formulas evaluated in binary64 for enumeration; greedy selection on the sorted line gives the maximum cardinality subset for the declared spacing in those evaluated values. This is not a noise experiment or a hardware precision guarantee. The finite range and exponentially contracting differences rule out interpreting exact-real injectivity as practical unbounded memory.

## 2. SRG: genuine generated histories with equal terminal carrier state

Use the fixed circle and site geometry from SRG-06, C1 and C6, and SRG-07's one-circuit envelope h(t)=sin²(pi t/T) on [0,T], zero elsewhere, with T=L/c. R=.5364520971832998, L=3.370627935027785. The same finite tents of width L/32 are used at the original contacts. Illustrative existing delay setting c_e=c=1, source coefficient and observation gain 1; model units, not SI. For each signed direction sigma, let w_sigma=p+sigma*r. Then (partial_t+sigma*c*partial_s)w_sigma=G(s)h(t). The free propagator is translation around the circle, hence its T-step action is identity.

**Positive-only order comparison.** A drives the upper port during the first circuit and the lower during the second; B reverses that order. The two port pulse profiles are the same shapes, both positive, each applied once. Let F_+, F_- be their individual terminal fields after one circuit starting from zero. Linearity and periodicity give A(2T)=F_++F_-=B(2T), exactly. Both start from zero. Reflection s -> L-s maps A to B via p_B(s,t)=p_A(L-s,t), r_B(s,t)=-r_A(L-s,t). Therefore their total stored energy is equal at *every* time. No extension of the original wave law is required. This is a new schedule of prescribed inputs, not autonomous native generation.

C6 retarded outputs at t=2T, ambient (U,V_u,V_z); the u and z components correspond to the relevant fixed site frame at the selected k=00 sites. Numbers are quadrature evaluations, not certified intervals.

| Site / channel | Upper then lower | Lower then upper |
|---|---:|---:|
| R1:00 scalar U | .227967442602547 | .227967442602547 |
| R1:00 directional V_z | .013836151649353 | -.013836151649354 |
| H+1:00 scalar U | .052811675021961 | .049231086266372 |

Equal final carrier energy 2.0441388676036145 in model units. Maximum terminal field difference 4.00e-15 across 2048 samples, checked against the exact one-pulse symmetric solution. The scalar equatorial equality follows from reflection at every time, not numerical coincidence. Spatial quadrature 1024 to 8192 samples confirms the contrasting channels. At zero delay, all C6 outputs at the shared endpoint are exactly equal by construction.

**Cancellation comparison and exact nonzero memory witness.** Let G=b_++b_- be the two nonnegative finite tents. A drives both ports with +h then -h. B drives -h then +h. Both are initially zero and exactly zero after 2T, by linearity and the full-period identity. B=-A throughout: stored energy, pointwise quadratic energy density, pointwise oriented flux and signed source work are identical for the two histories. Integrated oriented flux is zero by reflection/common-envelope symmetry. No negative physical energy is posited; source work during cancellation may be negative. The signed pulse schedule is a new prescribed experiment.

For T <= t <= 2T, the terminal-zero backward characteristic formula for A is

w_sigma(s,t) = integral_0^(2T-t) G(s+sigma*c*v) h(t+v-T) dv.

It is nonnegative. At R1:00, every retarded time at 2T lies strictly between T and 2T since 0<d_min<=d_max<c_e T. Near either source contact G(s)>0, and the integrand is strictly positive on a sufficiently small v interval, so p=(w_++w_-)/2 is strictly positive on a set of nonzero length. The C6 scalar weight 1/d is positive. It follows **exactly** that U_A(2T)>0 and U_B(2T)<0 even though the instantaneous carrier is zero everywhere. The measured values are ±.062358529064834. The corresponding zero-delay output is exactly zero. Forward and independent backward characteristic quadratures agree to 3.45e-15 maximum field error; the first-pulse analytic solution is recovered within 2.23e-15. The numerical terminal energy residual is 1.04e-29, not nonzero exact residual energy.

The delayed U_A decays over the post-cancellation window. At offsets 0,.1,.2,.3,.4,.5,.55 circuits, values are .0623585291,.0395341586,.0198931147,.0066923381,.0008389692,3.595e-10,0. The maximum possible delay at the selected site is .528015 circuit; all retarded samples are in the zero-state period after that bound. This is a passive delay-history observation, not an energetic receiver or physical wave travelling outside the model. The result strengthens the old unrestricted-history W04 witness specifically for prescribed **C1-generated** histories; it does not establish competing histories of the fully coupled RX or T01–T07 system.

## 3. Teleportation: the clock-like accumulation is relational

Use QK22's logical teleportation circuit, but use a Bell pair R,Q0 as the input/reference, and a Bell pair Q1,Q2 for the resource. This is a standalone four-qubit logical calculation, not another execution of the protected geometry backend. At each stage compute the reference-destination joint state for each available classical record and for the record-averaged ensemble. Mutual information I(R:D)=S(R)+S(D)-S(RD), in bits.

| Stage | Conditional mutual information | Unconditional I(R:D) | D alone |
|---|---:|---:|---|
| Before first measurement | 0 | 0 | I/2 |
| First bit recorded | 1 | 0 | I/2 |
| Both bits recorded | 2 | 0 | I/2 |
| Destination corrected | 2 | 2 | I/2 |

All four branches are probability 1/4. The first record identifies a mixture of two orthogonal Bell states, the second a pure Bell state. Corrected reference-destination states equal the initial Bell pair in every branch; the classical record remains but is no longer needed to identify the corrected joint state. No measurement/correction stage can be identified by measuring D alone in this specific experiment. The bits in the classical record are random outcomes, not bits containing the unknown quantum state's amplitudes. No superluminal channel or emergent physical time is implied.

## 4. Synthesis and next mathematical question

Distinguish (i) elapsed update count, (ii) geometry or field change, (iii) order information encoded in state, (iv) past information available through a retarded or conditioned observation. The experiments prove no universal identification among them. Memory can distinguish a history that is invisible to the instantaneous native state or even to another observer's entire observation history. The reference needed to read the memory is part of the description.

A useful next mathematical target is causal rather than passive: in the existing reciprocal carrier/receiver extension, construct equal present native-and-carrier states with distinct *generated* receiver histories, then ask whether the same subsequent forcing gives different native trajectories. A successful witness must show the storage and exact exchange account; W04 alone does not supply it. Do not modify the native kernel or adopt a physical clock.

## Sources and reproduction

- Archived `NORNWEAVE_PREIMAGE.zip`, `character_runtime/kernel_physics/{api,dynamics,z_manifold}.py`; source SHA256 values recorded by the script. Existing fixed TORMENT coefficients as in probe 01. Native time/observer semantics: Atlas 06 and Paper E.
- SRG-EXTERIOR-OBSERVATION-06, 18 October 2026, §§1–2, equations (1)–(4), exact geometry and C6 rule; SRG-SOURCE-TO-EXTERIOR-07, same date, §§1–5, equations (1), (3), (12), (16), (21)–(24); Native Toroidal Recirculation and Diversion 01, proof review, (A3)–(A6); Native Spatial Work Registration 01 GPT review, W04.
- QK22 Observation Extension, 5 December 2026, recorded teleportation and conditional interpretation.
- `memory_motion_probe_02.py` and `memory_motion_probe_02_results.json`. Run `python memory_motion_probe_02.py /path/to/NORNWEAVE_PREIMAGE.zip` using NumPy/SciPy. The script extracts only archived Python kernel files into a temporary directory, runs independent experiments, asserts controls and prints JSON. Initial harness API argument mismatch was corrected before the successful final run. No Windows application or new protected backend validation is asserted.
