"""Memory in motion 05. Nonlinear periodic solutions of the unchanged RX model.
Analytical construction in companion note; solves odd harmonic balance and
replays the full two-port Fourier-Galerkin equations independently.
Unit exchange coefficients, fixed yaw pi/4 and original carrier/tents.
No native F jumps or added transport channels. No production modifications.
Run with OPENBLAS_NUM_THREADS=1 python memory_motion_probe_05.py.
"""
import math, json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.optimize import root
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from threadpoolctl import threadpool_limits

R=math.sqrt(7)/2*(math.sqrt(3)/12+math.sqrt(6)/4)/(1+math.sqrt(3)/2)
L=2*math.pi*R; T=L; eps=L/32; d=2*R*math.atan(2/math.sqrt(3)); nu=math.pi/L; period=2*T
centers=np.array([L/2-d/2,L/2+d/2]); theta_g=math.atan(2/math.sqrt(3))
K=np.array([[math.sqrt(2),math.sqrt(2),math.sqrt(3)],[math.sqrt(2),math.sqrt(2),-math.sqrt(3)]])/math.sqrt(7)
v=np.ones(2)/math.sqrt(2); kvec=K.T@v; k=np.linalg.norm(kvec); axis=kvec/k
e1=np.array([1.,-1.,0.])/math.sqrt(2); e2=np.cross(axis,e1)
assert np.allclose(K@axis,k*v) and np.allclose(np.cross(e1,e2),axis)

def S(j):
    """Exact Green formula evaluated by Gauss quadrature over the two cubics."""
    j=np.atleast_1d(j); freq=j*nu
    nodes,weights=roots_legendre(96); x=(1+nodes)/2; wt=weights/2
    selfpart=(np.sin(freq[:,None]*eps*x)@(wt*(2/3-x*x+x**3/2)) + np.sin(freq[:,None]*eps*(x+1))@(wt*((1-x)**3/6)))/freq
    cross=np.sin(freq*d)*np.sinc(freq*eps/(2*np.pi))**4/(2*freq)
    return selfpart+cross
s1=S([1])[0]; linA2=(1/s1-1)*2/k**2

def spectral_S(j,N=16384):
    ns=np.arange(-N,N+1); kn=2*np.pi*ns/L
    B=np.sinc(ns[:,None]/32)**2*np.exp(-1j*kn[:,None]*centers)/L
    Bv=B@v
    return (L*abs(Bv)**2/( (np.atleast_1d(j)[:,None]*nu)**2-kn**2)).sum(axis=1)

# Fixed period 2*T; A^2 selected from fundamental-amplitude solvability,
# not a fit to a physical time. Only existing initial native invariant varies.

