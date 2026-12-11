"""Independent real orthonormal Fourier-Galerkin RX; no prescribed IVP drive.

Coordinates a,b,z, p[mean,cos(1..N),sin(1..N)], r[same].
All stock weights and c=G=eta_N=eta_R=1. Actual normalized finite tents.
"""
from pathlib import Path
import sys,json,time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eig,expm
from scipy.optimize import minimize_scalar,brentq
from scipy.signal import find_peaks
from threadpoolctl import threadpool_limits
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'inputs'))
import memory_motion_probe_05 as ref
L=ref.L; T=L; P=2*L; K=ref.K; e=ref.e1
def cross(a,b):
    return np.array([a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]])
def cm(a):
    return np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
class RX:
    def __init__(self,N):
        self.N=N; self.M=1+2*N; self.dim=8+2*self.M
        n=np.arange(1,N+1);self.kn=2*np.pi*n/L
        amp=np.sqrt(2/L)*np.sinc(n/32)**2
        self.B=np.vstack([np.ones(2)/np.sqrt(L),amp[:,None]*np.cos(self.kn[:,None]*ref.centers),amp[:,None]*np.sin(self.kn[:,None]*ref.centers)])
        self.C=K.T@self.B.T
    def ds(self,x):
        return np.concatenate([np.zeros_like(x[:1]),self.kn.reshape((-1,)+(1,)*(x.ndim-1))*x[1+self.N:],-self.kn.reshape((-1,)+(1,)*(x.ndim-1))*x[1:1+self.N]])
    def unpack(self,x):return x[:3],x[3:6],x[6:8],x[8:8+self.M],x[8+self.M:]
    def pack(self,O,z,p=None,r=None):return np.r_[O.real,O.imag,z,np.zeros(self.M) if p is None else p,np.zeros(self.M) if r is None else r]
    def rhs(self,t,x):
        a,b,z,p,r=self.unpack(x); y=self.B.T@p;u=K.T@y
        return np.r_[.5*cross(u,b),-.5*cross(u,a),y,-self.ds(r)+self.B@(K@cross(a,b)-z),-self.ds(p)]
    def tangent(self,x,V):
        a,b,z,p,r=self.unpack(x);da,db,dz,dp,dr=self.unpack(V);u=self.C@p;du=self.C@dp
        return np.concatenate([.5*(cm(u)@db-cm(b)@du),-.5*cm(u)@da+.5*cm(a)@du,self.B.T@dp,-self.ds(dr)+self.B@(K@(-cm(b)@da+cm(a)@db)-dz),-self.ds(dp)])
    def stocks(self,x):
        a,b,z,p,r=self.unpack(x);return np.array([np.sum(a*a+b*b,axis=0)/2,np.sum(p*p+r*r,axis=0)/2,np.sum(z*z,axis=0)/2])
    def invariants(self,x):
        a,b,z,p,r=self.unpack(x);O=a+1j*b
        return np.array([np.sum(x*x,axis=0)/2,np.sum(O*O,axis=0).real,np.sum(O*O,axis=0).imag,np.sum(a*a+b*b,axis=0)-2*np.abs(e@O)**2])
    def realcoef(self,hat):
        N=self.N;return np.r_[np.sqrt(L)*hat[N].real,np.sqrt(2*L)*hat[N+1:].real,-np.sqrt(2*L)*hat[N+1:].imag]
    def orbit(self,bal,t):
        js=np.arange(1,2*bal['H'],2); w=js*ref.nu;zc=np.array(bal['z_coeff']);qc=np.array(bal['q_coeff'])
        Z=np.cos(w*t)@zc; O=np.sqrt(bal['A2'])*(np.cosh(ref.k*Z/2)*ref.e1-1j*np.sinh(ref.k*Z/2)*ref.e2)
        ns=np.arange(-self.N,self.N+1);kn=2*np.pi*ns/L
        bh=np.sinc(ns[:,None]/32)**2*np.exp(-1j*kn[:,None]*ref.centers)/L@ref.v
        den=w[:,None]**2-kn[None,:]**2
        p=np.sin(w*t)@((w*qc)[:,None]*bh/den)
        r=np.cos(w*t)@(1j*kn*qc[:,None]*bh/den)
        return self.pack(O,Z*ref.v,self.realcoef(p),self.realcoef(r))
