"""Memory in motion 02 (2026-12-11). Independent research; no production changes.
Run: python memory_motion_probe_02.py /path/to/NORNWEAVE_PREIMAGE.zip
Uses actual archived kernel_physics for native and EMA updates; C1/C6 and ideal
logical teleportation are equation-level implementations, not production runs.
Requires numpy, scipy. Prints JSON, with assertions on controls.
"""
import sys, tempfile, zipfile, pathlib, json, itertools, math, hashlib
import numpy as np
from scipy.optimize import root
from numpy.polynomial.legendre import leggauss

archive=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else pathlib.Path(__file__).with_name('NORNWEAVE_PREIMAGE.zip'))
tmp=tempfile.TemporaryDirectory()
with zipfile.ZipFile(archive) as z:
    for name in z.namelist():
        if name.startswith('character_runtime/kernel_physics/') and name.endswith('.py'):
            z.extract(name,tmp.name)
    source_hashes={n:hashlib.sha256(z.read(n)).hexdigest() for n in ('character_runtime/kernel_physics/dynamics.py','character_runtime/kernel_physics/z_manifold.py','character_runtime/kernel_physics/api.py')}
sys.path.insert(0,str(pathlib.Path(tmp.name)/'character_runtime'))
from kernel_physics import api
from kernel_physics.z_manifold import normalized_cubic

# A. Exact closed phase schedules on the positive aligned stationary family.
# Same parameters as probe 01; common phase rotations are explicit experimental
# interventions, not a newly claimed autonomous native trajectory.
P=api.Parameters(eps=.05,g=.2,phase_strength=.001,k=(1.,1.2208964704604097,6.35310346037241))
k=np.array(P.k)
r=root(lambda r:P.eps*r*(k-r*r)+P.g*(sum(r)-3*r),np.sqrt(k),tol=1e-12).x
j=normalized_cubic(1j*r); decay=.99
configs=(api.StagedConfig(lambda_vp=.618,gamma=.577,theta_lock=.244,alpha=1,beta=.5),api.EMAConfig(lambda_vp=.618,theta_lock=.244,alpha=1,beta=.5))
N=60; tail=12

def native_schedule(phases):
    state=api.State(omega=tuple(r.astype(complex)),update_index=0)
    clock=api.Clock(q=0,N=12,t=0,q_step=1); memory=api.EMAState(m=0); previous=1+0j
    trace=[]
    for ph in phases:
        # Exact phase factors 1, +i, -i. All kicks are declared, and the next
        # native step + EMA use the unchanged archived implementation.
        w=np.asarray(state.omega)*(ph/previous)
        state=api.step(api.State(omega=tuple(w),update_index=state.update_index),P,topology='triad')
        clock=api.advance_clock(clock,.1); memory=api.advance_ema(state.omega,memory)
        s=api.observe_staged(state.omega,clock,configs[0]); e=api.observe_ema(state.omega,clock,configs[1],memory)
        trace.append((np.array(state.omega),memory.m,s.Z_total,e.z))
        previous=ph
    return state,clock,memory,trace
A=native_schedule([1j]*N+[-1j]*N+[1]*tail)
B=native_schedule([-1j]*N+[1j]*N+[1]*tail)
a_mem,b_mem=A[2].m,B[2].m
pred=j*(1-decay**N)**2*decay**tail
core_err=float(np.linalg.norm(np.array(A[0].omega)-np.array(B[0].omega)))
obs_err=float(max(np.linalg.norm(a[2]-b[2]) for a,b in zip(A[3],B[3])))
assert core_err<1e-12 and obs_err<1e-12 and abs(a_mem+pred)<1e-13 and abs(b_mem-pred)<1e-13
native={'r':r.tolist(),'normalized_cubic':j,'phase_blocks':[N,N,tail],'elapsed_updates':A[0].update_index,'clock_q':A[1].q,'model_t':A[1].t,'memory_plus_then_minus':a_mem,'memory_minus_then_plus':b_mem,'difference':b_mem-a_mem,'analytic_difference':2*pred,'core_endpoint_difference_norm':core_err,'core_endpoint_from_start':float(np.linalg.norm(np.array(A[0].omega)-r)),'max_staged_Z_difference_all_updates':obs_err,'ema_z_difference_at_end':float(B[3][-1][3]-A[3][-1][3]),'absolute_external_phase_travel_each_rad':2*math.pi,'signed_external_phase_travel_each_rad':0.0,'additional_common_tail':[{'n':n,'analytic_remaining_contrast':2*pred*decay**n} for n in (0,12,60,120,300,600,1000,2000)]}

