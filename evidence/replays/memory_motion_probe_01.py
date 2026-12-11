"""Memory-in-motion preliminary probe, 2026-12-11.
Run using the unchanged kernel_physics directory from NORNWEAVE_PREIMAGE.zip:
extract character_runtime/kernel_physics, then set PYTHONPATH to character_runtime.
Requires NumPy and SciPy. No application modifications.
SRG and logical teleportation are independently reconstructed equations, not
a new runtime integration or execution of the full Quantum Lab.
"""
import numpy as np
from scipy.optimize import root
from kernel_physics import api
from kernel_physics.z_manifold import normalized_cubic
from math import sqrt, log, exp, pi
# Exact stored TORMENT parameter choices (constants_selector.py)
phi=(1+sqrt(5))/2
def tv(x,y): return abs(x/y-y/x)/sqrt(x*y)
k=np.array([tv(sqrt(3),phi),tv(pi,exp(1)),tv(phi,exp(1))]);k=k/k[0]
p=api.Parameters(eps=.05,g=.2,phase_strength=.001,k=tuple(k))
# stationary i*r with all r positive => harmonic sync is zero
r=root(lambda r:p.eps*r*(k-r*r)+p.g*(sum(r)-3*r),np.sqrt(k),tol=1e-12).x
w=1j*r
j=normalized_cubic(w)
print('params',p,'r',r.tolist(),'J',np.prod(r),'j',j)
print('one-step resid',np.linalg.norm(np.array(api.step(api.State(omega=tuple(w),update_index=0),p,topology='triad').omega)-w))
s=api.State(omega=tuple(w),update_index=0); m=api.EMAState(m=0); c=api.Clock(q=0,N=12,t=0,q_step=1); stages=[]; maxerr=0
for n in range(601):
    if n in (0,12,24,60,120,300,600):
        z=api.observe_ema(s.omega,c,api.EMAConfig(lambda_vp=.618,theta_lock=.244,alpha=1,beta=.5),m).z
        zs=api.observe_staged(s.omega,c,api.StagedConfig(lambda_vp=.618,gamma=.577,theta_lock=.244,alpha=1,beta=.5)).z
        estimate=log((j-m.m)/j)/log(.99) if m.m < j else float('nan')
        stages.append([n,c.q,c.t,m.m,z,zs,np.linalg.norm(np.asarray(s.omega)-w),estimate])
    if n!=600:
        s=api.step(s,p,topology='triad'); c=api.advance_clock(c,.1);m=api.advance_ema(s.omega,m)
        maxerr=max(maxerr,np.linalg.norm(np.asarray(s.omega)-w))
print('n q t m z_ema z_staged core_diff inferred_n');print(*stages,sep='\n'); print('max core change',maxerr)
# Same exact native trajectory and clock for phase-separated histories: ordinary preset, not stationary.
seed=api.historical_seed('gate_torus_seed_v1').omega
s1=api.State(omega=seed,update_index=0);s2=api.State(omega=tuple(-x for x in seed),update_index=0)
m1=m2=api.EMAState(m=0);c=api.Clock(q=0,N=12,t=0,q_step=1); errs=np.zeros(3)
for n in range(601):
    z1=api.observe_staged(s1.omega,c,api.StagedConfig(lambda_vp=.618,gamma=.577,theta_lock=.244,alpha=1,beta=.5));z2=api.observe_staged(s2.omega,c,api.StagedConfig(lambda_vp=.618,gamma=.577,theta_lock=.244,alpha=1,beta=.5))
    errs=np.maximum(errs,[np.linalg.norm(np.array(s1.omega)+np.array(s2.omega)),abs(z1.z-z2.z),np.linalg.norm(z1.Z_total-z2.Z_total)])
    if n in (12,24,60,120,300,600): print('twins',n,m1.m,m2.m,m1.m-m2.m)
    if n<600:
        s1=api.step(s1,p,topology='triad');s2=api.step(s2,p,topology='triad');c=api.advance_clock(c,.1);m1=api.advance_ema(s1.omega,m1);m2=api.advance_ema(s2.omega,m2)
print('twin errors',errs)
# QK22's recorded source; logical standard teleportation, independently reconstructed.
theta=.37*pi; phase=.23*pi
psi=np.array([np.cos(theta/2),np.exp(1j*phase)*np.sin(theta/2)])
H=np.array([[1,1],[1,-1]])/sqrt(2);I=np.eye(2);X=np.array([[0,1],[1,0]]); Z=np.diag([1,-1]);Y=np.array([[0,-1j],[1j,0]])
def single(U,k):return np.kron(np.kron(U if k==0 else I,U if k==1 else I),U if k==2 else I)
def cx(v,k,l):
    u=np.zeros_like(v)
    for i in range(8):u[i^((1<<(2-l)) if i&(1<<(2-k)) else 0)]=v[i]
    return u
def measure(v,k,b):
    u=v.copy(); u[[i for i in range(8) if ((i>>(2-k))&1)!=b]]=0;prob=float(np.vdot(u,u).real);return u/sqrt(prob),prob
def rho(v):
    v=v.reshape(4,2);return v.T@v.conj()
def bloch(r):return [float(np.trace(r@op).real) for op in (X,Y,Z)]
def distance(r,s):return np.sum(np.abs(np.linalg.eigvalsh(r-s)))/2
v=np.kron(psi,[1,0,0,0]);v=cx(single(H,1)@v,1,2);v=single(H,0)@cx(v,0,1)
print('source Bloch',bloch(np.outer(psi,psi.conj())))
print('pre',bloch(rho(v)),distance(rho(v),I/2))
v1,p1=measure(v,0,1);v2,p2=measure(v1,1,1)
for label,u in [('first',v1),('second',v2),('corrected',single(Z,2)@single(X,2)@v2)]:print(label,'Bloch',bloch(rho(u)),'purity',np.trace(rho(u)@rho(u)).real,'trace dist from I/2',distance(rho(u),I/2))
print('prob',p1*p2)
# SRG-07 opposite drive (A): normalized L=c=F0=1, as in the report's energy table.
# Same pulse shifted by one circuit; at the common final t=2T, one has
# completed one free period while the other has just switched off.
b=np.sinc(1/32)**2; sg=2/sqrt(7); L=c0=F0=1.; T=L/c0
chi=2*pi*np.arange(4096)/4096
A=-b*F0*sg/c0
p_early=A*np.sin(chi)*np.cos(2*pi); r_early=-A*np.cos(chi)*np.sin(2*pi)
p_late=A*np.sin(chi); r_late=np.zeros_like(chi)
E=L/2*np.mean(p_late**2+r_late**2)
print('SRG common-final endpoint maximum differences',np.max(abs(p_early-p_late)),np.max(abs(r_early-r_late)))
print('SRG final energy, additional source-off gross cut throughput, additional net cut throughput',E,E,0.)
# Unconditional quantum ensemble (all four branches) after both measurements.
ensemble=np.zeros((2,2),complex)
for a in range(2):
    av,ap=measure(v,0,a)
    for bbit in range(2):
        bv,bp=measure(av,1,bbit); ensemble+=ap*bp*rho(bv)
print('Quantum uncorrected ensemble distance from I/2',distance(ensemble,I/2))