def save(name,obj):
    (ROOT/'evidence'/name).write_text(json.dumps(obj,indent=2));print(name,flush=True)
def finite_balance(N,amplitude):
    original=ref.S
    try:
        ref.S=lambda j:ref.spectral_S(j,N)
        return ref.balance(amplitude,32)
    finally:ref.S=original
def floquet(N,amplitude,rtol=2e-10,finite=False):
    rx=RX(N);bal=finite_balance(N,amplitude) if finite else ref.balance(amplitude,32);x0=rx.orbit(bal,0);d=rx.dim
    def rhs(t,q):
        x=q[:d];V=q[d:].reshape(d,d)
        return np.r_[rx.rhs(t,x),rx.tangent(x,V).ravel()]
    start=time.monotonic();sol=solve_ivp(rhs,(0,P),np.r_[x0,np.eye(d).ravel()],method='DOP853',rtol=rtol,atol=rtol/100)
    assert sol.success
    xf=sol.y[:d,-1]; M=sol.y[d:,-1].reshape(d,d)
    vals,left,right=eig(M,left=True,right=True);order=np.argsort(-np.abs(vals))
    cond=np.array([np.linalg.norm(left[:,i])*np.linalg.norm(right[:,i])/abs(np.vdot(left[:,i],right[:,i])) for i in range(d)])
    resid=np.linalg.norm(M@right-right*vals,axis=0)/np.linalg.norm(M,2)
    f0=rx.rhs(0,x0);phase=np.r_[-x0[3:6],x0[:3],np.zeros(d-6)]
    result=dict(N=N,amplitude=amplitude,finite_balance=finite,D=bal['A2'],rtol=rtol,atol=rtol/100,dimension=d,period=P,elapsed=time.monotonic()-start,
        orbit_defect=float(np.linalg.norm(xf-x0)),invariant_residual=float(np.max(abs(rx.invariants(xf)-rx.invariants(x0)))),
        trace_jacobian=float(np.trace(rx.tangent(x0,np.eye(d)))),log_abs_det=float(np.linalg.slogdet(M)[1]),
        time_neutral_residual=float(np.linalg.norm(M@f0-f0)/np.linalg.norm(f0)),phase_neutral_residual=float(np.linalg.norm(M@phase-phase)/np.linalg.norm(phase)),
        max_modulus=float(max(abs(vals))),max_eigen_residual=float(max(resid)),
        eigenvalues=[[float(vals[i].real),float(vals[i].imag)] for i in order],condition_numbers=cond[order].tolist())
    np.savez_compressed(ROOT/'evidence'/f'floquet_N{N}_a{amplitude}_tol{rtol}_finite{finite}.npz',monodromy=M,eigenvalues=vals,eigenvectors=right,initial=x0,final=xf)
    return result