# B. How much order survives? Balanced +/- histories, followed by identical
# 12-step zero-innovation tail. Distinct words are exact in ideal rational
# arithmetic by the rational-root argument in the accompanying note.
# Numerical calculations are about finite resolution, not exact-real capacity.
resolution=1e-8  # declared minimum separation, not measurement calibration
capacity=[]
for n in (8,12,16,20,22):
    w=decay**np.arange(n-1,-1,-1)
    combos=np.array(list(itertools.combinations(range(n),n//2)),dtype=np.int16)
    values=(.01*j*decay**tail)*(2*w[combos].sum(axis=1)-w.sum())
    values.sort(); gaps=np.diff(values)
    # Greedy maximum cardinality subset with spacing > resolution on real line.
    count=1; last=values[0]
    for v in values[1:]:
        if v-last>resolution:
            count+=1;last=v
    capacity.append({'word_length':n,'balanced_words':len(values),'binary64_distinct_analytic_evaluations':int(1+np.count_nonzero(gaps>0)),'min_positive_gap':float(np.min(gaps[gaps>0])),'range':float(values[-1]-values[0]),'resolvable_subset_spacing_gt_1e-8':count,'fraction':count/len(values)})

# C. C1/C6: two exact signed-pulse loops from rest, using the SRG-06 circle,
# SRG-07 common pulse and finite tents. c=ce=F0=go=1 in model units. Both ports
# receive +h then -h in A and the opposite in B. The negative whole pulse is
# our declared experimental input. All geometry and wave/observation laws stay.
K=math.sqrt(3)/12+math.sqrt(6)/4
R=math.sqrt(7)/2*K/(1+math.sqrt(3)/2);L=2*math.pi*R;c=ce=1.;T=L/c
th=math.atan(2/math.sqrt(3));centres=[L/2-R*th,L/2+R*th];width=L/32
# Integrate exact piecewise-linear tents times sinusoidal envelope over each
# support piece with Gauss-Legendre quadrature. No propagation discretization.
nodes,weights=leggauss(12)
def piece_integral(offset,velocity,lo,hi,phase_origin,ports=centres):
    # integrates G(offset+velocity*v) sin^2(pi*(v-phase_origin[ix,None])/T) dv
    # lo/hi arrays; velocity = +/-c; G is sum of two unit-normalized tents.
    offset,lo,hi,phase_origin=np.broadcast_arrays(offset,lo,hi,phase_origin)
    out=np.zeros_like(offset,dtype=float)
    for center in ports:
        for winding in range(-5,6):
            loc=center+winding*L
            for left,right in ((loc-width,loc),(loc,loc+width)):
                a=(left-offset)/velocity;b=(right-offset)/velocity
                aa=np.maximum(lo,np.minimum(a,b));bb=np.minimum(hi,np.maximum(a,b))
                half=np.maximum(0,bb-aa)/2;mid=aa+half
                ix=half>0
                if not np.any(ix):continue
                v=mid[ix,None]+half[ix,None]*nodes
                s=offset[ix,None]+velocity*v
                g=np.maximum(0,1-np.abs(s-loc)/width)/width
                h=np.sin(math.pi*(v-phase_origin[ix,None])/T)**2
                out[ix]+=half[ix]*((g*h)@weights)
    return out

def wave_forward(s,t):
    s,t=np.broadcast_arrays(s,t)
    vals=[]
    for sig in (1,-1):
        val=np.zeros_like(s)
        for start,polarity in ((0,1),(T,-1)):
            hi=np.maximum(0,np.minimum(T,t-start))
            val+=polarity*piece_integral(s-sig*c*(t-start),sig*c,np.zeros_like(s),hi,0.)
        vals.append(val)
    return (vals[0]+vals[1])/2,(vals[0]-vals[1])/2

def wave_backward(s,t):
    # For t in [T,2T] the terminal-zero backward characteristic formula
    # integrates the negative second pulse with the opposite sign. For t>=2T,
    # field is exactly zero. This is independent of the forward cancellation.
    s,t=np.broadcast_arrays(s,t)
    remain=np.maximum(0,2*T-t)
    if np.max(remain)>T+1e-12:raise ValueError('outside terminal segment')
    vals=[piece_integral(s,sig*c,np.zeros_like(s),remain,remain) for sig in (1,-1)]
    return (vals[0]+vals[1])/2,(vals[0]-vals[1])/2

# R1:00 = O+2u, original equatorial nearest-radius centre; c_e=c as in SRG06.
def carrier_site(n):
    chi=np.arange(n)*2*math.pi/n;s=R*chi
    d=np.sqrt((2-K-R*np.cos(chi))**2+(R*np.sin(chi))**2)
    return s,chi,d
s,chi,d=carrier_site(2048)
p0,r0=wave_forward(s,0.);p1,r1=wave_forward(s,T);pf,rf=wave_forward(s,2*T)
expected=1+np.sinc(1/32)**2*math.sqrt(3/7)*np.cos(chi)
assert max(np.max(abs(p0)),np.max(abs(r0)))==0
assert np.max(abs(p1-expected))<3e-12 and np.max(abs(r1))<3e-12
assert max(np.max(abs(pf)),np.max(abs(rf)))<4e-12
assert d.max()/ce<T
E_mid=float(L/2*np.mean(p1*p1+r1*r1));E_final=float(L/2*np.mean(pf*pf+rf*rf))
# At t=2T, exact zero carrier everywhere but retarded output is nonzero.
convergence=[]
for n in (256,512,1024,2048,4096,8192):
    s,chi,d=carrier_site(n);time=2*T-d/ce
    p,rr=wave_forward(s,time);pb,rb=wave_backward(s,time)
    u=float(L/(4*math.pi)*np.mean(p/d))
    ub=float(L/(4*math.pi)*np.mean(pb/d))
    convergence.append({'space_samples':n,'U_A':u,'U_B':-u,'backward_U_A':ub,'forward_backward_max_field_error':float(max(np.max(abs(p-pb)),np.max(abs(rr-rb)))),'min_retarded_p':float(np.min(pb))})
assert convergence[-1]['U_A']>0 and convergence[-1]['forward_backward_max_field_error']<1e-11
assert abs(convergence[-1]['U_A']-convergence[-2]['U_A'])<2e-8
s,chi,d=carrier_site(4096)
echo=[]
for f in (0,.1,.2,.3,.4,.5,.55,.6,1.):
    p,rr=wave_backward(s,2*T+f*T-d/ce)
    echo.append({'offset_in_circuits':f,'U_A':float(L/(4*math.pi)*np.mean(p/d))})
srg={'R':R,'L':L,'T':T,'site':'R1:00','c':c,'c_e':ce,'d_min':float(d.min()),'d_max':float(d.max()),'max_delay_in_circuits':float(d.max()/ce/T),'energy_after_first_pulse':E_mid,'energy_final_numeric':E_final,'terminal_field_max_abs':float(max(np.max(abs(pf)),np.max(abs(rf)))),'pulse_1_formula_max_error':float(np.max(abs(p1-expected))),'U_zero_delay_at_end_numeric':float(L/(4*math.pi)*np.mean(pf/ carrier_site(2048)[2])),'convergence':convergence,'post_cancellation_echo':echo}

# E. Positive-only port order. Same two source pulses, same duration, no
# negative forcing. Reflection swaps complete histories and preserves E(t).
def ordered_wave(s,t,order):
    s,t=np.broadcast_arrays(s,t)
    vals=[]
    for sig in (1,-1):
        val=np.zeros_like(s)
        for idx,port in enumerate(order):
            start=idx*T
            hi=np.maximum(0,np.minimum(T,t-start))
            val+=piece_integral(s-sig*c*(t-start),sig*c,np.zeros_like(s),hi,0.,ports=[centres[port]])
        vals.append(val)
    return (vals[0]+vals[1])/2,(vals[0]-vals[1])/2

def full_site(n,radius,height):
    chi=np.arange(n)*2*math.pi/n;s=R*chi
    d=np.sqrt((radius-K-R*np.cos(chi))**2+(height-R*np.sin(chi))**2)
    a,b=ordered_wave(s,2*T-d/ce,(0,1));aa,bb=ordered_wave(s,2*T-d/ce,(1,0))
    rows=[]
    for p,r in ((a,b),(aa,bb)):
        rows.append([float(L/(4*math.pi)*np.mean(v/d)) for v in (p,-r*np.sin(chi),r*np.cos(chi))])
    return rows
s,chi,d=carrier_site(2048)
a,b=ordered_wave(s,2*T,(0,1));aa,bb=ordered_wave(s,2*T,(1,0))
port_err=float(max(np.max(abs(a-aa)),np.max(abs(b-bb))))
assert port_err<1e-11 and np.max(abs(a-expected))<1e-11 and np.max(abs(b))<1e-11
# (U, V_u, V_z), v-axis zero for the selected circle. Reflection forces
# U and V_u equality at equatorial site; V_z can retain order.
positive_rows=[]
for n in (1024,2048,4096,8192):
    equator=full_site(n,2,0);offheight=full_site(n,3,K/(1+math.sqrt(3)/2))
    positive_rows.append({'n':n,'equatorial_R1_00':equator,'offheight_Hplus1_00':offheight})
q=positive_rows[-1];assert abs(q['equatorial_R1_00'][0][0]-q['equatorial_R1_00'][1][0])<1e-12
assert abs(q['equatorial_R1_00'][0][2]-q['equatorial_R1_00'][1][2])>1e-6
assert abs(q['offheight_Hplus1_00'][0][0]-q['offheight_Hplus1_00'][1][0])>1e-6
positive={'terminal_carrier_error':port_err,'terminal_energy':float(L/2*np.mean(a*a+b*b)),'site_convergence':positive_rows}

# D. Ideal teleportation with a reference qubit. Bell input R-Q0 and Bell pair
# Q1-Q2; register ordering (R,Q0,Q1,Q2). No new protected backend claim.
I=np.eye(2);H=np.array([[1,1],[1,-1]])/math.sqrt(2);X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1]);bell=np.array([1,0,0,1],complex)/math.sqrt(2)
def single(v,U,k):
    A=np.array([[1.]])
    for i in range(4):A=np.kron(A,U if i==k else I)
    return A@v

def cx(v,k,l):
    out=np.zeros_like(v)
    for i in range(16):out[i^((1<<(3-l)) if i&(1<<(3-k)) else 0)]=v[i]
    return out

def select(v,k,bit):
    u=v.copy();u[[i for i in range(16) if ((i>>(3-k))&1)!=bit]]=0
    prob=float(np.vdot(u,u).real);return u/math.sqrt(prob),prob

def reduced(v,keep):
    gone=[i for i in range(4) if i not in keep]
    a=v.reshape((2,)*4).transpose(tuple(keep)+tuple(gone)).reshape(2**len(keep),-1)
    return a@a.conj().T

def entropy(rho):
    e=np.linalg.eigvalsh(rho);e=e[e>1e-14];return float(-np.sum(e*np.log2(e)))

def rd_metrics(rho):
    a=rho.reshape(2,2,2,2);r=np.trace(a,axis1=1,axis2=3);d=np.trace(a,axis1=0,axis2=2)
    return {'I_R_D_bits':entropy(r)+entropy(d)-entropy(rho),'S_RD_bits':entropy(rho),'D_from_I_over_2':float(np.linalg.norm(d-I/2))}

v=np.kron(bell,bell);v=single(cx(v,1,2),H,1)
before=reduced(v,[0,3]);first=[];both=[];corr=[];prob=[]
for a in (0,1):
    v1,pa=select(v,1,a);first.append((pa,reduced(v1,[0,3])))
    for b in (0,1):
        v2,pb=select(v1,2,b);p=pa*pb;prob.append(p);both.append((p,reduced(v2,[0,3])))
        vc=single(v2,X,3) if b else v2;vc=single(vc,Z,3) if a else vc
        corr.append((p,reduced(vc,[0,3])))

def summary(states):
    avg=sum(p*r for p,r in states)
    return {'conditional_I_R_D_bits':sum(p*rd_metrics(r)['I_R_D_bits'] for p,r in states),'unconditional_I_R_D_bits':rd_metrics(avg)['I_R_D_bits'],'max_local_D_difference_from_I_over_2':max(rd_metrics(r)['D_from_I_over_2'] for p,r in states),'record_entropy_bits':-sum(p*math.log2(p) for p,r in states)}
quantum={'before':summary([(1.,before)]),'one_bit':summary(first),'two_bits':summary(both),'corrected':summary(corr),'branch_probabilities':prob,'corrected_reference_destination_max_error':max(float(np.linalg.norm(r-np.outer(bell,bell.conj()))) for p,r in corr)}
assert quantum['corrected_reference_destination_max_error']<1e-12
for name,cond,unc in [('before',0,0),('one_bit',1,0),('two_bits',2,0),('corrected',2,2)]:
    assert abs(quantum[name]['conditional_I_R_D_bits']-cond)<1e-12
    assert abs(quantum[name]['unconditional_I_R_D_bits']-unc)<1e-12
    assert quantum[name]['max_local_D_difference_from_I_over_2']<1e-12

print(json.dumps({'source_hashes':source_hashes,'native_order':native,'finite_resolution':capacity,'srg_cancelled_history':srg,'srg_positive_order':positive,'teleport_reference':quantum},indent=2))