# Exact rational checks for the conservative contraction estimates (see note).
def rational_checks():
    # Radical bounds used in R. Squaring verifies each rational enclosure.
    radicals={3:(Q(173205,100000),Q(173206,100000)),6:(Q(244948,100000),Q(244949,100000)),7:(Q(264575,100000),Q(264576,100000))}
    for n,(l,h) in radicals.items():assert l*l<n<h*h
    (l3,h3),(l6,h6),(l7,h7)=[radicals[i] for i in (3,6,7)]
    rlo=l7/2*(l3/12+l6/4)/(1+h3/2); rhi=h7/2*(h3/12+h6/4)/(1+l3/2)
    assert Q(535,1000)<rlo<rhi<Q(538,1000)
    ehi=Q(22,7)*Q(538,1000)/16; assert ehi<Q(106,1000)
    # sin(j theta) exactly equals n_j*sqrt(7)/d_j, from the binomial expansion.
    # Independently evaluate (sqrt(3)+2i)^j using polynomial coefficients.
    sins={}
    for j in (1,3,5,7):
        im=sum(math.comb(j,i)*2**i*(-1)**((i-1)//2)*3**((j-i)//2) for i in range(1,j+1,2))
        c=Q(im,7**((j+1)//2)); sins[j]=c
    assert sins=={1:Q(2,7),3:Q(10,49),5:Q(-118,343),7:Q(-254,2401)}
    assert sins[1]*l7>Q(755,1000)
    bounds={j:Q(7,30)*Q(106,1000)+Q(538,1000)/j*abs(sins[j])*h7 for j in (3,5,7)}
    assert max(*bounds.values(),2*Q(538,1000)/9)<Q(13,100)
    s1lo=Q(535,1000)*Q(755,1000)*(1-Q(4,1536)); s1hi=Q(106,1000)+Q(538,1000)
    assert Q(2,5)<s1lo<s1hi<1
    B=Q(21,50); k2=Q(8,7)
    # N(B) and N'(B) bounds via first four positive terms and geometric tail.
    def bound_series(odd):
        terms=[k2**l*B**(2*l+odd)/math.factorial(2*l+odd) for l in range(1,6)]
        ratio=k2*B*B/Q((11+odd)*(12+odd))
        return sum(terms[:4])+terms[4]/(1-ratio)
    N=bound_series(1); lip=bound_series(0)
    assert N<Q(15,1000) and lip<Q(104,1000)
    bmax=Q(3,2)/(1-Q(375,10000)); den=1-(1+Q(156,100))*Q(13,100)
    assert bmax<Q(156,100) and den>Q(66,100)
    Tbound=Q(156,100)*Q(13,100)/Q(66,100); dTbound=Q(13,100)*Q(113,100)/Q(66,100)**2
    assert Tbound<Q(31,100) and dTbound<Q(34,100)
    scaled_b_lip=Q(3,2)*Q(104,1000)/(1-Q(375,10000))**2
    contract=Q(31,100)*Q(104,1000)+Q(34,100)*scaled_b_lip*Q(375,10000)
    assert Q(31,100)*Q(375,10000)<Q(5,100) and contract<Q(4,100)
    return {"R_interval_from_radicals":[float(rlo),float(rhi)],"S1_lower_bound":float(s1lo),"S1_upper_bound":float(s1hi),"higher_S_bound_details":{str(j):float(b) for j,b in bounds.items()},"N_bound":float(N),"N_lipschitz_bound":float(lip),"map_ball_fraction":float(Q(31,100)*Q(375,10000)),"contraction_factor_bound":float(contract),"scope":"Exact rational inequalities; analytic proof in note, not Lean checked."}

def fixed_point(amplitude,H=32):
    js=np.arange(1,2*H,2); sj=S(js); phase=2*np.pi*np.arange(8192)/8192
    basis=np.cos(phase[:,None]*js); proj=2*basis.T/len(phase)
    coeff=np.r_[amplitude,np.zeros(H-1)]; b0=1/s1-1; changes=[]
    for n in range(20):
        zz=basis@coeff; N=proj@(np.sinh(k*zz)/k-zz)
        b=b0/(1+N[0]/amplitude)
        nextc=np.r_[amplitude,b*sj[1:]*N[1:]/(1-(1+b)*sj[1:])]
        changes.append(float(np.sum(abs(nextc-coeff)))); coeff=nextc
        if changes[-1]<2e-16:break
    return dict(amplitude=amplitude,A2=float(2*b/k**2),z_coeff=coeff.tolist(),changes=changes,tail_l1=float(sum(abs(coeff[1:]))))

def balance(amplitude,H):
    js=np.arange(1,2*H,2); sj=S(js)
    phase=2*np.pi*np.arange(max(4096,32*H))/(max(4096,32*H))
    basis=np.cos(phase[:,None]*js); proj=2*basis.T/len(phase)
    def calc(w):
        A2=w[0]; coeff=np.r_[amplitude,w[1:]]
        zz=basis@coeff; force=zz+A2*k/2*np.sinh(k*zz)
        fc=proj@force
        return A2,coeff,fc,coeff-sj*fc
    sol=root(lambda w:calc(w)[-1],np.r_[linA2,np.zeros(H-1)],tol=1e-11)
    A2,coeff,fc,res=calc(sol.x)
    if max(abs(res))>2e-13 or A2<=0:raise RuntimeError((sol.message,res,A2))
    jj=np.arange(1,4*H+1,2); ph=2*np.pi*np.arange(8192)/8192
    zz=np.cos(ph[:,None]*js)@coeff
    ff=zz+A2*k/2*np.sinh(k*zz); f2=2/len(ph)*np.cos(ph[:,None]*jj).T@ff
    pad=np.r_[coeff,np.zeros(len(jj)-len(coeff))]
    err=pad-S(jj)*f2
    return dict(amplitude=amplitude,H=H,A2=float(A2),z_coeff=coeff.tolist(),q_coeff=(-fc).tolist(),max_balance_residual=float(max(abs(res))),max_extended_residual=float(max(abs(err))),max_omitted_residual=float(max(abs(err[H:]))),z0=float(sum(coeff)),z_range=[float(min(zz)),float(max(zz))])

def replay(bal,N,rtol=2e-11,atol=2e-13,empty=False):
    js=np.arange(1,2*bal['H'],2); zc=np.array(bal['z_coeff']); qc=np.array(bal['q_coeff']); A=math.sqrt(bal['A2'])
    ns=np.arange(-N,N+1); M=len(ns); kn=2*np.pi*ns/L
    B=np.sinc(ns[:,None]/32)**2*np.exp(-1j*kn[:,None]*centers)/L; Bv=B@v
    # p(t)=sum P_j sin(j nu t); r(t)=sum R_j cos(j nu t).
    den=(js[:,None]*nu)**2-kn[None,:]**2
    Pc=(js*nu*qc)[:,None]*Bv/den
    Rc=1j*kn[None,:]*qc[:,None]*Bv/den
    def exact(t):
        z=float(np.cos(js*nu*t)@zc); u=k*z/2
        O=A*(np.cosh(u)*e1-1j*np.sinh(u)*e2)
        p=np.sin(js*nu*t)@Pc; rr=np.cos(js*nu*t)@Rc
        return O,z*v,p,rr
    def pack(O,z,p,r):return np.r_[O,z,p,r]
    def unpack(X):return X[:3],X[3:5].real,X[5:5+M],X[5+M:]
    O0,z0,p0,r0=exact(0)
    if empty:z0=np.zeros(2);p0=np.zeros(M,complex);r0=np.zeros(M,complex)
    X0=pack(O0,z0,p0,r0)
    def rhs(t,X):
        O,z,p,r=unpack(X); y=L*(B.conj().T@p).real; f=K@np.cross(O.real,O.imag)
        return pack(-.5j*np.cross(K.T@y,O),y,-1j*kn*r+B@(f-z),-1j*kn*p)
    def norm(X):
        O,z,p,r=unpack(X);return float(np.sqrt(np.vdot(O,O).real+z@z+L*(np.vdot(p,p).real+np.vdot(r,r).real)))
    def stocks(X):
        O,z,p,r=unpack(X);return np.array([.5*np.vdot(O,O).real,L/2*(np.vdot(p,p).real+np.vdot(r,r).real),.5*z@z])
    sol=solve_ivp(rhs,(0,period),X0,rtol=rtol,atol=atol,method='DOP853',dense_output=True)
    if not sol.success:raise RuntimeError(sol.message)
    H0=stocks(X0); z2=np.dot(O0,O0); rows=[]; errors=[]
    for t in np.linspace(0,period,257):
        X=sol.sol(t); O,z,p,r=unpack(X); H=stocks(X)
        errors.append(norm(X-pack(*exact(t))))
        rows.append(dict(t=float(t),z=float(v@z),native_chirality=float(axis@np.cross(O.real,O.imag)),native_change=float(np.linalg.norm(O-O0)),stocks=H.tolist(),energy_residual=float(sum(H)-sum(H0)),bilinear_residual=float(abs(np.dot(O,O)-z2)),orthogonal_receiver_residual=float(np.linalg.norm(z-v*(v@z)))))
    Xh=sol.sol(period/2); Xf=sol.sol(period); Oh,zh,ph,rh=unpack(Xh); Of,zf,pf,rf=unpack(Xf)
    return dict(N=N,rtol=rtol,atol=atol,empty_external=empty,initial_stocks=H0.tolist(),initial_total=float(sum(H0)),full_return_absolute=norm(Xf-X0),full_return_relative=norm(Xf-X0)/norm(X0),native_return=float(np.linalg.norm(Of-O0)),receiver_return=float(np.linalg.norm(zf-z0)),carrier_return=float(np.sqrt(L*(np.vdot(pf-p0,pf-p0).real+np.vdot(rf-r0,rf-r0).real))),half_native_conjugacy=float(np.linalg.norm(Oh-O0.conj())),half_receiver_sign=float(np.linalg.norm(zh+z0)),half_carrier_sign=float(np.sqrt(L*(np.vdot(ph+p0,ph+p0).real+np.vdot(rh+r0,rh+r0).real))),max_energy_residual=max(abs(row['energy_residual']) for row in rows),max_Z2_residual=max(row['bilinear_residual'] for row in rows),max_symmetry_residual=max(row['orthogonal_receiver_residual'] for row in rows),max_vs_analytic_orbit=max(errors),max_native_excursion=max(row['native_change'] for row in rows),steps=len(sol.t)-1,samples=rows)

if __name__=='__main__':
    with threadpool_limits(limits=1):
        exact_bounds=rational_checks(); js=np.arange(1,32,2); sg=S(js); ss=spectral_S(js)
        assert np.max(abs(sg-ss))<1e-11
        bound=1/(3*nu); lower=math.sin(theta_g)*np.sinc(1/64)**4/(2*nu); upper=eps+1/(2*nu)
        assert bound<lower<s1<upper<1
        balances=[balance(a,20) for a in [.025,.05,.1,.2,.4,.8]]
        refine=balance(.4,32); mid=balances[4]
        assert abs(refine['A2']-mid['A2'])<1e-12
        fp=fixed_point(.4); assert abs(fp["A2"]-refine["A2"])<1e-12
        assert np.linalg.norm(np.array(fp["z_coeff"])-refine["z_coeff"])<1e-12
        runs=[replay(refine,N) for N in [64,128,256]]
        runs.append(replay(refine,256,rtol=3e-13,atol=3e-15))
        empty=replay(refine,128,empty=True)
        assert runs[-1]['full_return_relative']<1e-7
        assert runs[-1]['max_energy_residual']<1e-9
        assert runs[-1]['max_native_excursion']>.1
        result=dict(model='unchanged RX continuous exchange; symmetric port invariant sector, fixed 2T periodic branch; no F jumps',params=dict(R=R,L=L,T=T,period=period,nu=nu,width=eps,contact_separation=d,K=K.tolist(),k=k,unit_exchange_coefficients=True),green=dict(j=js.tolist(),S=sg.tolist(),spectral_reference=ss.tolist(),max_reference_difference=float(max(abs(sg-ss))),S1=s1,linear_A2=linA2,complement_bound=bound,lower_bound_S1=lower,upper_bound_S1=upper,complement_inverse_bound=1/(1-bound/lower)),balances=balances,refined_balance=refine,exact_rational_bounds=exact_bounds,independent_fixed_point=fp,small_amplitude_expansion=dict(A2_quadratic=-linA2*k*k/8,third_harmonic_cubic=float(S([3])[0]*linA2*k**4/(48*(1-S([3])[0]/s1)))),replays=runs,empty_external_comparison=empty)
        path=Path(__file__).with_name('memory_motion_probe_05_results.json');path.write_text(json.dumps(result,indent=2))
        print('period',period,'S1',s1,'A2 linear',linA2,'bounds',bound,lower,upper,'max spectral diff',max(abs(sg-ss)))
        for b in balances:print('balance',b['amplitude'],b['A2'],b['z0'],b['max_extended_residual'],b['z_coeff'][:4])
        for r in runs:print('replay',r['N'],r['rtol'],'relative return',r['full_return_relative'],'max vs exact',r['max_vs_analytic_orbit'],'half conj',r['half_native_conjugacy'],'energy',r['max_energy_residual'],'excursion',r['max_native_excursion'],'initial stocks',r['initial_stocks'])
        print('empty',empty['full_return_relative'],empty['max_native_excursion'])
        print('bounds',exact_bounds,'fixed point changes',fp['changes'])