def nonlinear(N=64,amplitude=.4,eps=1e-3):
    rx=RX(N);bal=finite_balance(N,amplitude);base=rx.orbit(bal,0);a,b,z,p,r=rx.unpack(base);out=[]
    phases=np.linspace(0,P,513)[:-1]; orbit=np.array([rx.orbit(bal,t) for t in phases]);norms=np.sum(orbit*orbit,axis=1)
    for kind in ['symmetric_carrier','antisymmetric_carrier','receiver_offset','native_offset','common_phase']:
        x=base.copy();aa,bb,zz,pp,rr=rx.unpack(x)
        if kind in ['symmetric_carrier','antisymmetric_carrier']:
            ix=0 if kind=='symmetric_carrier' else rx.N+1
            pp[ix]=np.sin(eps)*np.linalg.norm(r);rr*=np.cos(eps)
        elif kind=='receiver_offset':
            zz+=eps*ref.v;rr*=np.sqrt((np.dot(r,r)+np.dot(z,z)-np.dot(zz,zz))/np.dot(r,r))
        elif kind=='native_offset':
            Z=ref.v@z+eps;O=np.sqrt(bal['A2'])*(np.cosh(ref.k*Z/2)*ref.e1-1j*np.sinh(ref.k*Z/2)*ref.e2)
            aa[:]=O.real;bb[:]=O.imag;rr*=np.sqrt((np.dot(r,r)+np.dot(a,a)+np.dot(b,b)-np.vdot(O,O).real)/np.dot(r,r))
        else:
            O=(a+1j*b)*np.exp(1j*eps);aa[:]=O.real;bb[:]=O.imag
        ts=np.linspace(0,20*P,401);sol=solve_ivp(rx.rhs,(0,ts[-1]),x,method='DOP853',rtol=2e-11,atol=2e-13,t_eval=ts)
        assert sol.success;dist=[]
        for xx in sol.y.T:
            idx=np.argmin(norms-2*orbit@xx)
            res=minimize_scalar(lambda t:np.linalg.norm(xx-rx.orbit(bal,t)),bounds=(phases[idx]-P/512,phases[idx]+P/512),method='bounded')
            dist.append(res.fun)
        inv=rx.invariants(sol.y);y=rx.B.T@sol.y[8:8+rx.M];area=np.trapezoid((sol.y[6]*y[1]-sol.y[7]*y[0])/2,ts)
        out.append(dict(kind=kind,eps=eps,initial_invariant_difference=(rx.invariants(x)-rx.invariants(base)).tolist(),max_invariant_drift=np.max(abs(inv-inv[:,0,None]),axis=1).tolist(),initial_orbital_distance=float(dist[0]),max_orbital_distance=float(max(dist)),final_orbital_distance=float(dist[-1]),signed_area=float(area)))
        np.savez_compressed(ROOT/'evidence'/f'perturb_{kind}_N{N}.npz',t=ts,state=sol.y,orbital_distance=dist,initial=x)
    return dict(N=N,amplitude=amplitude,period=P,periods=20,rtol=2e-11,atol=2e-13,runs=out)
def launch(name,N=32,circuits=60,rtol=2e-10):
    rx=RX(N);bal=ref.balance(.4,32);D=bal['A2'];prepared=rx.orbit(bal,0);H=np.sum(prepared*prepared)/2
    delta=np.arccosh(2*H/D)/ref.k
    if name=='dark':O=np.sqrt(2*H)*ref.e1
    elif name=='old_unloaded':O=prepared[:3]+1j*prepared[3:6]
    elif name=='matched_offset':O=np.sqrt(D)*(np.cosh(ref.k*delta/2)*ref.e1-1j*np.sinh(ref.k*delta/2)*ref.e2)
    else:O=np.array([1,np.exp(1j*float(name.split('_')[1])),1])
    x0=rx.pack(O,np.zeros(2));stop=circuits*T;ts=np.linspace(0,stop,circuits*128+1)
    sol=solve_ivp(rx.rhs,(0,stop),x0,method='DOP853',rtol=rtol,atol=rtol/100,dense_output=True)
    assert sol.success
    xs=sol.sol(ts); hs=rx.stocks(xs); inv=rx.invariants(xs);dist=np.linalg.norm(xs-x0[:,None],axis=0)/np.linalg.norm(x0)
    peaks=find_peaks(-dist)[0];peaks=peaks[ts[peaks]>T]
    records=[]
    for ix in sorted(peaks,key=lambda i:dist[i])[:8]:
        res=minimize_scalar(lambda t:np.linalg.norm(sol.sol(t)-x0)/np.linalg.norm(x0),bounds=(ts[ix-1],ts[ix+1]),method='bounded',options={'xatol':1e-10})
        a,b,z,p,r=rx.unpack(sol.sol(res.x)); records.append(dict(time=float(res.x),circuits=float(res.x/T),relative_full_return=float(res.fun),native=float(np.linalg.norm(a+1j*b-O)),receiver=float(np.linalg.norm(z)),carrier=float(np.linalg.norm(np.r_[p,r]))))
    spectra={}
    for label,signal in [('native_imag_e2',ref.e2@xs[3:6]),('receiver_symmetric',ref.v@xs[6:8]),('receiver_antisymmetric',np.array([1,-1])@xs[6:8]/np.sqrt(2)),('native_stock',hs[0]),('carrier_stock',hs[1]),('receiver_stock',hs[2]),('carrier_mean',xs[8])]:
        yy=signal-signal.mean(); ft=abs(np.fft.rfft(yy*np.hanning(len(yy))))
        freq=np.fft.rfftfreq(len(yy),ts[1]-ts[0]);pp=find_peaks(ft)[0];pp=sorted(pp,key=lambda i:-ft[i])[:6]
        spectra[label]=[dict(frequency=float(freq[i]),period=float(1/freq[i]),period_over_T=float(1/freq[i]/T),amplitude=float(ft[i]*4/len(yy))) for i in pp if freq[i]>0]
    y=rx.B.T@xs[8:8+rx.M];area=np.trapezoid((xs[6]*y[1]-xs[7]*y[0])/2,ts)
    # C in the reflection sector: components in its fixed boost plane.
    Z=ref.v@xs[6:8];Oall=xs[:3]+1j*xs[3:6];aa=ref.e1@Oall;bb=ref.e2@Oall
    C1=np.cosh(ref.k*Z/2)*aa-1j*np.sinh(ref.k*Z/2)*bb
    C2=np.cosh(ref.k*Z/2)*bb+1j*np.sinh(ref.k*Z/2)*aa
    result=dict(name=name,N=N,horizon=stop,circuits=circuits,rtol=rtol,atol=rtol/100,initial_native_real=O.real.tolist(),initial_native_imag=O.imag.tolist(),initial_invariants=inv[:,0].tolist(),max_invariant_residual=np.max(abs(inv-inv[:,0,None]),axis=1).tolist(),min_relative_return_after_T=float(min(dist[ts>T])),best_returns=records,spectra=spectra,receiver_signed_area=float(area),external_stock_range=[float(min(hs[1]+hs[2])),float(max(hs[1]+hs[2]))],delta=float(delta) if name=='matched_offset' else None,sector_C_residual=float(max(np.max(abs(C1-C1[0])),np.max(abs(C2-C2[0])))) if name in ['dark','old_unloaded','matched_offset'] else None)
    np.savez_compressed(ROOT/'evidence'/f'launch_{name}_N{N}_{circuits}T.npz',t=ts,state=xs,stocks=hs,relative_return=dist)
    return result
def basic():
    rx=RX(16);rng=np.random.default_rng(6);x=rng.normal(size=rx.dim);v=rng.normal(size=rx.dim);h=1e-6
    J=rx.tangent(x,np.eye(rx.dim));err=np.linalg.norm((rx.rhs(0,x+h*v)-rx.rhs(0,x-h*v))/(2*h)-J@v)/np.linalg.norm(J@v)
    assert err<1e-8
    b=ref.balance(.4,32);p=rx.orbit(b,0);rate=rx.rhs(0,p);diff=(rx.orbit(b,h)-rx.orbit(b,-h))/(2*h)
    result=dict(jacobian_relative_fd_error=float(err),divergence=float(np.trace(J)),power=float(x@rx.rhs(0,x)),analytic_orbit_rhs_defect_N16=float(np.linalg.norm(rate-diff)))
    save('solver_checks.json',result)
if __name__=='__main__':
    with threadpool_limits(limits=1):
        mode=sys.argv[1] if len(sys.argv)>1 else 'basic'
        if mode=='basic':basic()
        elif mode in ['floquet','floquet_finite']:
            N=int(sys.argv[2]);a=float(sys.argv[3]);tol=float(sys.argv[4]) if len(sys.argv)>4 else 2e-10
            finite=mode=='floquet_finite'
            save(f'floquet_N{N}_a{a}_tol{tol}_finite{finite}.json',floquet(N,a,tol,finite))
        elif mode=='nonlinear':save('nonlinear_perturbations.json',nonlinear())
        elif mode=='launch':
            name=sys.argv[2];N=int(sys.argv[3]);horizon=int(sys.argv[4]);tol=float(sys.argv[5]) if len(sys.argv)>5 else 2e-10
            save(f'launch_{name}_N{N}_{horizon}T.json',launch(name,N,horizon,tol))
